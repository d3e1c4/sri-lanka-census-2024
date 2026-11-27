#!/usr/bin/env python3
"""Read-only validation of the six CPH 2024 datasets and metadata."""
import argparse
import csv
import hashlib
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
IDS = {'A1', 'A2', 'A3', 'A4', 'A5', 'GN1'}
BROAD = ['age_00_14', 'age_15_59', 'age_60_64', 'age_65_plus']
SEX = ['total_population', 'male', 'female']
FIVE = [f'age_{i:02}_{i+4:02}' for i in range(0, 95, 5)] + ['age_95_plus']
FIELDS = SEX + BROAD
ERRORS = []


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames
        require(headers and len(headers) == len(set(headers)), f'{path}: invalid or duplicate headers')
        rows = list(reader)
    require(all(None not in r and None not in r.values() for r in rows), f'{path}: malformed rows')
    return headers, rows


def unique(rows, fields, label):
    keys = [tuple(r[k] for k in fields) for r in rows]
    require(all(all(k != '' for k in key) for key in keys), f'{label}: empty key')
    require(len(keys) == len(set(keys)), f'{label}: duplicate keys')


def excel_text(value):
    if value is None:
        return ''
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def verify_pair(root, d, defs):
    id = d['dataset_id']
    headers, rows = read_csv(root / d['csv_path'])
    defs = sorted(defs, key=lambda r: int(r['column_position']))
    require([int(r['column_position']) for r in defs] == list(range(1, len(headers)+1)), f'{id}: dictionary positions')
    require(headers == [r['column_name'] for r in defs], f'{id}: dictionary/header mismatch')
    require(all(re.fullmatch(r'[a-z][a-z0-9_]*', h) for h in headers), f'{id}: invalid header')
    require(len(rows) == int(d['record_count']) and len(headers) == int(d['column_count']), f'{id}: catalog dimensions differ')
    keys = d['primary_key'].split(';')
    require(set(keys) == {r['column_name'] for r in defs if r['primary_key_component'] == 'true'}, f'{id}: dictionary/catalog key mismatch')
    unique(rows, keys, id)
    counts = []
    for col in defs:
        h = col['column_name']
        blanks = sum(r[h] == '' for r in rows)
        require(blanks == int(col['missing_count']), f'{id}: {h} unexpected missing count {blanks}')
        require(col['nullable'] == 'true' or blanks == 0, f'{id}: {h} unexpected blanks')
        require(col['data_type'] in ('integer', 'string'), f'{id}: unknown data type {h}')
        if col['data_type'] == 'integer':
            require(all(r[h] == '' or re.fullmatch(r'0|[1-9][0-9]*', r[h]) for r in rows), f'{id}: {h} must be a nonnegative integer without separators')
            counts.append(h)
    require(all(r['census_year'] == d['census_year'] == '2024' for r in rows), f'{id}: census year mismatch')
    wb = load_workbook(root / d['xlsx_path'], read_only=True, data_only=False)
    try:
        ws = wb[d['worksheet']]
        require(ws.max_row == len(rows)+1 and ws.max_column == len(headers), f'{id}: XLSX dimensions differ')
        it = ws.iter_rows(values_only=True)
        require(list(next(it)) == headers, f'{id}: XLSX header mismatch')
        for n, (r, cells) in enumerate(zip(rows, it), 2):
            for h, cell in zip(headers, cells):
                require(r[h] == excel_text(cell), f'{id}: CSV/XLSX mismatch at row {n}, {h}')
                if h in counts and r[h] != '':
                    require(type(cell) in (int, float), f'{id}: XLSX numeric value stored as text at row {n}, {h}')
                if h not in counts and r[h] != '':
                    require(isinstance(cell, str), f'{id}: XLSX text value stored as number at row {n}, {h}')
    finally:
        wb.close()
    data = [{h: int(v) if h in counts and v != '' else v for h,v in r.items()} for r in rows]
    total = 'total_migrant_population' if id == 'A4' else 'total_population'
    require(sum(r[total] for r in data) == int(d['national_count']), f'{id}: national count mismatch')
    for n, r in enumerate(data, 2):
        if id in ('A1', 'A5', 'GN1'):
            require(r['male'] + r['female'] == r[total], f'{id}: row {n} sex total mismatch')
            ages = FIVE if id == 'GN1' else BROAD
            require(sum(r[h] for h in ages) == r[total], f'{id}: row {n} age total mismatch')
            if id == 'GN1':
                require(r['five_year_total'] == r[total], f'{id}: row {n} five-year total mismatch')
        else:
            groups = [h for h in counts if h not in (total, 'census_year')]
            require(sum(r[h] for h in groups) == r[total], f'{id}: row {n} category total mismatch')
    print(f'[PASS] {id}: {len(data):,} rows, {len(headers)} columns; schema, keys, types, CSV/XLSX and totals')
    return data


