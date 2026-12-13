"""Exportação exclusivamente local e interna, sem publicação automática."""
import csv
from pathlib import Path
from tempfile import TemporaryDirectory

from .common import digest, encode, require


def write_package(output, tables, snapshots, sources):
    """Internal package only. Atomic new directory; never overwrite or write into Git."""
    output = output.resolve()
    require(not output.exists() and output.parent.is_dir(), 'Output must be a new directory')
    require(not any((p / '.git').exists() for p in (output, *output.parents)), 'Output inside Git is forbidden')
    versions = {s['version'] for s in sources} & {'v09', 'v11'}
    require(len(versions) == 1, 'Exactly one supported library version required')
    version = next(iter(versions))
    manifest = dict(schema_version='0.1-draft', bundle_version=f'{version}-internal-draft', scope='internal', state='draft', files=[])
    with TemporaryDirectory(dir=output.parent) as temp:
        stage = Path(temp) / 'bundle'; stage.mkdir()
        for entity, rows in sorted(dict(tables, source_rows=snapshots, source_files=sources).items()):
            rows = sorted(rows, key=encode)
            for fmt in ('jsonl', 'csv') if entity not in ('source_rows', 'source_files') else ('jsonl',):
                path = stage / f'{entity}.{fmt}'
                if fmt == 'jsonl':
                    path.write_text(''.join(encode(r) + '\n' for r in rows), encoding='utf-8', newline='\n')
                else:
                    fields = sorted({k for r in rows for k in r})
                    # Complete coverage leaves the expansion queue empty; retain its header.
                    if not fields and entity == 'expansion_queue':
                        fields = ['descriptor_id', 'source']
                    with path.open('w', encoding='utf-8', newline='') as stream:
                        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator='\n'); writer.writeheader()
                        for row in rows:
                            writer.writerow({k: encode(v) if isinstance(v, (list, dict, bool)) else v for k, v in row.items()})
                manifest['files'].append(dict(path=path.name, entity=entity, rows=len(rows), sha256=digest(path.read_bytes())))
        (stage / 'manifest.json').write_text(encode(manifest) + '\n', encoding='utf-8', newline='\n')
        require(not output.exists(), 'Output appeared during export')
        stage.rename(output)
    return manifest

