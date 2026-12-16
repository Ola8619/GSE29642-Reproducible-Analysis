# Data availability and provenance

## Scope

This repository accompanies a computational reanalysis of
the Arabidopsis–Botrytis CATMA time course (GSE29642),
including the original analysis and additional analyses
conducted during manuscript revision.

The source expression data are publicly available.
The repository contains analysis notebooks, curated derived
inputs, gene lists, analytical outputs, archived g:Profiler
results and recorded reproducibility reports.

External reference files are not redistributed in this
release. They must be restored at the documented relative
paths and verified against the recorded SHA-256 fingerprints.

Cloning the repository alone is insufficient to execute
both workflows.

## Original analysis

## Public source datasets and version-pinned local files

The analysis uses the **processed** microarray expression profiles from NCBI GEO accession [GSE29642](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE29642) and its platform [GPL10840 (CATMA)](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL10840). GEO's accession page provides the series-matrix download. This project does not reprocess the original raw two-colour arrays.

The required `Data/` tree is:

```text
Data/
├── GSE29642_series_matrix.txt
├── MetaData.xlsx
├── GPL10840_table.txt
├── Araport11_GFF3_genes_transposons.20240331.gff
├── ATH_GO_GOSLIM.txt
└── gprofiler_archive/
    ├── request.json
    ├── response.json
    └── retrieval_manifest.json
```

