# R / Bioconductor requirements

The `environment.yml` file configures **Python only**. The successful recorded analysis used **R 4.5.0** and **Bioconductor 3.21**. These external packages were recorded:

| Package | Recorded version |
|---|---|
| BiocManager | 1.30.26 |
| clusterProfiler | 4.16.0 |
| org.At.tair.db | 3.21.0 |
| AnnotationDbi | 1.70.0 |
| GO.db | 3.21.0 |
| GOSemSim | 2.34.0 |

## Setup and verification

1. Install R 4.5.0 separately and ensure `Rscript` is discoverable from the terminal. On Windows, if needed, set `RSCRIPT_PATH` to the executable's full path before starting JupyterLab.
2. In a new R session, install Bioconductor 3.21 using an available BiocManager version (this is **not** performed automatically by the notebook):

   ```r
   install.packages("BiocManager")
   BiocManager::install(version = "3.21")
   BiocManager::install(c("clusterProfiler", "org.At.tair.db", "AnnotationDbi", "GO.db", "GOSemSim"))
   ```

3. Run `Rscript scripts/check_R_environment.R` to see installed versions and whether they agree with the recorded environment. Exact historical versions may require an archived package repository or environment lock; simply installing from current Bioconductor may produce newer package versions. Do not claim numerical reproduction without checking.
4. Start JupyterLab from the repository root; STEP 37 in the notebook checks required R packages and does not install them.

A successful R version check is **not** a replacement for a fresh-kernel run of the full notebook.
