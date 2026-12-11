"""Leitura dos XLSX em modo somente leitura."""
from openpyxl import load_workbook

from .common import digest, require
from .contracts import CONTRACT, FILES


def read_sources(root):
    """Preserve nonempty rows, physical row numbers, literal formulas and file hashes."""
    tables, snapshots, sources = {}, [], []
    for version, filename in FILES.items():
        path = root / filename
        before = digest(path.read_bytes())
        book = load_workbook(path, read_only=True, data_only=False)
        try:
            for sheet in book:
                sheet.reset_dimensions()
                rows = []
                for number, cells in enumerate(sheet.iter_rows(), 1):
                    values = [({'formula': c.value} if c.data_type == 'f' else c.value) for c in cells]
                    if not any(v is not None for v in values):
                        continue
                    require(not any(c.data_type == 'e' for c in cells), 'Excel error: ' + sheet.title)
                    snapshots.append({'version': version, 'sheet': sheet.title, 'row': number, 'values': values})
                    rows.append((number, values))
                key = (version, sheet.title)
                if key not in CONTRACT:
                    continue
                headers = CONTRACT[key].split('|')
                require(rows and rows[0] == (1, headers), 'Header mismatch: ' + str(key))
                mapped = []
                for number, values in rows[1:]:
                    require(len(values) <= len(headers) and not any(isinstance(v, dict) for v in values), 'Invalid normalized row: ' + str(key))
                    values = values + [None] * (len(headers) - len(values))
                    mapped.append(dict(zip(headers, values), _source=[version, sheet.title, number]))
                tables[key] = mapped
        finally:
            book.close()
        require(before == digest(path.read_bytes()), 'Source changed during read: ' + version)
        sources.append({'version': version, 'filename': filename, 'sha256': before})
    require(set(tables) == set(CONTRACT), 'Missing contracted sheets')
    return tables, snapshots, sources

