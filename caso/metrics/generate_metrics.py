#!/usr/bin/env python3
"""Genera el catálogo de métricas de la sesión 04: 2,000 y 10,000 métricas.

Uso (desde la raíz del repo):
  uv run caso/metrics/generate_metrics.py            # escribe metrics_2k.jsonl y metrics_10k.jsonl

De dónde sale cada métrica:
- core: las 90 de core.md, escritas a mano, con su SQL verificado. Son las certificadas: el
  equipo de datos las revisó y tienen dueño. Están en los dos catálogos.
- slice: una medida (venta, ticket, compradores…) cortada por región, segmento, comercio,
  método de pago o mes. Así crecen los catálogos reales: cada equipo registra su corte.
- variant: otra área que usa la misma palabra con otra regla ("Cliente activo 60 días · Producto").
  Son los vecinos difíciles: se parecen mucho a la que buscas y no son.
- legacy: versiones viejas, marcadas obsoletas, que nadie borró.

Todo es determinista (semilla fija): el catálogo de 10k contiene al de 2k y cada métrica
tiene el mismo id en los dos.
"""
import itertools, json, random, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SEED = 20261212

AREAS = ['Finanzas', 'Comercial', 'Marketing', 'Operaciones', 'Riesgo', 'Planeación',
         'Tesorería', 'BI Regional', 'Producto', 'Cobranza', 'Lealtad', 'Expansión']


def parse_core():
    text = (HERE / 'core.md').read_text(encoding='utf-8')
    out = []
    for block in re.split(r'^### ', text, flags=re.M)[1:]:
        lines = block.strip().splitlines()
        name, area = [x.strip() for x in lines[0].split('·')]
        f = {}
        for ln in lines[1:]:
            m = re.match(r'- (alias|def|sql|fuente): (.+)$', ln)
            if m:
                f[m.group(1)] = m.group(2).strip()
        out.append(dict(name=name, area=area, aliases=[a.strip() for a in f.get('alias', '').split(',') if a.strip()],
                        definition=f['def'], sql=f.get('sql'), source=f.get('fuente'),
                        status='certificada', family='core'))
    return out


# --- slice: medida × cortes ---------------------------------------------------
MEASURES = [
    (['Venta con IVA', 'Monto vendido', 'Importe con IVA'], 'Suma de `total` con IVA', 'SUM(t.total)'),
    (['Venta sin IVA', 'Ingreso sin IVA', 'Importe neto de IVA'], 'Suma de `total` sin IVA (`SUM(total) / 1.16`)', 'SUM(t.total) / 1.16'),
    (['Transacciones', 'Número de compras', 'Operaciones'], 'Conteo de transacciones', 'COUNT(*)'),
    (['Ticket promedio', 'Compra promedio'], 'Promedio de `total` por transacción, con IVA', 'AVG(t.total)'),
    (['Unidades', 'Piezas vendidas'], 'Suma de `cantidad`', 'SUM(t.cantidad)'),
    (['Compradores', 'Clientes con compra'], 'Clientes distintos con al menos una compra', 'COUNT(DISTINCT t.cliente)'),
    (['Ticket mediano'], 'Mediana de `total` por transacción, con IVA', 'MEDIAN(t.total)'),
    (['Precio promedio'], 'Promedio de `precio_unitario`, con IVA', 'AVG(t.precio_unitario)'),
    (['IVA cobrado'], 'IVA contenido en `total`: `SUM(total) - SUM(total) / 1.16`', 'SUM(t.total) - SUM(t.total) / 1.16'),
    (['Compra máxima'], 'Mayor `total` de una sola transacción, con IVA', 'MAX(t.total)'),
]
COMERCIOS = ['Abarrotes La Esperanza', 'Café Tres Volcanes', 'Farmacia del Centro', 'Ferretería Don Beto',
             'Lavandería Burbujas', 'Librería Mar Abierto', 'Panadería La Espiga', 'Papelería El Lápiz',
             'Taller Mecánico Ruiz', 'Tortillería Lupita', 'Veterinaria Patitas', 'Óptica Visión Clara']
