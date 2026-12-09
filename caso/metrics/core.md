# Catálogo de métricas · núcleo

Fuente del catálogo de la sesión 04. Cada métrica es un bloque `### Nombre · Área`, con
sinónimos (`alias`), definición (`def`) y, si se puede calcular con las tablas del caso,
su SQL de DuckDB (`sql`). Las que viven en otros sistemas dicen su `fuente`.
`generate_metrics.py` lee este archivo y lo expande a 2,000 y 10,000 métricas.

Tablas del caso: `transacciones` (id, fecha, cliente, comercio, metodo, cantidad,
precio_unitario, total) y `clientes` (cliente, region, segmento, fecha_alta).
Corte: 30 de junio de 2026. `total` ya incluye IVA (16%).

## Ventas e ingresos

### Revenue · Finanzas
- alias: ingresos, ingresos netos, facturación
- def: Suma de `total` sin IVA, es decir `SUM(total) / 1.16`. Es lo que la empresa reporta como ingreso propio.
- sql: SELECT ROUND(SUM(total) / 1.16, 2) FROM transacciones

### Revenue · Comercial
- alias: ventas, facturación, lo vendido
- def: Suma de `total` tal cual, con IVA. Es lo que pagó el cliente en caja.
- sql: SELECT ROUND(SUM(total), 2) FROM transacciones

### Monto total vendido · Comercial
- alias: venta total, total vendido, importe vendido
- def: Suma de `total` con IVA. Una sola definición. Si la pregunta dice "sin IVA", se divide entre 1.16.
- sql: SELECT ROUND(SUM(total), 2) FROM transacciones

### Venta bruta · Finanzas
- alias: ventas brutas, ingreso bruto
- def: Suma de `cantidad × precio_unitario` antes de cualquier ajuste, con IVA. En este caso coincide con la suma de `total`; se reporta aparte porque en el ERP incluye devoluciones.
- sql: SELECT ROUND(SUM(cantidad * precio_unitario), 2) FROM transacciones

### Ingreso neto · Finanzas
- alias: ventas netas, ingreso neto de devoluciones
- def: Revenue de Finanzas (sin IVA) menos devoluciones del periodo. Las devoluciones viven en el sistema de posventa.
- fuente: ERP de posventa, tabla devoluciones (no está en el caso)

### IVA trasladado · Finanzas
- alias: impuesto cobrado, IVA cobrado, IVA de ventas
- def: Parte del `total` que corresponde al IVA: `SUM(total) - SUM(total) / 1.16`.
- sql: SELECT ROUND(SUM(total) - SUM(total) / 1.16, 2) FROM transacciones

### GMV · Producto
- alias: valor bruto de mercancía, gross merchandise value, volumen transaccionado
- def: Valor total de las órdenes que pasan por la plataforma, con IVA, incluidas las canceladas antes de cobrar. Producto lo usa para medir tamaño del marketplace.
- fuente: eventos de checkout del producto (no está en el caso)

### Ticket promedio · Comercial
- alias: compra promedio, valor promedio por transacción, AOV, average order value
- def: Promedio de `total` por transacción, con IVA: `AVG(total)`. Una sola definición.
- sql: SELECT ROUND(AVG(total), 2) FROM transacciones

### Ticket mediano · Finanzas
- alias: mediana de compra, compra típica
- def: Mediana de `total` por transacción, con IVA. Finanzas la prefiere al promedio porque no la mueven las compras grandes.
- sql: SELECT ROUND(MEDIAN(total), 2) FROM transacciones

### Unidades vendidas · Operaciones
- alias: piezas vendidas, volumen de unidades, artículos vendidos
- def: Suma de `cantidad` de todas las transacciones.
- sql: SELECT SUM(cantidad) FROM transacciones

### Precio unitario promedio · Comercial
- alias: precio promedio, precio medio
- def: Promedio simple de `precio_unitario` por transacción, con IVA.
- sql: SELECT ROUND(AVG(precio_unitario), 2) FROM transacciones

