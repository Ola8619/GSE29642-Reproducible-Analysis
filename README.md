# Reproducible analysis of the Arabidopsis–Botrytis CATMA time course (GSE29642)

## Overview

This repository documents a reproducible reanalysis of the **processed expression profiles** from GEO accession **GSE29642**, examining *Arabidopsis thaliana* responses to *Botrytis cinerea*. The analysis focuses on:

- Temporal structure captured by principal component analysis (PCA).
- How GO Biological Process (BP) enrichment depends on the PCA-loading gene selection, annotation mapping and background policy.
- Robustness of the functional interpretation under sensitivity analyses and a frozen g:Profiler comparison.
- Whether expression trends for selected GO themes extend beyond genes in the selected PCA-loading tails.

The original workflow is `GSE29642_Reproducible_Analysis.ipynb`. Additional analyses conducted during manuscript revision are documented in `Revision/GSE29642_REV_Rerun.ipynb`. It uses Python and R/Bioconductor. It analyzes existing published data; it does **not** introduce new biological experiments.

## Dataset and interpretation limits

- **Dataset:** [GEO GSE29642](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE29642)
- **Microarray platform:** [GPL10840 (CATMA)](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL10840)
- **Processed series matrix:** 30,336 probe rows and 48 expression profiles.
- **Conditions:** *Botrytis* and mock treatments, each at 24 time points from 2 to 48 hours at 2-hour intervals.
- Each treatment–time point is represented by **one processed profile** in the series matrix. The original study used a more complex replicated, two-colour experimental design; the 48 columns do not provide replicate-level observations for new inferential testing.

PCA results, gene-wise treatment-minus-mock differences and time-course summaries are treated as **descriptive**. GO enrichment describes associations between predefined gene sets and annotations; it does not establish causal mechanisms or experimental confirmation of gene functions. The hypoxia-associated GO result does not by itself measure tissue oxygen levels.

## Required local files

Run JupyterLab from the repository root, with the following files at these **exact relative paths**:

```text
GSE29642_Reproducible_Analysis.ipynb
Data/
  GSE29642_series_matrix.txt
  MetaData.xlsx
  GPL10840_table.txt
  Araport11_GFF3_genes_transposons.20240331.gff
  ATH_GO_GOSLIM.txt
  gprofiler_archive/
    request.json
    response.json
    retrieval_manifest.json
```

`MetaData.xlsx` must have a `Sheet1` worksheet with the columns `GSM`, `Treatment` and `Time (h)` in the format checked by STEP 04. Files must retain the versions and contents expected by the notebook's input validation and SHA256 checks. In particular, STEP 28 checks the exact SHA256 of the local TAIR GO annotation file.

**Data distribution status:** The release contains the
verified study-specific `MetaData.xlsx` workbook and the three
frozen g:Profiler JSON files. The four external reference files
are not redistributed here and must be restored at their exact
relative paths using the provenance and SHA-256 information in
`DATA_AVAILABILITY.md`. Newer or differently formatted versions
may fail the pinned input checks.


## Software

The documented original successful execution used:

| Component | Recorded version |
|---|---|
| Python | 3.13.9 |
| NumPy | 2.3.5 |
| pandas | 2.3.3 |
| SciPy | 1.16.3 |
| scikit-learn | 1.7.2 |
| Matplotlib | 3.10.6 |
| openpyxl | 3.1.5 |
| R | 4.5.0 |
| Bioconductor | 3.21 |
| clusterProfiler | 4.16.0 |
| org.At.tair.db | 3.21.0 |
| AnnotationDbi | 1.70.0 |
| GO.db | 3.21.0 |
| GOSemSim | 2.34.0 |
| BiocManager | 1.30.26 |

Additional Python requirements include JupyterLab, IPython and the notebook execution dependencies. See [R_ENVIRONMENT.md](R_ENVIRONMENT.md) for the external R installation/check. STEP 37 verifies the required R libraries, rather than silently installing them. STEP 35 finds `Rscript` from the system `PATH` or from an optional `RSCRIPT_PATH` environment variable. Python dependencies are listed in `environment.yml`, and R/Bioconductor requirements in `R_ENVIRONMENT.md`; the versions above describe a **tested environment**, not a cross-platform guarantee.