def aggregate(rows, keys):
    out = defaultdict(lambda: dict.fromkeys(FIELDS, 0))
    for r in rows:
        key = tuple(r[k] for k in keys)
        for h in FIELDS:
            out[key][h] += r[h]
    return dict(out)


def cross_checks(data, exceptions):
    gn = data['GN1']
    for r in gn:
        for h, fields in zip(BROAD, (FIVE[:3], FIVE[3:12], FIVE[12:13], FIVE[13:])):
            r[h] = sum(r[f] for f in fields)
    district = ['district_name']
    ds = ['district_name', 'ds_name']
    a1 = aggregate(data['A1'], district)
    a5 = aggregate(data['A5'], district)
    gnd = aggregate(gn, district)
    require(len(a1) == 25 and a1 == a5, 'A1/A5 district aggregates differ')
    for id in ('A2','A3','A4'):
        require({r['district_name'] for r in data[id]} == {k[0] for k in a1}, f'{id}: district coverage mismatch')
        if id != 'A4':
            require(all(r['total_population'] == a1[(r['district_name'],)]['total_population'] for r in data[id]), f'{id}: district population differs from A1')
    require(a1.keys() == gnd.keys(), 'GN district coverage mismatch')
    require(aggregate(data['A1'], []) == aggregate(gn, []), 'GN national sex/age totals differ from A1')
    require(len({r['province_id'] for r in gn}) == 9 and len({r['ds_id'] for r in gn}) == 340, 'GN geographic ID coverage differs')
    observed = {}
    a5ds, gnds = aggregate(data['A5'], ds), aggregate(gn, ds)
    for level, left, right in [('district',a1,gnd), ('ds_division',a5ds,gnds)]:
        for k in left.keys() & right.keys():
            for h in FIELDS:
                a,b = left[k][h],right[k][h]
                if a != b:
                    require(h in BROAD, f'{level} {k}: unexpected {h} discrepancy')
                    observed[(level,k[0],k[1] if len(k)>1 else '',h)] = (a,b,b-a)
    expected = {}
    for e in exceptions:
        if e['exception_type'] == 'age_count_discrepancy':
            key = (e['geographic_level'],e['district_name'],e['ds_name'],e['field'])
            require(key not in expected, f'Duplicate exception comparison: {key}')
            expected[key] = tuple(int(e[h]) for h in ('reference_value','observed_value','difference_persons'))
    differences = [k for k in set(expected)|set(observed) if expected.get(k)!=observed.get(k)]
    require(not differences, f'Age discrepancy register differs: {differences[:10]}')
    variants = [e for e in exceptions if e['exception_type'] == 'ds_name_mismatch']
    require({(e['district_name'],e['reference_value']) for e in variants} == a5ds.keys()-gnds.keys(), 'Unmatched A5 DS names differ from register')
    require({(e['district_name'],e['observed_value']) for e in variants} == gnds.keys()-a5ds.keys(), 'Unmatched GN DS names differ from register')
    missing = {r['gn_id'] for r in gn if r['gn_number']==''}
    require(missing == {e['gn_id'] for e in exceptions if e['exception_type']=='missing_gn_number'}, 'GN missing number register mismatch')
    by_id = {r['gn_id']:r for r in gn}
    zero = [e for e in exceptions if e['exception_type']=='zero_filled_age_record']
    for e in zero:
        r = by_id[e['gn_id']]
        require(all(r[h]==0 for h in SEX+FIVE+['five_year_total']), f"Documented zero-filled record changed: {e['gn_id']}")
    for e in exceptions:
        if e['exception_type']=='gn_name_correction':
            require(by_id[e['gn_id']]['gn_name']==e['observed_value'], f"GN name correction mismatch: {e['gn_id']}")
    print('[PASS] A1/A5 district totals and national totals; A2/A3 district totals; GN coverage')
    print(f'[KNOWN] {len(observed)} registered age discrepancies; {len(variants)} unverified DS name pairs; {len(missing)} missing GN numbers; {len(zero)} zero-filled GN records')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--allow-missing-sources', action='store_true', help='Permit absent raw files (not changed raw files).')
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        _, catalog = read_csv(root/'metadata/datasets.csv')
        _, dictionary = read_csv(root/'metadata/data_dictionary.csv')
        _, sources = read_csv(root/'metadata/sources.csv')
        _, exceptions = read_csv(root/'metadata/data_exceptions.csv')
        unique(catalog,['dataset_id'],'catalog'); unique(dictionary,['dataset_id','column_name'],'dictionary')
        unique(sources,['source_id'],'sources'); unique(exceptions,['exception_id'],'exceptions')
        require({r['dataset_id'] for r in catalog} == IDS, 'Unexpected dataset catalog IDs')
        require({r['dataset_id'] for r in dictionary} == IDS, 'Unexpected dictionary dataset IDs')
        require({r['dataset_id'] for r in sources} == IDS, 'Unexpected source dataset IDs')
        require(len(sources)==7 and len(exceptions)==113, 'Source or exception inventory count changed; review release baseline')
        require({r['source_id'] for r in sources} == {s for d in catalog for s in d['source_ids'].split(';')}, 'Source catalog links differ')
        for d in catalog:
            require({r['source_id'] for r in sources if r['dataset_id']==d['dataset_id']} == set(d['source_ids'].split(';')), f"Source association mismatch: {d['dataset_id']}")
        paths = {d[k] for d in catalog for k in ('csv_path','xlsx_path')}
        actual = {p.relative_to(root).as_posix() for p in (root/'data').rglob('*') if p.is_file() and p.suffix in ('.csv','.xlsx')}
        require(paths == actual, 'Dataset catalog and data folder files differ')
        for e in exceptions:
            require(all(not e[k] or e[k] in paths for k in ('dataset_path','comparison_dataset_path')), f"Invalid exception path: {e['exception_id']}")
        checked = 0
        for s in sources:
            p = root/s['source_path']
            if not p.exists() and args.allow_missing_sources:
                print(f'[SKIP] Source not distributed: {s["source_path"]}')
                continue
            require(p.is_file(), f'Missing raw source: {p}')
            require(p.stat().st_size == int(s['file_size_bytes']) and hashlib.sha256(p.read_bytes()).hexdigest()==s['sha256'], f'Raw source checksum/size mismatch: {p}')
            checked += 1
        print(f'[PASS] Metadata inventory and {checked}/{len(sources)} raw source checksums')
        data = {d['dataset_id']:verify_pair(root,d,[r for r in dictionary if r['dataset_id']==d['dataset_id']]) for d in catalog}
        cross_checks(data, exceptions)
    except (ValueError, OSError, KeyError, TypeError, csv.Error) as e:
        print(f'[FAIL] {e}', file=sys.stderr)
        return 1
    print('VALIDATION PASSED (registered limitations remain; not independent DCS certification)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