### Precio unitario promedio · Finanzas
- alias: precio promedio ponderado, precio medio por unidad
- def: Precio ponderado por unidades: `SUM(total) / SUM(cantidad)`, con IVA. Pesa más donde se vendieron más piezas.
- sql: SELECT ROUND(SUM(total) / SUM(cantidad), 2) FROM transacciones

### Número de transacciones · Operaciones
- alias: transacciones, compras, número de compras, operaciones
- def: Conteo de filas de `transacciones`. Cada fila es una compra.
- sql: SELECT COUNT(*) FROM transacciones

### Venta promedio diaria · Comercial
- alias: venta diaria, ventas por día
- def: Monto total vendido con IVA dividido entre los días con al menos una venta.
- sql: SELECT ROUND(SUM(total) / COUNT(DISTINCT fecha), 2) FROM transacciones

### Venta promedio diaria · Finanzas
- alias: ingreso diario promedio
- def: Revenue de Finanzas (sin IVA) dividido entre los días calendario del periodo, haya o no ventas. Del 1 de enero al 30 de junio de 2026 son 181 días.
- sql: SELECT ROUND(SUM(total) / 1.16 / 181, 2) FROM transacciones

### Crecimiento mensual de ventas · Comercial
- alias: crecimiento mes contra mes, MoM, variación mensual
- def: Cambio porcentual del monto vendido con IVA de un mes contra el mes anterior: `(mes - mes anterior) / mes anterior × 100`.
- sql: WITH m AS (SELECT strftime(fecha, '%Y-%m') AS mes, SUM(total) AS v FROM transacciones GROUP BY 1) SELECT ROUND((MAX(v) FILTER (WHERE mes = '2026-06') - MAX(v) FILTER (WHERE mes = '2026-05')) / MAX(v) FILTER (WHERE mes = '2026-05') * 100, 1) FROM m

### Run rate anual · Finanzas
- alias: ingreso anualizado, tasa anualizada
- def: Revenue de Finanzas (sin IVA) del último mes cerrado multiplicado por 12.
- sql: SELECT ROUND(SUM(total) / 1.16 * 12, 2) FROM transacciones WHERE strftime(fecha, '%Y-%m') = '2026-06'

### Run rate anual · Comercial
- alias: venta anualizada, proyección anual
- def: Monto vendido con IVA del último trimestre cerrado multiplicado por 4.
- sql: SELECT ROUND(SUM(total) * 4, 2) FROM transacciones WHERE fecha BETWEEN DATE '2026-04-01' AND DATE '2026-06-30'

### Mejor mes · Comercial
- alias: mes con más ventas, mes pico, mejor mes del año
- def: Mes con el mayor monto vendido con IVA.
- sql: SELECT strftime(fecha, '%Y-%m') FROM transacciones GROUP BY 1 ORDER BY SUM(total) DESC LIMIT 1

### Mejor mes · Operaciones
- alias: mes con más movimiento, mes de mayor actividad
- def: Mes con el mayor número de transacciones, sin importar el monto.
- sql: SELECT strftime(fecha, '%Y-%m') FROM transacciones GROUP BY 1 ORDER BY COUNT(*) DESC LIMIT 1

### Día de la semana con más ventas · Comercial
- alias: mejor día, día pico
- def: Día de la semana (lunes a domingo) con el mayor monto vendido con IVA.
- sql: SELECT dayname(fecha) FROM transacciones GROUP BY 1 ORDER BY SUM(total) DESC LIMIT 1

### Estacionalidad mensual · Planeación
- alias: índice estacional, patrón mensual
- def: Venta de cada mes dividida entre el promedio mensual del semestre. Arriba de 1, mes fuerte; abajo de 1, mes flojo.
- sql: WITH m AS (SELECT strftime(fecha, '%Y-%m') AS mes, SUM(total) AS v FROM transacciones GROUP BY 1) SELECT mes, ROUND(v / AVG(v) OVER (), 2) FROM m ORDER BY mes

