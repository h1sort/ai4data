#!/usr/bin/env python3
"""Escribe las preguntas de la sesión 04 con su respuesta calculada por código.

Uso (desde la raíz del repo):
  uv run caso/metrics/build_questions.py

Cada pregunta dice qué métricas certificadas debe traer la búsqueda (`expected`). La
respuesta no se escribe a mano: se corre el SQL de esa métrica en core.md. Si la pregunta
es ambigua, trae las dos definiciones con su número y lo correcto es preguntar.

Tipos:
- exact: usa el nombre, la sigla o un sinónimo del catálogo. Terreno de la búsqueda por palabras.
- paraphrase: dice lo mismo con otras palabras. Terreno de los embeddings.
- ambiguous: dos definiciones certificadas; la búsqueda debe traer las dos.

Las preguntas se escribieron antes de correr cualquier buscador (ver PREDICCIONES.md en
sesiones/04): nadie las ajustó para que ganara alguno.
"""
import json, sys
from pathlib import Path

import duckdb

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from generate_metrics import parse_core  # noqa: E402

QUESTIONS = [
    # id, tipo, pregunta, métricas esperadas ("Nombre · Área")
    ('R01', 'exact', '¿Cuál es la tasa de abandono según Marketing?', ['Tasa de abandono · Marketing']),
    ('R02', 'paraphrase', '¿Qué porcentaje de los clientes que compraron entre enero y marzo ya no volvieron a comprar entre abril y junio?', ['Tasa de abandono · Marketing']),
    ('R03', 'exact', '¿Cuál es la exposición de crédito del semestre?', ['Exposición de crédito · Riesgo']),
    ('R04', 'paraphrase', '¿Cuánto dinero tenemos expuesto en compras hechas con crédito?', ['Exposición de crédito · Riesgo']),
    ('R05', 'ambiguous', '¿Cuál fue el mejor mes?', ['Mejor mes · Comercial', 'Mejor mes · Operaciones']),
    ('R06', 'paraphrase', '¿En qué mes entró más dinero por ventas?', ['Mejor mes · Comercial']),
    ('R07', 'exact', '¿Cuántos clientes reactivados hay?', ['Cliente reactivado · Marketing']),
    ('R08', 'paraphrase', '¿Cuántos clientes volvieron a comprar en mayo o junio después de pasar marzo y abril sin hacerlo?', ['Cliente reactivado · Marketing']),
    ('R09', 'ambiguous', '¿Cuál es el valor de vida del cliente, en MXN?', ['Valor de vida del cliente · Marketing', 'Valor de vida del cliente · Finanzas']),
    ('R10', 'paraphrase', '¿Cuánto vale un comprador a lo largo de tres años, descontado al 12% anual, en MXN?', ['Valor de vida del cliente · Finanzas']),
    ('R11', 'exact', '¿Cuál es el ARPU según Finanzas, en MXN?', ['Ingreso por cliente · Finanzas']),
    ('R12', 'ambiguous', '¿Cuál es el ingreso por cliente, en MXN?', ['Ingreso por cliente · Finanzas', 'Ingreso por cliente · Marketing']),
    ('R13', 'exact', '¿Cuántas operaciones relevantes para PLD hubo?', ['Transacción de alto monto · Cumplimiento']),
    ('R14', 'paraphrase', '¿Cuántas compras en efectivo tendríamos que revisar por prevención de lavado de dinero?', ['Transacción de alto monto · Cumplimiento']),
    ('R15', 'exact', '¿Cuál es la concentración de ventas en el top 10, en porcentaje?', ['Concentración de ventas · Finanzas']),
    ('R16', 'paraphrase', '¿Qué tanto de lo que vendemos depende de nuestros diez clientes más grandes, en porcentaje?', ['Concentración de ventas · Finanzas']),
    ('R17', 'ambiguous', '¿Cuántos clientes recurrentes tenemos?', ['Cliente recurrente · Marketing', 'Cliente recurrente · Comercial']),
    ('R18', 'exact', '¿Cuántos clientes nuevos hubo según Comercial?', ['Cliente nuevo · Comercial']),
    ('R19', 'paraphrase', '¿Cuántas personas hicieron su primerísima compra entre abril y junio?', ['Cliente nuevo · Comercial']),
    ('R20', 'exact', '¿Cuál es la participación digital, en porcentaje?', ['Participación digital · Producto']),
    ('R21', 'paraphrase', '¿Qué porcentaje del dinero ya no nos llega en billetes y monedas?', ['Participación digital · Producto']),
    ('R22', 'exact', '¿Cuánto dan las ventas mismas tiendas, en porcentaje?', ['Ventas mismas tiendas · Comercial']),
    ('R23', 'paraphrase', 'Si solo cuento los comercios que vendieron en los dos trimestres, ¿cuánto crecieron, en porcentaje?', ['Ventas mismas tiendas · Comercial']),
    ('R24', 'exact', '¿Cuál es nuestro NPS?', ['NPS · Marketing']),
    ('R25', 'paraphrase', '¿Cuántos minutos tarda un agente en contestar por primera vez cuando un cliente pide ayuda?', ['Tiempo de primera respuesta · Atención a clientes']),
    ('R26', 'ambiguous', '¿Cuántos comercios activos hay?', ['Comercio activo · Operaciones', 'Comercio activo · Comercial']),
    ('R27', 'exact', '¿Cuánto IVA trasladado hubo en el semestre, en MXN?', ['IVA trasladado · Finanzas']),
    ('R28', 'exact', '¿Cuál es la venta promedio diaria según Finanzas, en MXN?', ['Venta promedio diaria · Finanzas']),
]

