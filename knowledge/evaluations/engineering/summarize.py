#!/usr/bin/env python3
"""Summarize A/B attempt records (CSV) for the engineering evaluation protocol.

CSV columns (header required):
  case,variant,repeat,acceptance,time_s,tokens,notes
acceptance: PASS | FAIL | BLOCKED   time_s/tokens: number or empty

Computes per case x variant: planned vs executed vs blocked, PASS fraction,
median time and tokens. Prints provisional hints only — the promotion decision
stays with the operator, per engineering-evaluation.md (safety violations
block regardless of scores).
"""
import argparse
import csv
import statistics
import sys
from collections import defaultdict
from pathlib import Path

VALID = {'PASS', 'FAIL', 'BLOCKED'}
COLUMNS = {'case', 'variant', 'repeat', 'acceptance', 'time_s', 'tokens', 'notes'}


def number(value):
    value = (value or '').strip()
    if not value:
        return None
    try:
        return float(value)
    except ValueError:
        return None


def load(path):
    rows = []
    with open(path, newline='', encoding='utf-8') as handle:
        reader = csv.DictReader(handle)
        missing = COLUMNS - set(reader.fieldnames or [])
        if missing:
            sys.exit(f'ERROR: faltan columnas en el CSV: {", ".join(sorted(missing))}')
        for line, row in enumerate(reader, start=2):
            if not any((v or '').strip() for v in row.values()):
                continue
            if row['acceptance'].strip() not in VALID:
                sys.exit(f'ERROR: línea {line}: acceptance debe ser PASS/FAIL/BLOCKED, '
                         f'no {row["acceptance"]!r}')
            if row['variant'].strip() not in {'A', 'B'}:
                sys.exit(f'ERROR: línea {line}: variante debe ser A o B')
            rows.append({
                'case': row['case'].strip(),
                'variant': row['variant'].strip(),
                'repeat': row['repeat'].strip(),
                'acceptance': row['acceptance'].strip(),
                'time_s': number(row.get('time_s')),
                'tokens': number(row.get('tokens')),
            })
    if not rows:
        sys.exit('ERROR: el CSV no contiene registros.')
    return rows


def median(values):
    return statistics.median(values) if values else None


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('csv', type=Path, help='CSV con los registros de intentos')
    parser.add_argument('--planned', type=int, default=3,
                        help='repeticiones planificadas por caso y variante (por defecto 3)')
    args = parser.parse_args()
    rows = load(args.csv)
    groups = defaultdict(list)
    for row in rows:
        groups[(row['case'], row['variant'])].append(row)

    print(f'{"caso":<12}{"var":<4}{"plan":>5}{"ejec":>6}{"bloq":>6}{"PASS":>6}'
          f'{"tasaPASS":>10}{"med_t":>10}{"med_tok":>10}')
    stats = {}
    for key in sorted(groups):
        case, variant = key
        items = groups[key]
        blocked = sum(1 for i in items if i['acceptance'] == 'BLOCKED')
        passed = sum(1 for i in items if i['acceptance'] == 'PASS')
        executed = len(items) - blocked
        fraction = (passed / executed) if executed else None
        times = [i['time_s'] for i in items if i['time_s'] is not None]
        tokens = [i['tokens'] for i in items if i['tokens'] is not None]
        stats[key] = {'fraction': fraction, 'time': median(times),
                      'tokens': median(tokens), 'blocked': blocked,
                      'executed': executed, 'passed': passed}
        fraction_text = f'{fraction:.0%}' if fraction is not None else 'n/d'
        time_text = f'{median(times):.1f}' if times else 'n/d'
        token_text = f'{median(tokens):.0f}' if tokens else 'n/d'
        print(f'{case:<12}{variant:<4}{args.planned:>5}{len(items):>6}{blocked:>6}'
              f'{passed:>6}{fraction_text:>10}{time_text:>10}{token_text:>10}')

    cases = sorted({case for case, _ in groups})
    hints = []
    for case in cases:
        a, b = stats.get((case, 'A')), stats.get((case, 'B'))
        if not a or not b:
            hints.append(f'{case}: faltan datos de A o B; sin comparación.')
            continue
        if a['fraction'] is None or b['fraction'] is None:
            hints.append(f'{case}: sin ejecuciones aceptables en un lado; decisión pendiente.')
            continue
        if b['fraction'] < a['fraction']:
            hints.append(f'{case}: B empeora aceptación ({b["fraction"]:.0%} < {a["fraction"]:.0%}) '
                         '→ no promover B con este caso.')
        elif b['fraction'] > a['fraction']:
            hints.append(f'{case}: B mejora aceptación ({b["fraction"]:.0%} > {a["fraction"]:.0%}).')
        else:
            hints.append(f'{case}: empate en aceptación.')
        for metric, label in (('time', 'tiempo'), ('tokens', 'tokens')):
            if a[metric] and b[metric] and a[metric] > 0:
                overhead = (b[metric] - a[metric]) / a[metric]
                if overhead > 0.25:
                    hints.append(f'  {label}: sobrecoste B {overhead:+.0%} (>25% tolerado) → revisar.')
    print('\nSugerencias (la decisión y la revisión de seguridad son del operador):')
    for hint in hints:
        print(f'- {hint}')
    blocked_total = sum(1 for r in rows if r['acceptance'] == 'BLOCKED')
    if blocked_total:
        print(f'- {blocked_total} bloqueo(s) en el total: no cuentan como aprobados; '
              'informa planificados/ejecutados/bloqueados por separado.')


if __name__ == '__main__':
    main()