### Participación por comercio · Comercial
- alias: share por comercio, peso del comercio, mezcla de comercios
- def: Monto vendido con IVA de un comercio dividido entre el monto vendido total, en porcentaje.
- sql: SELECT comercio, ROUND(SUM(total) * 100 / SUM(SUM(total)) OVER (), 1) FROM transacciones GROUP BY 1 ORDER BY 2 DESC

### Comercio líder · Comercial
- alias: comercio top, comercio que más vende
- def: Comercio con el mayor monto vendido con IVA en el periodo.
- sql: SELECT comercio FROM transacciones GROUP BY 1 ORDER BY SUM(total) DESC LIMIT 1

### Comercio con más crecimiento · Comercial
- alias: comercio que más creció
- def: Comercio con el mayor crecimiento porcentual del segundo trimestre (abril a junio) contra el primero (enero a marzo), monto con IVA.
- sql: SELECT comercio FROM transacciones GROUP BY 1 ORDER BY SUM(total) FILTER (WHERE fecha >= DATE '2026-04-01') / SUM(total) FILTER (WHERE fecha < DATE '2026-04-01') DESC LIMIT 1

### Comercio activo · Operaciones
- alias: comercio operando, comercio con ventas
- def: Comercio con al menos una venta en el último mes cerrado (junio de 2026).
- sql: SELECT COUNT(DISTINCT comercio) FROM transacciones WHERE strftime(fecha, '%Y-%m') = '2026-06'

### Comercio activo · Comercial
- alias: comercio vigente
- def: Comercio con al menos 40 ventas en el semestre (enero a junio de 2026).
- sql: SELECT COUNT(*) FROM (SELECT comercio FROM transacciones GROUP BY 1 HAVING COUNT(*) >= 40)

### Transacciones por comercio por día · Operaciones
- alias: densidad de ventas, ventas diarias por comercio
- def: Número de transacciones dividido entre comercios y entre días con venta.
- sql: SELECT ROUND(COUNT(*) / COUNT(DISTINCT comercio) / COUNT(DISTINCT fecha), 3) FROM transacciones

### Concentración de ventas · Finanzas
- alias: dependencia de clientes grandes, concentración top 10
- def: Porcentaje del monto vendido con IVA que aportan los 10 clientes que más compran.
- sql: WITH c AS (SELECT cliente, SUM(total) AS v FROM transacciones GROUP BY 1) SELECT ROUND((SELECT SUM(v) FROM (SELECT v FROM c ORDER BY v DESC LIMIT 10)) * 100 / SUM(v), 1) FROM c

### Ventas mismas tiendas · Comercial
- alias: same store sales, SSS, ventas comparables
- def: Crecimiento de ventas solo de comercios que vendieron en los dos periodos que se comparan. Excluye aperturas y cierres.
- sql: WITH q AS (SELECT comercio, SUM(total) FILTER (WHERE fecha < DATE '2026-04-01') AS q1, SUM(total) FILTER (WHERE fecha >= DATE '2026-04-01') AS q2 FROM transacciones GROUP BY 1) SELECT ROUND((SUM(q2) - SUM(q1)) * 100 / SUM(q1), 1) FROM q WHERE q1 > 0 AND q2 > 0

### Margen bruto · Finanzas
- alias: margen, utilidad bruta, margen de contribución
- def: Revenue de Finanzas menos costo de lo vendido, entre revenue. El costo viene del inventario de cada comercio.
- fuente: sistema de inventarios (no está en el caso)

### Venta por metro cuadrado · Expansión
- alias: productividad del local, venta por m2
- def: Monto vendido con IVA dividido entre los metros cuadrados del local del comercio.
- fuente: catálogo de inmuebles (no está en el caso)

### Cumplimiento de presupuesto · Finanzas
- alias: real contra presupuesto, budget attainment
- def: Revenue de Finanzas del periodo dividido entre el revenue presupuestado, en porcentaje.
- fuente: archivo de presupuesto anual (no está en el caso)

## Clientes

### Cliente activo · Finanzas
- alias: clientes activos, cliente vigente, base activa
- def: Cliente con al menos una compra en el último trimestre, del 1 de abril al 30 de junio de 2026.
- sql: SELECT COUNT(DISTINCT cliente) FROM transacciones WHERE fecha >= DATE '2026-04-01'