## Run the workflow

1. Obtain the required local inputs and place them in `Data/` as shown above.
2. Install the Python and R dependencies; check that `Rscript` is accessible.
3. From a terminal in the repository root, run:

   ```bash
   jupyter lab
   ```
4. Open `GSE29642_Reproducible_Analysis.ipynb` and execute cells **in order, from STEP 01 onward**, using a fresh kernel.
5. Inspect the displayed checks and the time-stamped result directories under `02_Analysis_Outputs/`.

STEP 68 uses the saved `Data/gprofiler_archive/` files: it verifies the original request, the archived response checksum and the service database version instead of making a new g:Profiler internet request.

The optional reproducibility audit under STEP 77 archives the source notebook, prepares an isolated rerun, executes it in a fresh kernel, and compares a defined subset of results. Figure/table preparation occurs in STEP 79D–79N. These steps can create additional local results and are not a substitute for the primary scientific workflow.

**Important:** The successful analysis and rerun were on Windows. Linux/macOS execution has not been independently tested, and permissions/paths for isolated reruns may require configuration using `GSE29642_RERUN_BASE`.

## Analysis workflow at a glance

1. **Data integrity and preprocessing:** inspect the processed matrix and metadata, check alignment and probe annotations.
2. **PCA:** run a mean-centred, unscaled probe-level PCA and inspect temporal treatment structure and control-candidate sensitivity.
3. **P0 mapping/selection:** establish a documented eligible single-probe-per-locus policy and ranked Top-N lists.
4. **GO analyses:** primary BP enrichment and annotation/background/threshold sensitivity, with supporting MF and CC summaries.
5. **Cross-checks:** archived g:Profiler results, TAIR/OrgDb annotation-evidence audit and explicit interpretation limits.
6. **Representativeness:** contrast GO-term member trajectories within versus outside selected PC1-loading tails for hypoxia-associated and photosynthesis-associated themes.
7. **Verification and presentation:** a scoped clean rerun, file-level comparisons, figures and summary tables.

## Reported verification scope

For the documented research execution, an isolated fresh-kernel rerun completed the core workflow through **STEP 76C**. In the saved baseline-versus-rerun audit, **148 compared files matched exactly**. A separate baseline inventory check found **227 pre-existing files unchanged** by SHA256. These numbers refer to that particular recorded audit and its defined scope; they do not prove that every rendered figure, RDS internal object, auxiliary file or operating-system combination was independently compared. Subsequent documentation-only edits require a final release review.

## Outputs and repository housekeeping

The analysis creates dated directories inside `02_Analysis_Outputs/`, including `GO_Analysis/`, figure outputs, interpretation tables, provenance records and reproducibility-audit reports. These runtime directories can include absolute local paths, environment information and large/generated files. **Review their contents before sharing them publicly.** Keep local rerun folders, intermediate caches, personal paths and machine-specific execution logs out of the public Git repository unless they have been deliberately sanitized and selected for release.


## Additional analyses conducted during manuscript revision

The revision workflow extends the original analysis without
replacing its recorded results.

The additional analyses include:

- Alternative PCA configurations using variance scaling and
  matched-time Botrytis-minus-Mock expression differences.
- Sequence-based assessment of recorded probe-to-locus
  assignments using BLASTn and Ensembl Plants release 58.
- Assessment of potential probe-selection and annotation bias.
- Sensitivity to GO evidence-code restrictions.
- Rank-based functional enrichment.
- Comparison with published differential-expression results.
- Exact contributing-gene-set redundancy assessment.
- Blocked temporal held-out evaluation.
- Random-set and annotation-defined functional comparisons.
- Gene-level expression quartiles and biological-context analyses
  of hypoxia-related and circadian-associated genes.

These analyses assess analytical robustness and descriptive
expression agreement. They do not establish independent
biological validation or causal mechanisms.

### Running the revision workflow

The revision notebook is:

`Revision/GSE29642_REV_Rerun.ipynb`

Its working directory must be `Revision/`.

The required staged inputs are listed in:

`Revision/Reference/staged_inputs_SHA256.csv`

The notebook verifies the identity of 21 staged input files.
Seven external reference files are not included in this release
and must be restored before execution. The required filenames
and checksums must remain unchanged.

The additional dependencies include xlrd 2.0.1 and
NCBI BLAST+ 2.17.0+. See [BLAST_ENVIRONMENT.md](BLAST_ENVIRONMENT.md)
for BLAST installation and version verification.

After restoring the required inputs, start JupyterLab from the
Revision directory:

```bash
cd Revision
jupyter lab
```

Open `GSE29642_REV_Rerun.ipynb` and execute its cells in order
using a fresh kernel.

### Revision outputs

- `Revision/Results/`: curated archive of detailed analytical
  outputs, including gene lists, enrichment tests, temporal
  summaries and sensitivity assessments.
- `Revision/Publication_outputs/`: revised Figure 4, its source
  data, representative GO tables and support summaries.
- `Reproducibility/Revision/`: final recorded file-comparison
  reports.

### Revision reproducibility assessment

The recorded revision rerun comprised 38 code cells and
32 analytical stages.

Of 181 compared output files:

- 162 were byte-identical.
- 19 required content-level assessment.
- No unresolved scientific discrepancies were identified
  within the audited scope.

The extracted sequence records from the BLAST reference
databases also matched for all 54,013 records.

These findings establish scoped computational consistency in
the recorded environment. They do not establish cross-platform
reproducibility, independent methodological validation or
independent biological confirmation.

## Repository organization

| Path | Contents |
|---|---|
| `Data/` | Verified metadata and frozen g:Profiler archive |
| `figures/` | Original analysis figures |
| `Original_results/` | Selected original gene lists and analytical outputs |
| `Revision/Inputs/` | Staged revision inputs included in the release |
| `Revision/Archive/` | Required original-analysis checkpoint files |
| `Revision/Reference/` | Input manifests and provenance records |
| `Revision/Results/` | Detailed revision results archive |
| `Revision/Publication_outputs/` | Revised publication figures and tables |
| `Reproducibility/Original/` | Recorded original verification reports |
| `Reproducibility/Revision/` | Recorded revision verification reports |
| `scripts/` | Original environment and release preparation utilities |

Historical verification records may retain absolute paths
from the original Windows execution environment. These paths
document previous executions and are not intended as paths
that repository users must recreate.

The original selection-sensitivity figure under `figures/`
is retained as an original-analysis output. The revised Figure 4
with interquartile ranges is provided separately under
`Revision/Publication_outputs/`.


## Citation and attribution

Please cite the original GSE29642 study and GEO record when using the source expression data. A citation for the resulting reanalysis manuscript can be added once that manuscript is published. Platform, GO and annotation sources must also be acknowledged according to their respective terms.


## Release and verification notes

The repository contains curated analytical outputs rather than
all intermediate runtime files.

The original `scripts/prepare_release.py` utility documents the
earlier original-analysis release preparation procedure. It is
not a packaging tool for the expanded revision release.

Consult `DATA_AVAILABILITY.md` for external input acquisition,
version information and checksum requirements before running
either workflow.

The recorded computational verification was conducted on
Windows. No independent cross-platform validation is claimed.

## Associated manuscript

Beyond High-Loading Genes: Robustness of PCA-Based Functional
Interpretation and Expression Agreement in Hypoxia and
Photosynthesis in an Arabidopsis–Botrytis CATMA Time Course

Ola Barakat and Medhat Kamel Ali.

Manuscript under revision.

## Restoring external inputs

Use `scripts/restore_external_inputs.py` to restore the
external reference files at their required relative paths.

See the External input restoration section of
[DATA_AVAILABILITY.md](DATA_AVAILABILITY.md)
for commands, manual acquisition requirements and
verification limits.

## Manuscript materials and output index

The final supplementary methods, figures, tables and
data files are retained in `Manuscript_supplements/`.

See [MANUSCRIPT_OUTPUT_INDEX.md](MANUSCRIPT_OUTPUT_INDEX.md)
for the correspondence between manuscript items and
repository outputs.
