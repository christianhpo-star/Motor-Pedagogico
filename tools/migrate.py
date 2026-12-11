"""Local, read-only migration of the pedagogical workbooks. No public exporter."""
import argparse
from pathlib import Path

from .common import digest, encode
from .contracts import CONTRACT, FILES
from .normalize import normalize
from .package import write_package
from .source import read_sources


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-dir', type=Path, required=True)
    parser.add_argument('--library-version', choices=('v09', 'v11'), default='v09', help='Exact library source contract (default: v09 for backward compatibility)')
    parser.add_argument('--output', type=Path, help='Explicit local internal export; omit for read-only audit')
    args = parser.parse_args()
    rows, snapshots, sources = read_sources(args.source_dir, args.library_version)
    tables = normalize(rows, args.library_version)
    print(encode({'counts': {k: len(v) for k, v in tables.items()}, 'source_rows': len(snapshots), 'workbooks': len(sources), 'mode': 'internal export' if args.output else 'audit only'}))
    if args.output:
        write_package(args.output, tables, snapshots, sources)


if __name__ == '__main__':
    main()