### Cliente activo · Marketing
- alias: clientes activos, cliente comprometido, usuario activo
- def: Cliente con 3 o más compras en el semestre, de enero a junio de 2026.
- sql: SELECT COUNT(*) FROM (SELECT cliente FROM transacciones GROUP BY 1 HAVING COUNT(*) >= 3)

### Cliente recurrente · Marketing
- alias: cliente que regresa, cliente repetidor, recompra
- def: Cliente con 2 o más compras en el semestre, en cualquier comercio.
- sql: SELECT COUNT(*) FROM (SELECT cliente FROM transacciones GROUP BY 1 HAVING COUNT(*) >= 2)

### Cliente recurrente · Comercial
- alias: cliente fiel, cliente leal
- def: Cliente que compró en al menos 2 meses distintos del semestre.
- sql: SELECT COUNT(*) FROM (SELECT cliente FROM transacciones GROUP BY 1 HAVING COUNT(DISTINCT strftime(fecha, '%Y-%m')) >= 2)

### Cliente nuevo · Marketing
- alias: alta nueva, cliente adquirido, registro nuevo
- def: Cliente cuya `fecha_alta` cae en 2026, haya comprado o no.
- sql: SELECT COUNT(*) FROM clientes WHERE fecha_alta >= DATE '2026-01-01'

### Cliente nuevo · Comercial
- alias: primer comprador, primera compra
- def: Cliente cuya primera compra cae en el último trimestre (abril a junio de 2026), sin importar cuándo se dio de alta.
- sql: SELECT COUNT(*) FROM (SELECT cliente, MIN(fecha) AS f FROM transacciones GROUP BY 1) WHERE f >= DATE '2026-04-01'

### Cliente inactivo · Marketing
- alias: cliente dormido, cliente sin compras, cliente frío
- def: Cliente registrado que no compró en los últimos 90 días antes del corte (desde el 2 de abril de 2026), incluidos los que nunca compraron.
- sql: SELECT COUNT(*) FROM clientes WHERE cliente NOT IN (SELECT cliente FROM transacciones WHERE fecha > DATE '2026-04-01')

### Cliente reactivado · Marketing
- alias: cliente recuperado, winback
- def: Cliente que compró en enero o febrero, no compró en marzo ni abril, y volvió a comprar en mayo o junio.
- sql: SELECT COUNT(*) FROM (SELECT cliente FROM transacciones GROUP BY 1 HAVING COUNT(*) FILTER (WHERE fecha < DATE '2026-03-01') > 0 AND COUNT(*) FILTER (WHERE fecha >= DATE '2026-03-01' AND fecha < DATE '2026-05-01') = 0 AND COUNT(*) FILTER (WHERE fecha >= DATE '2026-05-01') > 0)

### Tasa de abandono · Marketing
- alias: churn, tasa de churn, deserción, fuga de clientes
- def: Clientes que compraron en el primer trimestre y no en el segundo, entre clientes que compraron en el primer trimestre, en porcentaje.
- sql: WITH q AS (SELECT cliente, COUNT(*) FILTER (WHERE fecha < DATE '2026-04-01') AS a, COUNT(*) FILTER (WHERE fecha >= DATE '2026-04-01') AS b FROM transacciones GROUP BY 1) SELECT ROUND(COUNT(*) FILTER (WHERE a > 0 AND b = 0) * 100.0 / COUNT(*) FILTER (WHERE a > 0), 1) FROM q

### Tasa de abandono · Finanzas
- alias: churn de ingresos, abandono ponderado
- def: Revenue sin IVA que el primer trimestre aportaban los clientes que no compraron en el segundo, entre el revenue sin IVA del primer trimestre, en porcentaje. Mide dinero perdido, no personas.
- sql: WITH q AS (SELECT cliente, SUM(total) FILTER (WHERE fecha < DATE '2026-04-01') AS a, COUNT(*) FILTER (WHERE fecha >= DATE '2026-04-01') AS b FROM transacciones GROUP BY 1) SELECT ROUND(SUM(a) FILTER (WHERE b = 0) * 100 / SUM(a), 1) FROM q

