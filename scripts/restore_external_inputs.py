"""Restore pinned GSE29642 inputs; never overwrite a different file.

Run from a checkout of the repository, using Python 3.13 (stdlib only).
The Windram ZIP must be obtained manually from the publication.
"""
import argparse
import csv
import gzip
import hashlib
import io
from pathlib import Path
from urllib.request import Request, urlopen
import zipfile

ROOT = Path(__file__).resolve().parents[1]
REV = ROOT / 'Revision'
ENSEMBL = ('https://ftp.ensemblgenomes.ebi.ac.uk/pub/plants/'
           'release-58/fasta/arabidopsis_thaliana/')
ZENODO = 'https://zenodo.org/records/15889083/files/'
SOURCES = {
    'GSE29642_series_matrix.txt': (
        'https://ftp.ncbi.nlm.nih.gov/geo/series/GSE29nnn/GSE29642/matrix/'
        'GSE29642_series_matrix.txt.gz', 'gzip'),
    'GPL10840_table.txt': (
        'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL10840'
        '&targ=self&view=data&form=text', 'platform'),
    'ATH_GO_GOSLIM.txt': (ZENODO + 'ATH_GO_GOSLIM.txt.gz?download=1', 'go_zip'),
    'Araport11_GFF3_genes_transposons.20240331.gff': (
        ZENODO + 'Araport11_GFF3_genes_transposons.20240331.gff.gz?download=1', 'gzip'),
    'Arabidopsis_thaliana.TAIR10.cdna.all.fa.gz.part': (
        ENSEMBL + 'cdna/Arabidopsis_thaliana.TAIR10.cdna.all.fa.gz', 'raw'),
    'Arabidopsis_thaliana.TAIR10.ncrna.fa.gz.part': (
        ENSEMBL + 'ncrna/Arabidopsis_thaliana.TAIR10.ncrna.fa.gz', 'raw'),
}
WINDRAM = 'plcell_v24_9_3530_s1.zip'
SHARED = tuple(SOURCES)[:4]
SUFFIX = bytes.fromhex('090d0a0d0a0d0a0d0a2020202020202020202020202020')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def matches(data, record):
    return len(data) == int(record['Bytes']) and digest(data) == record['SHA256']


def validate_file(path, record):
    if not path.is_file():
        raise FileNotFoundError(path)
    if path.stat().st_size != int(record['Bytes']):
        raise ValueError(f'Size mismatch: {path}')
    with path.open('rb') as fh:
        actual = hashlib.file_digest(fh, 'sha256').hexdigest()
    if actual != record['SHA256']:
        raise ValueError(f'SHA-256 mismatch: {path}')


def transform(raw, kind):
    if kind == 'gzip':
        return gzip.decompress(raw)
    if kind == 'go_zip':
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            return z.read('ATH_GO_GOSLIM.txt')
    if kind == 'platform':
        start = raw.index(b'#ID =')
        end = raw.index(b'!platform_table_end', start)
        lines = raw[start:end].rstrip(b' \t\r\n').splitlines()
        if lines.count(b'!platform_table_begin') != 1 or sum(
            x.startswith(b'#ORF =') for x in lines
        ) != 1:
            raise ValueError('Unexpected GPL10840 export structure')
        lines = [b'#ORF = ' if x.startswith(b'#ORF =') else x
                 for x in lines if x != b'!platform_table_begin']
        return b'\r\n'.join(lines).rstrip(b' \t\r\n') + SUFFIX
    if kind == 'raw':
        return raw
    raise ValueError(kind)


def fetch(url, kind):
    request = Request(url, headers={'User-Agent': 'GSE29642-source-check/1.0'})
    with urlopen(request, timeout=90) as response:
        return transform(response.read(), kind)


def write_verified(path, data, record):
    if not matches(data, record):
        raise ValueError(f'Retrieved bytes do not match pinned input: {path.name}; '
                         f'size={len(data)} SHA256={digest(data)}')
    if path.exists():
        validate_file(path, record)
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open('xb') as fh:
            fh.write(data)
        validate_file(path, record)
    print('EXACT_MATCH:', path.relative_to(ROOT), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--windram', type=Path, help='Path to the manually obtained Windram ZIP')
    parser.add_argument('--plan', action='store_true', help='Print sources and paths; no downloads or writes')
    args = parser.parse_args()
    with (REV / 'Reference/staged_inputs_SHA256.csv').open(encoding='utf-8-sig', newline='') as fh:
        rows = {Path(r['Relative_path'].replace('\\', '/')).as_posix(): r for r in csv.DictReader(fh)}
    names = list(SOURCES) + [WINDRAM]
    if len(rows) != 21 or not all('Inputs/' + n in rows for n in names):
        raise ValueError('Unexpected staged input inventory')
    if args.plan:
        for n in names:
            print(f'Revision/Inputs/{n}: {SOURCES[n][0] if n in SOURCES else "manual publisher archive"}')
        print('Shared reference copies: Data/ (four files)')
        print('PLAN ONLY — no downloads or writes')
        return
    # Check included files and all existing destinations before downloading.
    for rel, row in rows.items():
        if rel not in {'Inputs/' + n for n in names} or (REV / rel).exists():
            validate_file(REV / rel, row)
    for n in SHARED:
        if (ROOT / 'Data' / n).exists():
            validate_file(ROOT / 'Data' / n, rows['Inputs/' + n])
    validate_file(ROOT / 'Data/MetaData.xlsx', rows['Inputs/MetaData.xlsx'])
    # The manual archive is required; stop before network activity if unavailable.
    wind = REV / 'Inputs' / WINDRAM
    if not wind.exists():
        if args.windram is None:
            parser.error('Supply --windram PATH to the manually obtained publisher ZIP')
        validate_file(args.windram, rows['Inputs/' + WINDRAM])
        write_verified(wind, args.windram.read_bytes(), rows['Inputs/' + WINDRAM])
    for n, (url, kind) in SOURCES.items():
        row = rows['Inputs/' + n]
        target = REV / 'Inputs' / n
        original = ROOT / 'Data' / n
        if target.exists():
            data = target.read_bytes()
        elif n in SHARED and original.exists():
            data = original.read_bytes()
        else:
            print('Retrieving:', n, flush=True)
            data = fetch(url, kind)
        write_verified(target, data, row)
        if n in SHARED:
            write_verified(original, data, row)
        del data
    for rel, row in rows.items():
        validate_file(REV / rel, row)
    print('REVISION STAGED INPUTS: 21/21 EXACT_MATCH')
    print('No scientific analyses executed.')


if __name__ == '__main__':
    main()