MESES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio']
METODOS = {'TDC': 'pagadas con tarjeta de crédito (TDC)', 'TDD': 'pagadas con tarjeta de débito (TDD)',
           'EFECTIVO': 'pagadas en efectivo', 'SPEI': 'pagadas por transferencia SPEI'}
DIMS = {
    'region': [(r, f'región {r}', f'de clientes de la región {r}', f"c.region = '{r}'") for r in ['Norte', 'Centro', 'Sur', 'Occidente']],
    'segmento': [(s, f'segmento {s}', f'de clientes del segmento {s}', f"c.segmento = '{s}'") for s in ['Premium', 'Estándar', 'Básico']],
    'comercio': [(c, c, f'de {c}', f"t.comercio = '{c}'") for c in COMERCIOS],
    'metodo': [(m, m, METODOS[m], f"t.metodo = '{m}'") for m in METODOS],
    'mes': [(m, m.capitalize(), f'de {m} de 2026', f"month(t.fecha) = {i + 1}") for i, m in enumerate(MESES)],
    'trimestre': [('T1', 'T1 2026', 'del primer trimestre de 2026', 't.fecha < DATE \'2026-04-01\''),
                  ('T2', 'T2 2026', 'del segundo trimestre de 2026', 't.fecha >= DATE \'2026-04-01\'')],
}
SLICE_DEFS = [
    '{m} {f}.',
    '{m}, solo transacciones {f}.',
    '{m} considerando únicamente las transacciones {f}.',
    'Corte de reporte: {m} {f}.',
]


def slices(rng):
    keys = list(DIMS)
    combos = []
    for r in (1, 2, 3):
        for ks in itertools.combinations(keys, r):
            if 'mes' in ks and 'trimestre' in ks:
                continue
            combos.extend(itertools.product(*[DIMS[k] for k in ks]))
    out = []
    for combo in combos:
        for names, phrase, expr in MEASURES:
            name = rng.choice(names)
            label = ' · '.join(v[1] for v in combo)
            parts = [v[2] for v in combo]
            f = parts[0] if len(parts) == 1 else ', '.join(parts[:-1]) + ' y ' + parts[-1]
            where = ' AND '.join(v[3] for v in combo)
            area = rng.choice(AREAS)
            out.append(dict(
                name=f'{name} · {label}', area=area, aliases=[],
                definition=rng.choice(SLICE_DEFS).format(m=phrase, f=f) + f' Lo publica {area}.',
                sql=f'SELECT ROUND({expr}, 2) FROM transacciones t JOIN clientes c USING (cliente) WHERE {where}',
                source=None, status='no certificada', family='slice'))
    return out


# --- variant: la misma palabra, otra regla --------------------------------------
CANALES = ['', ' en la app', ' en sucursal', ' en el sitio web']