### Retención trimestral · Marketing
- alias: tasa de retención, retención
- def: Clientes que compraron en el primer y en el segundo trimestre, entre los que compraron en el primero, en porcentaje. Es 100 menos la tasa de abandono de Marketing.
- sql: WITH q AS (SELECT cliente, COUNT(*) FILTER (WHERE fecha < DATE '2026-04-01') AS a, COUNT(*) FILTER (WHERE fecha >= DATE '2026-04-01') AS b FROM transacciones GROUP BY 1) SELECT ROUND(COUNT(*) FILTER (WHERE a > 0 AND b > 0) * 100.0 / COUNT(*) FILTER (WHERE a > 0), 1) FROM q

### Base de clientes · Marketing
- alias: clientes registrados, universo de clientes, padrón
- def: Todos los clientes de la tabla `clientes`, compren o no.
- sql: SELECT COUNT(*) FROM clientes

### Clientes compradores · Comercial
- alias: clientes con compra, compradores únicos, clientes únicos
- def: Clientes distintos con al menos una transacción en el periodo.
- sql: SELECT COUNT(DISTINCT cliente) FROM transacciones

### Tasa de conversión · Marketing
- alias: conversión de registro a compra, activación
- def: Clientes registrados con al menos una compra, entre la base de clientes, en porcentaje.
- sql: SELECT ROUND((SELECT COUNT(DISTINCT cliente) FROM transacciones) * 100.0 / COUNT(*), 1) FROM clientes

### Tiempo a primera compra · Marketing
- alias: días a la primera compra, time to first purchase
- def: Promedio de días entre `fecha_alta` y la primera compra posterior al alta, solo de clientes dados de alta en 2026 que ya compraron.
- sql: SELECT ROUND(AVG(f - fecha_alta), 1) FROM (SELECT c.cliente, c.fecha_alta, MIN(t.fecha) AS f FROM clientes c JOIN transacciones t USING (cliente) WHERE t.fecha >= c.fecha_alta AND c.fecha_alta >= DATE '2026-01-01' GROUP BY 1, 2)

### Frecuencia de compra · Marketing
- alias: compras por cliente, frecuencia
- def: Número de transacciones entre clientes compradores, en el semestre.
- sql: SELECT ROUND(COUNT(*) * 1.0 / COUNT(DISTINCT cliente), 2) FROM transacciones

### Frecuencia de compra · Comercial
- alias: visitas por mes, frecuencia mensual
- def: Promedio de transacciones por cliente comprador por mes: transacciones entre clientes compradores, entre 6 meses.
- sql: SELECT ROUND(COUNT(*) * 1.0 / COUNT(DISTINCT cliente) / 6, 2) FROM transacciones

### Días entre compras · Marketing
- alias: intervalo de recompra, latencia de recompra
- def: Promedio de días entre una compra y la siguiente del mismo cliente, solo clientes con 2 o más compras.
- sql: SELECT ROUND(AVG(d), 1) FROM (SELECT fecha - LAG(fecha) OVER (PARTITION BY cliente ORDER BY fecha) AS d FROM transacciones) WHERE d IS NOT NULL

### Ingreso por cliente · Finanzas
- alias: ARPU, ingreso promedio por usuario, revenue por cliente
- def: Revenue de Finanzas (sin IVA) dividido entre la base de clientes completa, compren o no.
- sql: SELECT ROUND((SELECT SUM(total) / 1.16 FROM transacciones) / COUNT(*), 2) FROM clientes

### Ingreso por cliente · Marketing
- alias: ARPU, gasto por cliente, gasto promedio por comprador
- def: Monto vendido con IVA dividido entre clientes compradores (con al menos una compra).
- sql: SELECT ROUND(SUM(total) / COUNT(DISTINCT cliente), 2) FROM transacciones

