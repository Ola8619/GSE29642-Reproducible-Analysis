# NCBI BLAST+ requirements

## Recorded software version

The sequence-based probe assessment in the revision workflow
used NCBI BLAST+ version 2.17.0+.

BLAST+ is an external dependency and is not installed by
environment.yml.

## Installation

Obtain NCBI BLAST+ from the official distribution:

https://ftp.ncbi.nlm.nih.gov/blast/executables/blast+/

Use the recorded version when reproducing the documented
analysis.

Make the BLAST+ executable directory accessible through
the system PATH.

## Version verification

From a terminal, check:

```bash
blastn -version
makeblastdb -version
blastdbcmd -version
```

These commands check software availability and versions.
They do not perform biological sequence analyses.

## Reference sequences

The revision workflow uses Ensembl Plants release 58
Arabidopsis thaliana TAIR10 cDNA and ncRNA sequences.

The exact input filenames, download sources and SHA-256
fingerprints are documented in DATA_AVAILABILITY.md.

## Analysis scope

BLASTn was used to assess sequence support for recorded
probe-to-locus assignments.

The workflow does not perform a complete de novo
genome-wide probe reassignment.

## Reproducibility

The recorded verification was performed on Windows.

BLAST database binary files may contain differences
associated with database construction and metadata.

The recorded audit included content-level comparisons
of extracted sequence records.

No independent cross-platform validation is claimed.
