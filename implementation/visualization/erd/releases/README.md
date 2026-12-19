# PharmacyOS ERD Releases

This directory stores versioned ERD archive packages.

## Files

- `pharmacyos_erd_release_*.zip`: Complete ERD documentation packages.
- `release_metadata_*.json`: Metadata for each release.
- `*.zip.sha256`: Archive checksum files.
- `RELEASE_CATALOG.csv`: Release history.

## Integrity Verification

Each archive is checked using:

1. ZIP integrity validation.
2. Archive SHA-256 checksum.
3. Per-file SHA-256 comparison against the artifact manifest.
4. Archive file count verification.

## Source of Truth

The active working artifacts remain under the parent `erd/`
directory. Release ZIP files are snapshots and should not be
used as working directories.

All archives in this directory are local project backups.
They are not cloud or off-site backups.