| Local file | Provenance and purpose | SHA-256 of the exact file used in the recorded analysis |
|---|---|---|
| `GSE29642_series_matrix.txt` | Processed expression series matrix, GEO [GSE29642](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE29642); 30,336 probes × 48 processed profiles | `115c0aa25b9fd6d2e7461de8d3c40b4bc02e61f25eb6ec4c89d261c71ca32ce6` |
| `MetaData.xlsx` | Study-specific **derived** sample annotation workbook: `Sheet1`, columns `GSM`, `Treatment`, `Time (h)`; 48 sample IDs matching the series matrix, with 24 Botrytis and 24 Mock profiles | `7de1c365ed5181ecd7cc895b7d77115ee1074f4ca3b03c10d08b6f5e3ddc6d7b` |
| `GPL10840_table.txt` | CATMA probe-to-locus mapping table for [GPL10840](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL10840); required fields `ID`, `Chrom`, `TAIR9_best`, `TAIR9_others`, `SEQUENCE`, `ORF`, `SPOT_ID` | `064ace3b9d075e90b7050918bc80f5e717185e15f334dcd09afd165f3e9a4ec7` |
| `Araport11_GFF3_genes_transposons.20240331.gff` | Versioned Araport11/TAIR reference annotation from the [TAIR March 2024 release archived at Zenodo](https://zenodo.org/records/15889083); **decompress the `.gff.gz` file** | `c743f31ff5f71dfaf7b257b7820df9bbdc2e804b7fa2496934388e07a38a428f` |
| `ATH_GO_GOSLIM.txt` | TAIR GO annotations from the [same March 2024 release](https://zenodo.org/records/15889083); header in the analyzed file reports `Last Updated: 2024-04-01`; **extract the ZIP archive despite its `.gz` suffix** | `391122a719731ecb24df8ee494c7a3ac5bbd647741690517b2f775b98a44b5d1` |

**Checksum scope:** These SHA-256 values were copied from recorded STEP 01A, STEP 26 and STEP 28 checks in the successfully executed notebook, not calculated from files bundled with this documentation. The reported GO TXT size was **62,079,516 bytes**. Checksums refer to the **decompressed/local files**, not to the Zenodo `.gz` archives. GEO or platform exports with different formatting may not match byte-for-byte even when biologically equivalent. Do not silently substitute newer files: the pipeline pins the reference content deliberately.

The included `MetaData.xlsx` is a locally constructed companion to the public GEO record, **not** a native GEO downloadable workbook. The exact workbook is included in this release.
Its SHA-256 was checked against the recorded fingerprint
during release preparation. Any modification may change
its checksum even if the tabular values remain identical.

## Frozen g:Profiler comparison

STEP 68 reads an archived response rather than submitting a live query. Three additional **exact files** are required:

- `Data/gprofiler_archive/request.json` — canonical request payload based on the selected Top250 gene lists and the P0 background.
- `Data/gprofiler_archive/response.json` — frozen service response.
- `Data/gprofiler_archive/retrieval_manifest.json` — retrieval metadata and SHA-256 fingerprints checked by STEP 68.

The verified original service database version is `e114_eg62_p19_9dc92ac8`. The SHA-256 of the request payload, as checked by STEP 68, is:

```text
1837f939036d16ed793a4e2c1dc5e1d38ee2611616b4da3cc0efd068dc5f2182
```

The response SHA-256 is `10bf9fa179d78c7d32ece5637db259711ba088240d1c02f28ca54105eb5b6a03`, verified against the uploaded response bytes on 12 November 2026. **The three frozen JSON files are included in this release kit and are explicitly whitelisted in `.gitignore`.** A new online g:Profiler response is **not** interchangeable with the archived one.


## Revision analysis: required staged inputs

The revision notebook is:

`Revision/GSE29642_REV_Rerun.ipynb`

The notebook must be executed with `Revision/` as its
working directory.

Its required input inventory is provided in:

`Revision/Reference/staged_inputs_SHA256.csv`

All 21 staged files matched the recorded SHA-256
fingerprints during local release preparation.

Fourteen staged input files are included in the local
release package. Seven external files must be restored.

The staging manifest itself is also included.

The paths below are relative to the `Revision/` directory.

| Relative path | Bytes | SHA-256 | Distribution status |
|---|---:|---|---|
| `Inputs/GSE29642_series_matrix.txt` | 18040352 | `115c0aa25b9fd6d2e7461de8d3c40b4bc02e61f25eb6ec4c89d261c71ca32ce6` | External — restore locally |
| `Inputs/MetaData.xlsx` | 10099 | `7de1c365ed5181ecd7cc895b7d77115ee1074f4ca3b03c10d08b6f5e3ddc6d7b` | Included in release package |
| `Inputs/P0_gene_pool.csv` | 1187836 | `6315f13d6af07e1b08334846b2497998b09f9c16f8612a5f2d66fa5f2a11d179` | Included in release package |
| `Inputs/background_P0.txt` | 189475 | `1b9f5905f5881349e7d0717b1dc49157507fe1d8c5bbf5d94bc2467417c4bb0c` | Included in release package |
| `Inputs/P0_GOALL_mapping.csv` | 18884207 | `35f69edb0d5604ee6ee8338a179c12426cc4416d28c3af1a8e6cb0541309ab9a` | Included in release package |
| `Reference/analysis_output_inventory_SHA256.csv` | 30178 | `955e4ced8162095ab9a363e0fdb2b7bb80c55daaad55371975178a7c6e396866` | Included in release package |
| `Archive/results/sensitivity_background/background_B3.txt` | 210870 | `4b1007a48e43690f65ff21e89e25c265d26b9d4ae8721c17a4b04d85c4dba712` | Included in release package |
| `Archive/results/sensitivity_background/B3_BP_GOALL_mapping.csv` | 11001000 | `b904335705b40f18d85730534df013378539861e906db23167d9df701aa113ad` | Included in release package |
| `Archive/results/sensitivity_mapping/P2_locus_eligibility_audit.csv` | 3509211 | `9896625e28167609a9ef316e69806d65dbbad00fe5b2d395e414397896bcae40` | Included in release package |
| `Archive/input_manifest.json` | 5516 | `5d14afcbcc6312cd9ad10ee25c338b1eee6cb7b45291d0b6267202769eb6775a` | Included in release package |
| `Archive/results/integrated_sensitivity/B3_untested_primary_terms_audit.csv` | 483 | `71a553d014e25b399bd29545e1664a2796f400c046377e233723c382e3a3c118` | Included in release package |
| `Archive/results/integrated_sensitivity/Primary_BP_support_with_exclusion_reasons.csv` | 47883 | `d6b2de880ef9e222c6d8fb3e8aed41a3257498e3848d243bc5841bd7604dd0bf` | Included in release package |
| `Archive/results/integrated_sensitivity/STEP71_BP_evidence_with_gProfiler.csv` | 84438 | `a5c44cd833f40cb78db19bda42bec68bdaed5ba49d3e9d79c8edd9a41a6493ee` | Included in release package |
| `Inputs/ATH_GO_GOSLIM.txt` | 62079516 | `391122a719731ecb24df8ee494c7a3ac5bbd647741690517b2f775b98a44b5d1` | External — restore locally |
| `Inputs/Araport11_GFF3_genes_transposons.20240331.gff` | 289376173 | `c743f31ff5f71dfaf7b257b7820df9bbdc2e804b7fa2496934388e07a38a428f` | External — restore locally |
| `Inputs/GPL10840_table.txt` | 8307408 | `064ace3b9d075e90b7050918bc80f5e717185e15f334dcd09afd165f3e9a4ec7` | External — restore locally |
| `Reference/input_manifest_STEP01A.json` | 1365 | `adcaaad93f033fae1e3db2ae9e8bd5762de964b81ba6e3a33ed7289ba50bdc5e` | Included in release package |
| `Inputs/Arabidopsis_thaliana.TAIR10.cdna.all.fa.gz.part` | 21045218 | `f8713ce352e04baab9fc35e4b4b49adfa076c649073edabe25739b0ee53506d5` | External — restore locally |
| `Inputs/Arabidopsis_thaliana.TAIR10.ncrna.fa.gz.part` | 890932 | `8618251b86c9de2358620741cd7cf4b0ca637af6a64c4858c52107f2cea8e296` | External — restore locally |
| `Inputs/plcell_v24_9_3530_s1.zip` | 4147083 | `23537b9db9f46881bb217bbb775fe9877b7719d2e86945f33b6e84e966ca5759` | External — restore locally |
| `Inputs/Windram2012_DS1_AGI_clusters.csv` | 127036 | `01c3d461793f1c21acd16c13623a32e73e4d66bfa23abb0e63a897a9eed4f2f7` | Included in release package |

## Restoring external reference files

### GEO expression data and platform annotation

Sources:

- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE29642
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL10840

Required local filenames:

- `GSE29642_series_matrix.txt`
- `GPL10840_table.txt`

Restore the exact processed series matrix and platform
table used in the analysis. Alternative exports may differ
in formatting and consequently in SHA-256.

### TAIR and Araport11 reference annotations

Archived March 2024 release:

https://zenodo.org/records/15889083

Required decompressed filenames:

- `Araport11_GFF3_genes_transposons.20240331.gff`
- `ATH_GO_GOSLIM.txt`

The GO annotation header reports:

`Last Updated: 2024-04-01`

The checksums refer to the decompressed local files,
not to their compressed download archives.

### Ensembl Plants transcript references

The sequence-based assessment used Ensembl Plants
release 58, TAIR10 cDNA and non-coding RNA sequences.

cDNA source:

https://ftp.ensemblgenomes.ebi.ac.uk/pub/plants/release-58/fasta/arabidopsis_thaliana/cdna/Arabidopsis_thaliana.TAIR10.cdna.all.fa.gz

ncRNA source:

https://ftp.ensemblgenomes.ebi.ac.uk/pub/plants/release-58/fasta/arabidopsis_thaliana/ncrna/Arabidopsis_thaliana.TAIR10.ncrna.fa.gz

Required local filenames under `Revision/Inputs/`:

- `Arabidopsis_thaliana.TAIR10.cdna.all.fa.gz.part`
- `Arabidopsis_thaliana.TAIR10.ncrna.fa.gz.part`

The `.part` suffix is retained because it is part of
the recorded staged-input inventory and notebook checks.

Despite this suffix, both local gzip files passed a
complete decompression integrity check during release
preparation.

Restore the exact compressed bytes under these filenames.
Do not recompress the files or substitute a newer release.

Verify SHA-256 before executing the notebook.

### Published differential-expression data

Source: Windram et al. (2012), The Plant Cell.

https://doi.org/10.1105/tpc.112.102046

Supplemental Data Set 1 was used for comparison with
previously published differential-expression results.

Required external archive:

`Revision/Inputs/plcell_v24_9_3530_s1.zip`

The archived local ZIP passed its integrity check.

The derived AGI gene-list file is:

`Revision/Inputs/Windram2012_DS1_AGI_clusters.csv`

The comparison does not constitute an independent
differential-expression analysis or independent biological
validation.

### Brunello et al. (2025)

Source:

https://doi.org/10.1093/plphys/kiae677

The published core anaerobic gene grouping was used
for descriptive biological-context comparisons.

The gene crosswalk, overlap audit and summary results
are available within the curated revision results archive,
under the REV10DF directory.

The analysis does not establish physiological hypoxia
or transcription-factor activity.


## Shared inputs between workflows

The following four external reference files are required
by both workflows:

- `GSE29642_series_matrix.txt`
- `GPL10840_table.txt`
- `ATH_GO_GOSLIM.txt`
- `Araport11_GFF3_genes_transposons.20240331.gff`

Once the exact files have been obtained and verified,
the same bytes can be copied to both:

- `Data/`
- `Revision/Inputs/`

The verified `MetaData.xlsx` workbook is already included
in both locations.

The frozen g:Profiler archive remains under
`Data/gprofiler_archive/` for the original workflow.


## Available analytical outputs

### Original analysis

`Original_results/` contains curated:

- Ranked gene lists and background gene sets.
- Complete primary BP enrichment results.
- Annotation and sensitivity assessments.
- Supporting MF and CC enrichment results.
- g:Profiler comparison tables.
- Temporal expression summaries.

### Revision analysis

`Revision/Results/` contains:

`Revision_Supplementary_Data_FOR_REVIEW.zip`

The archive contains 93 analytical result files,
together with a collection inventory and README.

The archive passed a ZIP integrity check during local
release preparation.

`Revision/Publication_outputs/` contains the revised
Figure 4, its source data, representative GO tables
and analytical support summaries.


## Computational verification

Recorded verification reports are provided under:

- `Reproducibility/Original/`
- `Reproducibility/Revision/`

The original assessment identified 148 exact output-file
matches and 227 unchanged baseline checkpoint files.

The revision assessment compared 181 output files:
162 byte-identical files and 19 files requiring
content-level assessment.

No unresolved scientific discrepancies were identified
within the recorded audit scope.

Historical provenance files may retain absolute paths
from the original Windows environment. These are
execution records, not required local installation paths.

The recorded verification does not establish independent
biological validation or cross-platform reproducibility.


## Retrieval and distribution conditions

External datasets and annotations remain subject to
the terms of their respective providers.

The release preparation process deliberately excludes
the seven external reference files listed above.

Exact download routes, historical version availability
and redistribution conditions must be confirmed before
public release, including the conditions applying to
derived annotation tables and archived service responses.

Recorded input identities must not be replaced with
newer versions solely because a newer file is available.

Any externally retrieved file must match its documented
SHA-256 fingerprint before workflow execution.

## Recorded source versions and retrieval information

| Resource | Recorded version or date |
|---|---|
| GEO GSE29642 | Last updated 3 October 2012 |
| GPL10840 | CATMA Arabidopsis 30K V3, TAIR9 |
| Araport11 GFF3 | Filename dated 31 March 2024; TAIR10.1 assembly; gene symbol and full name data generated in April 2024 |
| ATH_GO_GOSLIM | Header: Last Updated 2024-04-01 |
| Ensembl Plants transcript references | Release 58, TAIR10 |
| g:Profiler | e114_eg62_p19_9dc92ac8 |
| Archived g:Profiler retrieval | 25 October 2026, 14:48:27 UTC |
| Original GO analysis input manifest | Created 25 October 2026 |
| Archived GO input manifest used for revision | Created 10 November 2026 |
| Published DE reference | Windram et al. (2012), Supplemental Data Set 1 |
| org.At.tair.db | 3.21.0 |
| OrgDb TAIR source date | 1 March 2025 |
| OrgDb GO source date | 6 February 2025 |
| GO.db | 3.21.0 |
| GO.db GO source date | 6 February 2025 |
| AnnotationDbi | 1.70.0 |
| Bioconductor | 3.21 |

Source release dates, database versions, retrieval dates
and local analysis dates are distinct provenance fields.

The exact historical download dates of the GEO, TAIR,
Araport11, Ensembl and published supplementary files
were not recovered from the inspected records.

Their identities are documented through accession numbers,
version-specific filenames, source URLs and SHA-256
fingerprints.

The recorded g:Profiler retrieval timestamp is available
in Data/gprofiler_archive/retrieval_manifest.json.

## Source attribution and reuse

The original expression data and associated platform
information should be attributed to the original study
and the NCBI GEO records:

- Windram et al. (2012).
  https://doi.org/10.1105/tpc.112.102046
- GSE29642.
  https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE29642
- GPL10840.
  https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL10840

TAIR annotation resources are attributed to the archived
TAIR data release:

https://doi.org/10.5281/zenodo.15889083

Ensembl Plants release 58 is acknowledged as the source
of the transcript sequences used in the sequence-based
probe assessment.

Ensembl data policy:
https://asia.ensembl.org/info/about/legal/disclaimer.html

Gene Ontology data are provided under CC BY 4.0:

https://geneontology.org/page/use-and-license

The archived g:Profiler request and response were
restricted to the GO Biological Process source (GO:BP).

The g:Profiler service should be cited as:

Kolberg et al. (2023).
https://doi.org/10.1093/nar/gkad347

g:Profiler terms:
https://biit.cs.ut.ee/gprofiler_beta/page/terms-of-service

Third-party resources and derived annotation data remain
subject to their applicable source terms. Any future
repository-level software licence must not override
these terms.

Source records and general reuse policies were reviewed
during release preparation. Subsequent retrieval tests established exact SHA-256
agreement for six external reference files. The separately
supplied Windram archive was also verified.

## External input restoration

The repository includes the utility:

`scripts/restore_external_inputs.py`

Six external reference files were successfully retrieved
or reconstructed from their official sources with exact
SHA-256 agreement:

- GSE29642 series matrix: GZIP decompression.
- GPL10840: reconstruction of the recorded table format.
- ATH_GO_GOSLIM: ZIP extraction despite the .gz suffix.
- Araport11 GFF3: GZIP decompression.
- Ensembl Plants release 58 cDNA: exact compressed bytes.
- Ensembl Plants release 58 ncRNA: exact compressed bytes.

The Windram supplementary ZIP requires manual acquisition
from the original publication:

https://doi.org/10.1105/tpc.112.102046

The separately supplied archive and its internal
Supplemental Data Set 1 workbook matched the recorded
SHA-256 fingerprints.

Automated retrieval of this ZIP was unsuccessful during
release preparation.

From the repository root, inspect the restoration plan:

```bash
python scripts/restore_external_inputs.py --plan
```

To restore the required inputs, supply the downloaded
Windram archive:

```bash
python scripts/restore_external_inputs.py --windram "PATH_TO_DOWNLOADED_ZIP"
```

Replace PATH_TO_DOWNLOADED_ZIP with the actual local path.

The utility verifies the recorded input sizes and SHA-256
fingerprints and refuses to overwrite mismatched files.

The individual retrieval and reconstruction procedures
were tested during release preparation. The complete
restoration utility passed syntax and plan-mode checks
but was not independently executed end to end.

No notebook analyses are performed by this utility.
