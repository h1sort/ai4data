#!/usr/bin/env python3
"""Construye la capa de modelos del caso y corre sus tests. El copiloto escribe; el test decide.

Uso (desde la raíz del repo):
  uv run sesiones/05/lab-models/build.py
  uv run sesiones/05/lab-models/build.py --only dim_clientes     # solo los tests con ese texto en el nombre
  uv run sesiones/05/lab-models/build.py --show 10               # hasta 10 filas por test que falla
Opciones: [--models carpeta] [--tests carpeta] [--only texto] [--show 5]

Modelos: cada archivo de models/ es UN SELECT. Se corren en orden de nombre y cada uno queda
como tabla con su nombre sin el prefijo: 04_dim_clientes.sql -> tabla dim_clientes.
Las tablas crudas del caso ya están cargadas como `transacciones` y `clientes`.

Tests: cada archivo de tests/ es UN SELECT que devuelve las filas que rompen la regla.
0 filas = pasa. Es la misma convención de los tests singulares de dbt.
Los tests no se tocan: cambiarlos para que pasen es ajustar la prueba después de ver el resultado.

La base queda en lab-models/out/case.duckdb (ignorada por git) para que la explores.
"""
import argparse, re, sys, time
from pathlib import Path

try:
    import duckdb
except ImportError:
    sys.exit('Falta duckdb. Desde la raíz del repo: uv sync')

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]

ap = argparse.ArgumentParser(description='Construye los modelos del caso y corre sus tests.')
ap.add_argument('--models', default=str(HERE / 'models'), help='carpeta de modelos (un SELECT por archivo)')
ap.add_argument('--tests', default=str(HERE / 'tests'), help='carpeta de tests (un SELECT por archivo)')
ap.add_argument('--only', help='solo los tests con este texto en el nombre, p. ej. dim_clientes')
ap.add_argument('--show', type=int, default=5, help='filas que se muestran por test que falla')
args = ap.parse_args()

RAW = {
    'transacciones': ('caso/transacciones.csv', "{'id': 'VARCHAR', 'fecha': 'DATE', 'cliente': 'VARCHAR', "
                      "'comercio': 'VARCHAR', 'metodo': 'VARCHAR', 'cantidad': 'INTEGER', "
                      "'precio_unitario': 'DECIMAL(10,2)', 'total': 'DECIMAL(10,2)'}"),
    'clientes': ('caso/clientes.csv', "{'cliente': 'VARCHAR', 'region': 'VARCHAR', 'segmento': 'VARCHAR', "
                 "'fecha_alta': 'DATE'}"),
}


def table_name(path):
    return re.sub(r'^\d+_', '', path.stem)


def sql_of(path):
    return path.read_text(encoding='utf-8').strip().rstrip(';')


def is_empty(sql):
    return not [l for l in sql.splitlines() if l.strip() and not l.strip().startswith('--')]


def first_line(err):
    return str(err).strip().splitlines()[0]


out = HERE / 'out'
out.mkdir(exist_ok=True)
db_path = out / 'case.duckdb'
db_path.unlink(missing_ok=True)
con = duckdb.connect(str(db_path))
for name, (csv, cols) in RAW.items():
    con.execute(f"CREATE TABLE {name} AS SELECT * FROM read_csv('{(ROOT / csv).as_posix()}', header = true, columns = {cols})")

print('Modelos')
broken = set()
for path in sorted(Path(args.models).glob('*.sql')):
    name = table_name(path)
    if is_empty(sql_of(path)):
        print(f'  ·  {name:<28} vacío: te toca escribirlo')
        continue
    t0 = time.perf_counter()
    try:
        con.execute(f'CREATE OR REPLACE TABLE {name} AS {sql_of(path)}')
        rows = con.execute(f'SELECT COUNT(*) FROM {name}').fetchone()[0]
        print(f'  ✓  {name:<28} {rows:>6,} filas   {time.perf_counter() - t0:.2f} s')
    except duckdb.Error as e:
        broken.add(name)
        print(f'  ✗  {name:<28} no corre: {first_line(e)}')

print('\nTests')
tests = sorted(Path(args.tests).glob('*.sql'))
if args.only:
    tests = [t for t in tests if args.only in t.stem]
passed = failed = errors = 0
for path in tests:
    try:
        cur = con.execute(sql_of(path))
        cols = [d[0] for d in cur.description]
        bad = cur.fetchall()
    except duckdb.Error as e:
        errors += 1
        msg = first_line(e)
        hint = re.search(r'Table with name (\w+) does not exist', msg)
        if hint:
            why = f'el modelo {hint.group(1)} ' + ('no corrió (arriba dice por qué)' if hint.group(1) in broken else 'falta')
        else:
            why = msg
        print(f'  ?  {path.stem:<44} no corre: {why}')
        continue
    if not bad:
        passed += 1
        print(f'  ✓  {path.stem}')
        continue
    failed += 1
    print(f'  ✗  {path.stem:<44} {len(bad)} fila(s) rompen la regla')
    print('       ' + ' | '.join(cols))
    for row in bad[:args.show]:
        print('       ' + ' | '.join('NULL' if v is None else str(v) for v in row))
    if len(bad) > args.show:
        print(f'       … y {len(bad) - args.show} más (--show {len(bad)} para verlas)')

print(f'\n{passed} en verde · {failed} en rojo · {errors} sin correr · de {len(tests)} tests')
print(f'Base: {db_path.relative_to(ROOT).as_posix()}')
sys.exit(0 if failed == errors == 0 else 1)