HIDDEN = [
    ('H01', 'paraphrase', '¿Cada cuántos días regresa a comprar un cliente, en promedio?', ['Días entre compras · Marketing']),
    ('H02', 'paraphrase', '¿Cuántos clientes nunca han pagado con nada que no sea efectivo?', ['Clientes solo efectivo · Riesgo']),
    ('H03', 'paraphrase', '¿Cuántos días tarda en promedio un cliente que se registró este año en estrenarse comprando?', ['Tiempo a primera compra · Marketing']),
    ('H04', 'exact', '¿Cuál es la retención trimestral, en porcentaje?', ['Retención trimestral · Marketing']),
    ('H05', 'exact', '¿Cuántos clientes inactivos hay?', ['Cliente inactivo · Marketing']),
    ('H06', 'paraphrase', 'Sin IVA, ¿cuánto nos deja en promedio cada uno de los clientes registrados, compre o no, en MXN?', ['Ingreso por cliente · Finanzas']),
    ('H07', 'exact', '¿Cuál fue el mejor mes para Operaciones?', ['Mejor mes · Operaciones']),
    ('H08', 'exact', '¿Cuántos clientes de alto valor hay según Riesgo?', ['Cliente de alto valor · Riesgo']),
]


def build(items, core, db):
    by_key = {f"{m['name']} · {m['area']}": m for m in core}
    out = []
    for qid, kind, text, expected in items:
        for e in expected:
            if e not in by_key:
                raise SystemExit(f'{qid}: no existe la métrica certificada {e!r}')
        row = {'id': qid, 'kind': kind, 'question': text, 'expected': expected, 'ambiguous': kind == 'ambiguous'}

        def value(m):
            if not m['sql']:
                return None
            v = db.execute(m['sql']).fetchone()[0]
            return round(float(v), 2) if isinstance(v, float) else (str(v) if not isinstance(v, int) else v)
        if kind == 'ambiguous':
            row['definitions'] = [{'definition': e, 'answer': value(by_key[e])} for e in expected]
            row['answer'] = None
        else:
            row['answer'] = value(by_key[expected[0]])
        row['answerable'] = kind == 'ambiguous' or row['answer'] is not None
        out.append(row)
    return out


def main():
    core = parse_core()
    db = duckdb.connect()
    for t in ('transacciones', 'clientes'):
        db.execute(f"CREATE TABLE {t} AS SELECT * FROM read_csv('{(ROOT / 'caso' / f'{t}.csv').as_posix()}')")
    for items, fname in [(QUESTIONS, 'questions_04.jsonl'), (HIDDEN, 'hidden_04.jsonl')]:
        rows = build(items, core, db)
        (HERE / fname).write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows), encoding='utf-8')
        print(f'{fname}: {len(rows)} preguntas')
        for r in rows:
            ans = r['answer'] if not r['ambiguous'] else ' | '.join(str(d['answer']) for d in r['definitions'])
            print(f"  {r['id']} {r['kind']:10} {str(ans):22} {r['question'][:70]}")


if __name__ == '__main__':
    main()
