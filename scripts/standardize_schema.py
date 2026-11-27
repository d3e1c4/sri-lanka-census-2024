#!/usr/bin/env python3
"""Rename census column headers, preserving data and Excel cell references.
Run from the repository using Python with openpyxl installed.
Default: preview only. --apply: write all six CSV/XLSX pairs after preflight.
"""
import argparse
import csv
import re
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
RENAMES = {
    'district': 'district_name',
    'ds_division': 'ds_name',
    'year': 'census_year',
    'population_total': 'total_population',
    'age_0_14': 'age_00_14',
    'indian_tamil': 'indian_tamil_malaiyaga_thamilar',
    'sri_lanka_muslim': 'sri_lanka_moor_muslim',
}
EXPECTED = {
    'district/population_by_sex_and_age': (25, 9),
    'district/population_by_ethnicity': (25, 13),
    'district/population_by_religion': (25, 9),
    'district/migrant_population_by_reason': (25, 12),
    'ds_division/population_by_sex_and_age': (340, 10),
    'gn_division/population_by_sex_and_age': (14008, 39),
}


def renamed(s):
    return RENAMES.get(s, s)


def label(s):
    if not isinstance(s, str):
        return s
    if s.endswith('_difference'):
        return renamed(s[:-len('_difference')]) + '_difference'
    return renamed(s)


def check(condition, message):
    if not condition:
        raise ValueError(message)


def cell_text(value):
    if value is None:
        return ''
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    check(DATA.is_dir(), f'Data directory not found: {DATA}')
    pending = []
    changes = 0
    with TemporaryDirectory(prefix='schema_stage_', dir=ROOT) as tmp:
        stage = Path(tmp)
        for stem, (nrows, ncols) in EXPECTED.items():
            cp = DATA / (stem + '.csv')
            xp = DATA / (stem + '.xlsx')
            with cp.open(encoding='utf-8-sig', newline='') as f:
                old, *rows = list(csv.reader(f))
            check(len(old) == ncols and len(rows) == nrows,
                  f'{stem}: unexpected dimensions')
            new = [renamed(h) for h in old]
            check(len(set(new)) == len(new), f'{stem}: duplicate headers')
            check(all(re.fullmatch(r'[a-z][a-z0-9_]*', h) for h in new),
                  f'{stem}: invalid header')
            check('district_name' in new and 'census_year' in new,
                  f'{stem}: geographic/year column missing')
            wb = load_workbook(xp)
            try:
                ws = wb['GN_Data' if stem.startswith('gn_division/') else 'cleaned_data']
                xheaders = [ws.cell(1, c).value for c in range(1, ncols + 1)]
                check([renamed(h) for h in xheaders] == new,
                      f'{stem}: CSV/XLSX headers do not agree')
                check(ws.max_column == ncols and ws.max_row == nrows + 1,
                      f'{stem}: unexpected workbook dimensions')
                for i, (row, xrow) in enumerate(zip(rows, ws.iter_rows(min_row=2, values_only=True)), 2):
                    check(len(row) == ncols, f'{stem}: malformed CSV row {i}')
                    for j, (v, xv) in enumerate(zip(row, xrow)):
                        check(v == cell_text(xv),
                              f'{stem}: CSV/XLSX mismatch at row {i}, {new[j]}: {v!r} != {xv!r}. Check step 01 / formatting.')
                # Existing formulas use cell ranges. Refuse unexpected structured
                # references to renamed headers instead of silently breaking them.
                for other in wb.worksheets:
                    if other is ws:
                        continue
                    for row in other.iter_rows():
                        for cell in row:
                            if cell.data_type == 'f':
                                check(not any('[' + h + ']' in cell.value for h in RENAMES),
                                      f'{stem}: structured formula needs review at {other.title}!{cell.coordinate}')
                for c, h in enumerate(new, 1):
                    ws.cell(1, c).value = h
                for table in ws.tables.values():
                    for col in table.tableColumns:
                        col.name = renamed(col.name)
                if 'data_dictionary' in wb.sheetnames:
                    dd = wb['data_dictionary']
                    for c in dd['A']:
                        if isinstance(c.value, str):
                            c.value = renamed(c.value)
                    definitions = [c.value for c in dd['A']]
                    check(all(h in definitions for h in new), f'{stem}: dictionary missing header')
                if 'validation' in wb.sheetnames:
                    for row in wb['validation'].iter_rows():
                        for c in row:
                            if isinstance(c.value, str) and c.data_type != 'f':
                                c.value = label(c.value)
                pairs = [(a, b) for a, b in zip(old, new) if a != b]
                changes += len(pairs)
                print(f'[OK] {stem}: {nrows:,} rows, {ncols} columns')
                for a, b in pairs:
                    print(f'  {a} -> {b}')
                if args.apply:
                    sc = stage / (stem + '.csv')
                    sx = stage / (stem + '.xlsx')
                    sc.parent.mkdir(parents=True, exist_ok=True)
                    with sc.open('w', encoding='utf-8', newline='') as f:
                        csv.writer(f, lineterminator='\n').writerows([new, *rows])
                    wb.save(sx)
                    pending.extend([(sc, cp), (sx, xp)])
            finally:
                wb.close()
        if args.apply:
            # Stage every output before replacing any source file.
            for src, dest in pending:
                shutil.move(str(src), str(dest))
    print('-' * 50)
    print(f'Dataset pairs checked: {len(EXPECTED)}')
    print(f'CSV headers renamed: {changes}')
    print('Mode:', 'APPLY' if args.apply else 'DRY RUN')


if __name__ == '__main__':
    main()