### Valor de vida del cliente · Marketing
- alias: CLV, LTV, customer lifetime value, valor del cliente
- def: Gasto promedio por comprador del semestre con IVA, multiplicado por 2 para anualizar y por 3 años de vida esperada.
- sql: SELECT ROUND(SUM(total) / COUNT(DISTINCT cliente) * 2 * 3, 2) FROM transacciones

### Valor de vida del cliente · Finanzas
- alias: CLV, LTV, valor presente del cliente
- def: Revenue sin IVA por comprador del semestre, anualizado, por 3 años, descontado al 12% anual. Siempre es menor que el de Marketing.
- sql: SELECT ROUND(SUM(total) / 1.16 / COUNT(DISTINCT cliente) * 2 * (1 + 1 / 1.12 + 1 / 1.12 ^ 2), 2) FROM transacciones

### Cliente de alto valor · Comercial
- alias: cliente VIP, cliente top, mejores clientes
- def: Cliente cuyo gasto con IVA en el semestre está en el 10% más alto.
- sql: SELECT COUNT(*) FROM (SELECT cliente, SUM(total) AS v FROM transacciones GROUP BY 1) WHERE v >= (SELECT QUANTILE_CONT(v, 0.9) FROM (SELECT SUM(total) AS v FROM transacciones GROUP BY cliente))

### Cliente de alto valor · Riesgo
- alias: cliente de alta exposición, cliente VIP de riesgo
- def: Cliente con más de 10,000 MXN pagados con tarjeta de crédito (TDC) en el semestre.
- sql: SELECT COUNT(*) FROM (SELECT cliente FROM transacciones WHERE metodo = 'TDC' GROUP BY 1 HAVING SUM(total) > 10000)

### Penetración por segmento · Marketing
- alias: cobertura del segmento, activación por segmento
- def: Clientes compradores de un segmento entre los clientes registrados de ese segmento, en porcentaje.
- sql: SELECT segmento, ROUND(COUNT(DISTINCT t.cliente) * 100.0 / COUNT(DISTINCT c.cliente), 1) FROM clientes c LEFT JOIN transacciones t USING (cliente) GROUP BY 1 ORDER BY 1

### Antigüedad promedio · Marketing
- alias: antigüedad del cliente, tenure, edad de la cuenta
- def: Promedio de días entre `fecha_alta` y la fecha de corte (30 de junio de 2026).
- sql: SELECT ROUND(AVG(DATE '2026-06-30' - fecha_alta), 1) FROM clientes

### Clientes multicomercio · Comercial
- alias: clientes cruzados, venta cruzada, cross-sell
- def: Clientes que compraron en 3 o más comercios distintos en el semestre.
- sql: SELECT COUNT(*) FROM (SELECT cliente FROM transacciones GROUP BY 1 HAVING COUNT(DISTINCT comercio) >= 3)

### Clientes por región · Marketing
- alias: distribución geográfica, clientes por zona
- def: Conteo de clientes registrados por `region`.
- sql: SELECT region, COUNT(*) FROM clientes GROUP BY 1 ORDER BY 1

### Satisfacción del cliente · Atención a clientes
- alias: CSAT, calificación de servicio
- def: Porcentaje de encuestas posteriores a un ticket con calificación 4 o 5 de 5.
- fuente: plataforma de encuestas de soporte (no está en el caso)

### NPS · Marketing
- alias: net promoter score, recomendación, promotores menos detractores
- def: Porcentaje de promotores (9-10) menos porcentaje de detractores (0-6) en la encuesta trimestral de recomendación.
- fuente: encuesta trimestral de recomendación (no está en el caso)

### Costo de adquisición · Marketing
- alias: CAC, costo por cliente nuevo, costo de adquirir un cliente
- def: Gasto de marketing del periodo dividido entre clientes nuevos según Marketing.
- fuente: presupuesto de medios y altas (no está en el caso)

## Pagos y riesgo

### Pago con tarjeta · Finanzas
- alias: pagos con tarjeta, tarjeta, plástico
- def: Transacciones con `metodo IN ('TDC', 'TDD')`: crédito y débito.
- sql: SELECT COUNT(*) FROM transacciones WHERE metodo IN ('TDC', 'TDD')

