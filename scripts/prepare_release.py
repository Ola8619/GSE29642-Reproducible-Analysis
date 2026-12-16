"""Validate local GSE29642 inputs, create curated publication directory.
Run from project root: python scripts/prepare_release.py
Does not run notebook cells, modify source inputs, or upload to GitHub.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, ast, re, shutil, sys

ROOT = Path(__file__).resolve().parent.parent
DEST = ROOT.parent / "GSE29642_RELEASE_UPLOAD"
EXPECTED = {
    "GSE29642_series_matrix.txt": "115c0aa25b9fd6d2e7461de8d3c40b4bc02e61f25eb6ec4c89d261c71ca32ce6",
    "MetaData.xlsx": "7de1c365ed5181ecd7cc895b7d77115ee1074f4ca3b03c10d08b6f5e3ddc6d7b",
    "GPL10840_table.txt": "064ace3b9d075e90b7050918bc80f5e717185e15f334dcd09afd165f3e9a4ec7",
    "Araport11_GFF3_genes_transposons.20240331.gff": "c743f31ff5f71dfaf7b257b7820df9bbdc2e804b7fa2496934388e07a38a428f",
    "ATH_GO_GOSLIM.txt": "391122a719731ecb24df8ee494c7a3ac5bbd647741690517b2f775b98a44b5d1",
}
GP_HASHES = {
    "request.json": "1837f939036d16ed793a4e2c1dc5e1d38ee2611616b4da3cc0efd068dc5f2182",
    "response.json": "10bf9fa179d78c7d32ece5637db259711ba088240d1c02f28ca54105eb5b6a03",
}

def sha256(path):
    hasher = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(2 * 1024 * 1024), b""):
            hasher.update(chunk)
    return hasher.hexdigest()

def verify(path, expected):
    if not path.is_file():
        print("MISSING:", path.relative_to(ROOT))
        return False
    match = sha256(path) == expected
    print("PASS:" if match else "HASH MISMATCH:", path.relative_to(ROOT))
    return match

errors = []
for name, digest in EXPECTED.items():
    if not verify(ROOT / "Data" / name, digest):
        errors.append(f"Data/{name}")
archive_dir = ROOT / "Data" / "gprofiler_archive"
for name, digest in GP_HASHES.items():
    if not verify(archive_dir / name, digest):
        errors.append("Data/gprofiler_archive/" + name)
manifest_path = archive_dir / "retrieval_manifest.json"
if manifest_path.is_file():
    meta = json.loads(manifest_path.read_text(encoding="utf-8"))
    for name, field in [("request.json", "request_sha256"), ("response.json", "response_sha256")]:
        if meta.get(field) != GP_HASHES[name]:
            errors.append("Manifest field: " + field)
    if (meta.get("background_genes"), tuple(sorted(meta.get("query_sizes", {}).values()))) != (17225, (250, 250, 250, 250)):
        errors.append("Unexpected g:Profiler sizes")
else:
    errors.append("Missing g:Profiler retrieval manifest")

notebook_path = ROOT / "GSE29642_Reproducible_Analysis.ipynb"
if not notebook_path.is_file():
    errors.append("Missing notebook")
else:
    nb = json.loads(notebook_path.read_text(encoding="utf-8"))
    codes = ["".join(c.get("source", [])) for c in nb.get("cells", []) if c.get("cell_type") == "code"]
    try:
        for code in codes:
            if code.strip(): ast.parse(code)
        print("PASS: Notebook syntax (", len(codes), "code cells)")
    except SyntaxError as error:
        errors.append("Notebook Python syntax: " + str(error))
    # Require the current figure and audit steps.
    all_code = "\n".join(codes)
    for label in ["STEP 77F", "STEP 77G", "STEP 77I", "STEP 77J", "STEP 79N"]:
        if label not in all_code:
            errors.append("Notebook missing " + label)
    if "GSE29642_RERUN_BASE" not in all_code:
        errors.append("Portable STEP 77F revision missing (GSE29642_RERUN_BASE)")
    if "Final repository reproducibility and privacy review" not in all_code:
        errors.append("Updated STEP 77J post-freeze workflow missing")
    if re.search(r"[A-Za-z]:\\Users\\", all_code, re.I):
        errors.append("Notebook source contains personal Windows Users path")

for name in ["README.md", "DATA_AVAILABILITY.md", "R_ENVIRONMENT.md", "environment.yml", ".gitignore", "scripts/check_R_environment.R"]:
    if not (ROOT / name).is_file():
        errors.append("Missing release support file: " + name)

if errors:
    print("\nNOT READY TO UPLOAD — fix these issues first:")
    for problem in errors: print(" -", problem)
    sys.exit(1)

if DEST.exists():
    print("\nA staged release already exists:", DEST)
    print("To avoid overwriting it, move or rename it and rerun this script.")
    sys.exit(1)
DEST.mkdir()

# Curated copies only. Local raw references and machine-specific audit logs stay private.
for name in ["README.md", "DATA_AVAILABILITY.md", "R_ENVIRONMENT.md", "environment.yml", ".gitignore", "GSE29642_Reproducible_Analysis.ipynb"]:
    target = DEST / name
    if name.endswith(".ipynb"):
        clean = json.loads((ROOT / name).read_text(encoding="utf-8"))
        for cell in clean["cells"]:
            if cell.get("cell_type") == "code":
                cell["outputs"] = []
                cell["execution_count"] = None
                cell.get("metadata", {}).pop("execution", None)
        clean["metadata"]["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
        target.write_text(json.dumps(clean, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    else:
        shutil.copy2(ROOT / name, target)

for file in ["MetaData.xlsx", "gprofiler_archive/request.json", "gprofiler_archive/response.json", "gprofiler_archive/retrieval_manifest.json"]:
    dst = DEST / "Data" / file
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / "Data" / file, dst)
for file in (ROOT / "figures").glob("*.png"):
    dest = DEST / "figures" / file.name
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(file, dest)
for file in ["check_R_environment.R", "prepare_release.py"]:
    dest = DEST / "scripts" / file
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / "scripts" / file, dest)

# Scan the actual staged material; warn rather than claiming a comprehensive secret scan.
for path in DEST.rglob("*"):
    if path.is_file() and path.stat().st_size > 25 * 1024 * 1024:
        errors.append("Browser upload too large: " + str(path.relative_to(DEST)))
if errors:
    print("NOT READY TO UPLOAD:", errors)
    sys.exit(1)

files = [p for p in DEST.rglob("*") if p.is_file()]
print("\nREADY TO UPLOAD:", DEST)
print("File count:", len(files), "Total MB:", round(sum(p.stat().st_size for p in files) / 1e6, 2))
print("This is a curated GitHub subset, NOT a standalone bundle of all required raw/reference data.")
print("No upload or new scientific analysis was performed.")
