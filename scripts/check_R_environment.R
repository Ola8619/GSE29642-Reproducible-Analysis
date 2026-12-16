# Read-only check: does not install or modify R packages.
expected <- c(
  BiocManager = "1.30.26",
  clusterProfiler = "4.16.0",
  `org.At.tair.db` = "3.21.0",
  AnnotationDbi = "1.70.0",
  GO.db = "3.21.0",
  GOSemSim = "2.34.0"
)
cat("R version:", as.character(getRversion()), "
")
cat("Expected R version: 4.5.0
")
if (requireNamespace("BiocManager", quietly=TRUE)) {
  cat("Bioconductor version:", as.character(BiocManager::version()), "
")
}
bad <- getRversion() != package_version("4.5.0")
for (name in names(expected)) {
  installed <- if (requireNamespace(name, quietly=TRUE))
    as.character(packageVersion(name)) else "MISSING"
  match <- identical(installed, unname(expected[[name]]))
  cat(sprintf("%-20s expected=%-10s observed=%-10s %s
", name, expected[[name]], installed, if (match) "OK" else "MISMATCH"))
  if (!match) bad <- TRUE
}
if (bad) {
  cat("FAIL: R environment differs from recorded environment.
")
  quit(save="no", status=1)
}
cat("PASS: R versions match recorded environment.
")