### Pago con tarjeta · Riesgo
- alias: pagos con tarjeta, tarjeta, crédito
- def: Solo transacciones con `metodo = 'TDC'`, tarjeta de crédito. Débito no genera exposición de crédito.
- sql: SELECT COUNT(*) FROM transacciones WHERE metodo = 'TDC'

### Mezcla de métodos de pago · Finanzas
- alias: mix de pagos, distribución por método, participación por método
- def: Porcentaje del monto con IVA pagado con cada `metodo`: TDC, TDD, EFECTIVO y SPEI.
- sql: SELECT metodo, ROUND(SUM(total) * 100 / SUM(SUM(total)) OVER (), 1) FROM transacciones GROUP BY 1 ORDER BY 1

### Participación de efectivo · Finanzas
- alias: uso de efectivo, porcentaje en efectivo, cash share
- def: Monto pagado en EFECTIVO entre monto total, con IVA, en porcentaje.
- sql: SELECT ROUND(SUM(total) FILTER (WHERE metodo = 'EFECTIVO') * 100 / SUM(total), 1) FROM transacciones

### Participación de efectivo · Operaciones
- alias: transacciones en efectivo, porcentaje de operaciones en efectivo
- def: Transacciones en EFECTIVO entre todas las transacciones, en porcentaje. Cuenta operaciones, no dinero: es lo que pesa en el manejo de caja.
- sql: SELECT ROUND(COUNT(*) FILTER (WHERE metodo = 'EFECTIVO') * 100.0 / COUNT(*), 1) FROM transacciones

### Participación digital · Producto
- alias: pagos digitales, digitalización de pagos, pagos electrónicos
- def: Monto pagado con TDC, TDD o SPEI entre el monto total, con IVA, en porcentaje.
- sql: SELECT ROUND(SUM(total) FILTER (WHERE metodo <> 'EFECTIVO') * 100 / SUM(total), 1) FROM transacciones

### Transferencias SPEI · Tesorería
- alias: SPEI, transferencias, pagos por transferencia
- def: Número de transacciones con `metodo = 'SPEI'`, el sistema de transferencias interbancarias de México.
- sql: SELECT COUNT(*) FROM transacciones WHERE metodo = 'SPEI'

### Monto en SPEI · Tesorería
- alias: volumen SPEI, dinero recibido por transferencia
- def: Suma de `total` con IVA de las transacciones pagadas por SPEI.
- sql: SELECT ROUND(SUM(total), 2) FROM transacciones WHERE metodo = 'SPEI'

### Exposición de crédito · Riesgo
- alias: exposición TDC, monto en crédito, saldo expuesto
- def: Suma de `total` con IVA pagado con tarjeta de crédito (TDC) en el semestre.
- sql: SELECT ROUND(SUM(total), 2) FROM transacciones WHERE metodo = 'TDC'

### Ticket promedio con tarjeta · Finanzas
- alias: compra promedio con tarjeta
- def: `AVG(total)` de transacciones con TDC o TDD, con IVA.
- sql: SELECT ROUND(AVG(total), 2) FROM transacciones WHERE metodo IN ('TDC', 'TDD')

### Ticket promedio con tarjeta · Riesgo
- alias: compra promedio con crédito
- def: `AVG(total)` solo de transacciones con TDC, con IVA.
- sql: SELECT ROUND(AVG(total), 2) FROM transacciones WHERE metodo = 'TDC'

### Transacción de alto monto · Riesgo
- alias: compra grande, operación de alto valor, ticket alto
- def: Transacción con `total` mayor a 5,000 MXN, cualquier método.
- sql: SELECT COUNT(*) FROM transacciones WHERE total > 5000

### Transacción de alto monto · Cumplimiento
- alias: operación relevante, operación reportable, umbral PLD
- def: Transacción en EFECTIVO con `total` de 7,500 MXN o más. Es la que se revisa para prevención de lavado de dinero.
- sql: SELECT COUNT(*) FROM transacciones WHERE metodo = 'EFECTIVO' AND total >= 7500