def variants(rng):
    out = []

    def add(name, area, definition, aliases, sql=None, source=None):
        out.append(dict(name=name, area=area, aliases=aliases, definition=definition, sql=sql,
                        source=source, status='no certificada', family='variant'))

    for dias, n, canal in itertools.product([30, 60, 90, 120, 180], [1, 2, 3, 4, 5], CANALES):
        area = rng.choice(AREAS)
        desde = f"DATE '2026-06-30' - INTERVAL {dias} DAY"
        sql = None if canal else f'SELECT COUNT(*) FROM (SELECT cliente FROM transacciones WHERE fecha > {desde} GROUP BY 1 HAVING COUNT(*) >= {n})'
        add(f'Cliente activo {dias} días{canal}', area,
            f'Cliente con al menos {n} compra{"s" if n > 1 else ""}{canal} en los {dias} días previos al corte. Definición propia de {area}.',
            ['clientes activos', 'cliente vigente'], sql, None if not canal else 'eventos del canal digital (no está en el caso)')
    for n, meses in itertools.product([2, 3, 4, 5, 6], [1, 2, 3, 4]):
        area = rng.choice(AREAS)
        add(f'Cliente recurrente ({n}+ compras, {meses}+ meses)', area,
            f'Cliente con {n} o más compras repartidas en al menos {meses} meses distintos del semestre. Así lo cuenta {area}.',
            ['cliente que regresa', 'recompra'],
            f"SELECT COUNT(*) FROM (SELECT cliente FROM transacciones GROUP BY 1 HAVING COUNT(*) >= {n} AND COUNT(DISTINCT month(fecha)) >= {meses})")
    for dias, canal in itertools.product([30, 45, 60, 90, 120, 150, 180], CANALES):
        area = rng.choice(AREAS)
        add(f'Cliente inactivo {dias} días{canal}', area,
            f'Cliente registrado sin compras{canal} en los {dias} días previos al corte. Regla de {area}.',
            ['cliente dormido', 'cliente sin compras'],
            None if canal else f"SELECT COUNT(*) FROM clientes WHERE cliente NOT IN (SELECT cliente FROM transacciones WHERE fecha > DATE '2026-06-30' - INTERVAL {dias} DAY)",
            None if not canal else 'eventos del canal digital (no está en el caso)')
    for base, comp in [('enero', 'febrero'), ('febrero', 'marzo'), ('marzo', 'abril'), ('abril', 'mayo'), ('mayo', 'junio'), ('T1', 'T2')]:
        for tipo, area in [('clientes', rng.choice(AREAS)), ('ingresos', rng.choice(AREAS)), ('transacciones', rng.choice(AREAS))]:
            add(f'Churn de {tipo} {base}–{comp}', area,
                f'Porcentaje de {tipo} de {base} que no se repiten en {comp}. {area} lo reporta mensualmente.',
                ['tasa de abandono', 'deserción', 'fuga'])
    for umbral, metodo in itertools.product([1000, 2000, 3000, 4000, 5000, 7500, 10000, 15000], ['', 'TDC', 'TDD', 'EFECTIVO', 'SPEI']):
        area = rng.choice(AREAS)
        filtro = f" AND metodo = '{metodo}'" if metodo else ''
        add(f'Transacción de alto monto (>{umbral:,}{" " + metodo if metodo else ""})', area,
            f'Transacción con `total` mayor a {umbral:,} MXN{" pagada con " + metodo if metodo else ""}. Umbral de {area}.',
            ['compra grande', 'ticket alto', 'operación de alto valor'],
            f'SELECT COUNT(*) FROM transacciones WHERE total > {umbral}{filtro}')
    for umbral, base in itertools.product([2000, 5000, 8000, 10000, 15000, 20000, 30000], ['total', 'TDC', 'sin IVA']):
        area = rng.choice(AREAS)
        expr = {'total': 'SUM(total)', 'TDC': "SUM(total) FILTER (WHERE metodo = 'TDC')", 'sin IVA': 'SUM(total) / 1.16'}[base]
        add(f'Cliente de alto valor ({base} > {umbral:,})', area,
            f'Cliente con gasto {"con tarjeta de crédito" if base == "TDC" else base} mayor a {umbral:,} MXN en el semestre. Criterio de {area}.',
            ['cliente VIP', 'mejores clientes', 'cliente top'],
            f'SELECT COUNT(*) FROM (SELECT cliente FROM transacciones GROUP BY 1 HAVING {expr} > {umbral})')
    for n, ventana in itertools.product([5, 10, 20, 30, 40, 50], ['mes', 'trimestre', 'semestre']):
        area = rng.choice(AREAS)
        add(f'Comercio activo ({n}+ ventas por {ventana})', area,
            f'Comercio con al menos {n} ventas en el último {ventana} cerrado. Regla de {area}.',
            ['comercio operando', 'comercio vigente'])
    for metodos, area in [(('TDC', 'TDD', 'SPEI'), 'Cobranza'), (('TDC',), 'Lealtad'), (('TDD', 'TDC'), 'BI Regional'),
                          (('TDC', 'TDD'), 'Producto'), (('TDD',), 'Tesorería'), (('TDC', 'SPEI'), 'Planeación')]:
        lista = ', '.join(f"'{m}'" for m in metodos)
        add(f'Pago con tarjeta', area,
            f'Para {area}, pago con tarjeta son las transacciones con `metodo IN ({lista})`.',
            ['pagos con tarjeta', 'tarjeta'], f'SELECT COUNT(*) FROM transacciones WHERE metodo IN ({lista})')
    for iva, area in [(1.16, 'Planeación'), (1.0, 'Expansión'), (1.16, 'BI Regional'), (1.08, 'Comercial frontera'), (1.16, 'Cobranza')]:
        add(f'Revenue', area,
            f'{area} reporta revenue como `SUM(total) / {iva}`{" (IVA de frontera, 8%)" if iva == 1.08 else ""}{" con IVA incluido" if iva == 1.0 else ""}, solo de comercios con más de 30 ventas.',
            ['ingresos', 'facturación', 'ventas'])
    for metrica, area, regla in [('Ticket promedio', 'Finanzas', 'sin IVA: `AVG(total) / 1.16`'), ('Ticket promedio', 'Riesgo', 'solo TDC, sin outliers mayores a 20,000 MXN'),
                                 ('Ticket promedio', 'Marketing', 'por cliente, no por transacción'), ('Mejor mes', 'Finanzas', 'por revenue sin IVA'),
                                 ('Mejor mes', 'Marketing', 'por clientes compradores distintos'), ('Mejor mes', 'Riesgo', 'por monto con TDC'),
                                 ('Frecuencia de compra', 'Lealtad', 'compras por cliente activo de Marketing'),
                                 ('Valor de vida del cliente', 'Producto', 'con 5 años de vida y sin descuento')]:
        add(f'{metrica}', area, f'Para {area}, {metrica.lower()} se calcula {regla}.', [])
    return out