### Efectivo fraccionado · Cumplimiento
- alias: estructuración, pitufeo, smurfing
- def: Clientes con 2 o más compras en EFECTIVO el mismo día. Patrón que Cumplimiento revisa porque puede esconder una operación grande partida en pequeñas.
- sql: SELECT COUNT(DISTINCT cliente) FROM (SELECT cliente, fecha FROM transacciones WHERE metodo = 'EFECTIVO' GROUP BY 1, 2 HAVING COUNT(*) >= 2)

### Tasa de contracargos · Riesgo
- alias: chargebacks, contracargos, disputas
- def: Transacciones con tarjeta disputadas por el tarjetahabiente entre transacciones con tarjeta, en puntos base.
- fuente: archivo de disputas del adquirente (no está en el caso)

### Tasa de rechazo · Producto
- alias: rechazos, declines, pagos rechazados
- def: Intentos de pago con tarjeta rechazados entre intentos totales, en porcentaje.
- fuente: logs del procesador de pagos (no está en el caso)

### Fraude confirmado · Riesgo
- alias: pérdida por fraude, fraude
- def: Monto de transacciones marcadas como fraude por el equipo de investigación, con IVA.
- fuente: casos de investigación de fraude (no está en el caso)

### Clientes solo efectivo · Riesgo
- alias: clientes no bancarizados, clientes sin tarjeta
- def: Clientes compradores que en el semestre pagaron siempre en EFECTIVO.
- sql: SELECT COUNT(*) FROM (SELECT cliente FROM transacciones GROUP BY 1 HAVING COUNT(*) FILTER (WHERE metodo <> 'EFECTIVO') = 0)

## Operaciones y servicio

### Tickets de soporte · Atención a clientes
- alias: casos de soporte, quejas, solicitudes de ayuda
- def: Número de tickets abiertos por clientes en el periodo, por cualquier canal.
- fuente: sistema de tickets de soporte (no está en el caso)

### Tiempo de primera respuesta · Atención a clientes
- alias: FRT, first response time, tiempo de respuesta
- def: Mediana de minutos entre que se abre un ticket y la primera respuesta de un agente humano.
- fuente: sistema de tickets de soporte (no está en el caso)

### Tasa de resolución al primer contacto · Atención a clientes
- alias: FCR, first contact resolution
- def: Tickets cerrados sin una segunda interacción del cliente, entre tickets cerrados, en porcentaje.
- fuente: sistema de tickets de soporte (no está en el caso)

### Tasa de devolución · Operaciones
- alias: devoluciones, returns, retorno de mercancía
- def: Unidades devueltas entre unidades vendidas, en porcentaje.
- fuente: ERP de posventa, tabla devoluciones (no está en el caso)

### Inventario disponible · Operaciones
- alias: stock, existencias
- def: Unidades en almacén al cierre del día, por comercio.
- fuente: sistema de inventarios (no está en el caso)

### Días de inventario · Finanzas
- alias: DOH, days on hand, cobertura de inventario
- def: Inventario disponible entre unidades vendidas por día promedio del último trimestre.
- fuente: sistema de inventarios (no está en el caso)

### Frescura de datos · Datos
- alias: latencia de datos, data freshness, atraso de la tabla
- def: Horas entre el último evento real y el último registro cargado en el warehouse. En el caso, la fecha de corte es el 30 de junio de 2026.
- sql: SELECT MAX(fecha) FROM transacciones

### Completitud de datos · Datos
- alias: calidad de datos, nulos, campos vacíos
- def: Porcentaje de filas de `transacciones` sin ningún campo nulo.
- sql: SELECT ROUND(COUNT(*) FILTER (WHERE id IS NOT NULL AND fecha IS NOT NULL AND cliente IS NOT NULL AND comercio IS NOT NULL AND metodo IS NOT NULL AND cantidad IS NOT NULL AND precio_unitario IS NOT NULL AND total IS NOT NULL) * 100.0 / COUNT(*), 1) FROM transacciones