def legacy(core, rng):
    out = []
    for m in core:
        if rng.random() < 0.5:
            continue
        year = rng.choice([2022, 2023, 2024, 2025])
        out.append(dict(name=f'{m["name"]} (versión {year})', area=m['area'], aliases=m['aliases'][:2],
                        definition=f'OBSOLETA desde {year + 1}: usa «{m["name"]} · {m["area"]}». Antes se calculaba con el corte del sistema anterior y {rng.choice(["IVA del 15%", "sin las ventas en efectivo", "con meses de 30 días", "incluyendo pruebas internas"])}.',
                        sql=None, source='sistema anterior (no está en el caso)', status='obsoleta', family='legacy'))
    return out


def main():
    rng = random.Random(SEED)
    core = parse_core()
    sprawl = slices(rng) + variants(rng) + legacy(core, rng)
    hard = [m for m in sprawl if m['family'] != 'slice']
    soft = [m for m in sprawl if m['family'] == 'slice']
    rng.shuffle(soft)
    rng.shuffle(hard)
    # los vecinos difíciles entran desde el catálogo de 2k: es donde se ponen interesantes
    ordered = hard + soft
    rng2 = random.Random(SEED + 1)
    first = ordered[:1910]
    rest = ordered[1910:]
    rng2.shuffle(first)
    rng2.shuffle(rest)
    allm = core + first + rest
    seen, uniq = set(), []
    for m in allm:
        key = (m['name'], m['area'])
        if key not in seen:
            seen.add(key)
            uniq.append(m)
    for i, m in enumerate(uniq, 1):
        m['id'] = f'MET-{i:05d}'
    for size, fname in [(2000, 'metrics_2k.jsonl'), (10000, 'metrics_10k.jsonl')]:
        rows = uniq[:size]
        with open(HERE / fname, 'w', encoding='utf-8') as f:
            for m in rows:
                f.write(json.dumps({k: m[k] for k in ['id', 'name', 'area', 'aliases', 'definition', 'sql', 'source', 'status', 'family']}, ensure_ascii=False) + '\n')
        fams = {}
        for m in rows:
            fams[m['family']] = fams.get(m['family'], 0) + 1
        print(f'{fname}: {len(rows):,} métricas · {fams}')
    if len(uniq) < 10000:
        raise SystemExit(f'Solo hay {len(uniq)} métricas distintas: faltan cortes para llegar a 10,000')


if __name__ == '__main__':
    main()
