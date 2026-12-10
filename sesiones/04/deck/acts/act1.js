// El agente como hilo del curso: un modelo de lenguaje, en un ciclo, con herramientas, para cumplir un objetivo.
// window.agentSVG(on) dibuja el diagrama; on = 'contexto' | 'herramientas' | 'evaluaciones' | null.
// window.agentBadge(on, fwd) es la versión chica de la esquina, con la sesión que profundiza.
window.agentSVG = (on) => {
  const nodes = [['contexto', 300, 110, 300, 62, 'middle'], ['herramientas', 464.5, 395, 470, 462, 'middle'], ['evaluaciones', 135.5, 395, 130, 462, 'middle']];
  return `<svg class="agent" viewBox="0 0 600 500" aria-hidden="true">
    <circle class="ring" cx="300" cy="300" r="190"/>
    <path class="loop" d="M 455 190 A 190 190 0 0 1 488 270"/><path class="loop-head" d="M 478 262 L 489 276 L 497 259"/>
    <circle class="core" cx="300" cy="300" r="100"/>
    <text class="core-t" x="300" y="296">modelo</text><text class="core-s" x="300" y="326">de lenguaje</text>
    ${nodes.map(([n, x, y, tx, ty, a]) => `<g class="${n === on ? 'on' : ''}"><circle class="node" cx="${x}" cy="${y}" r="15"/><text x="${tx}" y="${ty}" text-anchor="${a}">${n}</text></g>`).join('')}
  </svg>`;
};
window.agentBadge = (on, fwd) => `<div class="agent-mini">${window.agentSVG(on)}<div><div class="part">${on}</div><div class="fwd">${fwd}</div></div></div>`;

// Act 1 · Apertura: portada, recuerda, erratas de la sesión 03, hoy.
(() => {
  Deck.css(`
    .agent { display: block; width: 100%; height: auto; overflow: visible; }
    .agent .ring { fill: none; stroke: var(--faint); stroke-width: 2.5; stroke-dasharray: 6 9; }
    .agent .loop, .agent .loop-head { fill: none; stroke: var(--dim); stroke-width: 3; }
    .agent .core { fill: none; stroke: var(--fg); stroke-width: 3; }
    .agent text { fill: var(--dim); font-family: var(--sans); font-size: 30px; }
    .agent .core-t { fill: var(--fg); font-size: 40px; font-weight: 500; text-anchor: middle; }
    .agent .core-s { fill: var(--dim); font-size: 24px; text-anchor: middle; }
    .agent .node { fill: var(--bg); stroke: var(--faint); stroke-width: 3; }
    .agent .on .node { fill: var(--accent); stroke: var(--accent); }
    .agent .on text { fill: var(--accent); font-weight: 500; }
    .agent-mini { position: absolute; right: var(--pad-x); bottom: 34px; display: flex; align-items: center; gap: 18px; z-index: 2; }
    .agent-mini .agent { width: 108px; }
    .agent-mini .agent .ring, .agent-mini .agent .node { stroke: var(--dim); }
    .agent-mini .agent text { display: none; }
    .agent-mini .agent .ring { stroke-width: 6; stroke-dasharray: 10 14; }
    .agent-mini .agent .core, .agent-mini .agent .loop, .agent-mini .agent .loop-head { stroke-width: 7; }
    .agent-mini .agent .node { stroke-width: 6; }
    .agent-mini .part { font-size: 26px; color: var(--accent); font-weight: 500; line-height: 1.1; }
    .agent-mini .fwd { font-family: var(--mono); font-size: 19px; color: var(--dim); margin-top: 4px; white-space: nowrap; }
    #s-portada .pt-l { position: absolute; left: var(--pad-x); top: 250px; width: 1060px; }
    #s-portada .pt-title { font-size: 112px; font-weight: 500; letter-spacing: -0.035em; line-height: 1.0; margin: 26px 0 28px; }
    #s-portada .pt-sub { font-size: 42px; color: var(--dim); margin: 0; line-height: 1.25; }
    #s-portada .pt-qrs { position: absolute; right: var(--pad-x); top: 250px; display: grid; grid-template-columns: repeat(2, 250px); gap: 72px; }
    #s-portada .pt-qr { text-align: center; }
    #s-portada .pt-qr .tile { width: 250px; height: 250px; padding: 16px; border-radius: 20px; background: #fff; }
    #s-portada .pt-qr img { width: 100%; height: 100%; display: block; image-rendering: pixelated; }
    #s-portada .pt-qr .url { margin-top: 14px; font-family: var(--mono); font-size: 20px; white-space: nowrap; }

    #s-recuerda .rc { list-style: none; padding: 0; margin: 10px 0 0; max-width: 1620px; counter-reset: q; }
    #s-recuerda .rc li { counter-increment: q; display: grid; grid-template-columns: 90px 1fr; padding: 28px 0; border-top: 2px solid var(--hair); font-size: 46px; line-height: 1.2; letter-spacing: -0.01em; }
    #s-recuerda .rc li:last-child { border-bottom: 2px solid var(--hair); }
    #s-recuerda .rc li::before { content: counter(q); font-family: var(--mono); font-size: 30px; color: var(--accent); padding-top: 12px; }

    #s-erratas table { border-collapse: collapse; width: 100%; max-width: 1600px; font-size: 34px; }
    #s-erratas th { font-family: var(--mono); font-size: 20px; letter-spacing: .2em; text-transform: uppercase; color: var(--dim); font-weight: 400; text-align: left; padding: 0 24px 14px 0; }
    #s-erratas td { border-top: 2px solid var(--hair); padding: 22px 24px 22px 0; vertical-align: top; }
    #s-erratas td.said { color: var(--faint); text-decoration: line-through; text-decoration-thickness: 2px; }
    #s-erratas td.ok { color: var(--fg); font-weight: 500; }
    #s-erratas .rule { margin-top: 48px; font-size: 40px; border-left: 3px solid var(--accent); padding-left: 32px; max-width: 1500px; }

    #s-hoy .hy { list-style: none; padding: 0; margin: 0; max-width: 1600px; }
    #s-hoy .hy li { display: grid; grid-template-columns: 90px 1fr 200px; padding: 15px 0; border-top: 2px solid var(--hair); font-size: 38px; align-items: baseline; }
    #s-hoy .hy li:last-child { border-bottom: 2px solid var(--hair); }
    #s-hoy .hy .n { font-family: var(--mono); font-size: 26px; color: var(--accent); }
    #s-hoy .hy .m { font-family: var(--mono); font-size: 24px; color: var(--dim); text-align: right; }
    #s-hoy .hy li.lab { color: var(--accent); }
  `);

  Deck.act(1, 'Apertura', [
    {
      id: 'portada',
      title: 'Trae la definición correcta',
      time: 60,
      particles: { shape: 'catalog', opacity: 0.3 },
      html: `
        <div class="pt-l">
          <div class="t-label">Experto en IA Agéntica para Datos · Sesión 04</div>
          <h1 class="pt-title">Trae la definición correcta</h1>
          <p class="pt-sub">RAG para datos: 10,000 métricas, cuatro buscadores y un agente con grep, cada uno con su número.</p>
        </div>
        <div class="pt-qrs">
          <div class="pt-qr"><div class="tile"><img src="../assets/qr-repo.svg" alt="QR del repositorio"></div><div class="url">github.com/h1sort/ai4data</div></div>
          <div class="pt-qr"><div class="tile"><img src="../assets/qr-slides.svg" alt="QR de las diapositivas"></div><div class="url">h1sort.com/ai4data/04</div></div>
        </div>`,
      notes: `
        <p>Bienvenidos a la sesión cuatro. La semana pasada el diccionario cabía en el prompt: noventa líneas, cuatro mil tokens. Hoy no cabe. Hoy el modelo tiene que buscar antes de contestar, y vamos a medir quién busca mejor.</p>
        <p class="dir">[git pull dentro de AI4DATA/ai4data. ¿Quién no corrió build_index.py en casa? Que lo arranque ahora: tarda un par de minutos y no lo necesitamos hasta el lab de las 11:45.]</p>`,
    },
    {
      id: 'recuerda',
      title: 'Sin ver las láminas',
      time: 240,
      particles: { shape: 'cache', opacity: 0.12 },
      html: `
        <div class="t-label">Al chat · sin abrir las láminas</div>
        <h2 class="t-title">Tres preguntas antes de empezar</h2>
        <ol class="rc">
          <li>v3 sacó 100% en el set dorado. ¿Por qué bajó a 83% con las preguntas que no vio?</li>
          <li data-step="1">"Revenue del Norte, Premium" dio 7,324 o 6,313.79. ¿De dónde vino esa varianza?</li>
          <li data-step="2">¿Qué hace v3 cuando una métrica tiene dos definiciones y la pregunta no dice cuál?</li>
        </ol>`,
      notes: `
        <p>Antes de repasar, ustedes. Sin abrir las láminas del sábado, al chat: v3 sacó cien por ciento en el set dorado. ¿Por qué bajó a ochenta y tres con las preguntas que no vio?</p>
        <p class="dir">[Esperar respuestas. No corregir todavía. Clic.]</p>
        <p>El revenue del Norte dio dos números. ¿De dónde vino esa varianza: del modelo o de dónde?</p>
        <p class="dir">[Esperar. Clic.]</p>
        <p>Y cuando hay dos definiciones y la pregunta no dice cuál, ¿qué hace v3?</p>
        <p class="dir">[Leer tres o cuatro. Las respuestas: 1) las preguntas las escribió quien escribió el prompt; 2) de la pregunta, no del modelo; 3) pregunta en lugar de escoger. Las tres regresan hoy: la 1 en "ocultas", la 2 y la 3 en "ambiguas".]</p>`,
    },
    {
      id: 'erratas',
      title: 'Lo que dije mal el sábado',
      time: 120,
      particles: { shape: 'pages', opacity: 0.12 },
      html: `
        <div class="t-label">Sesión 03 · fe de erratas</div>
        <h2 class="t-title">Lo que dije mal el sábado</h2>
        <table>
          <tr><th></th><th>Dije</th><th>Es</th></tr>
          <tr><td>Exactitud de v0</td><td class="said">50%</td><td class="ok">56%</td></tr>
          <tr><td>Tokens de entrada de v1</td><td class="said">1,968</td><td class="ok">1,688</td></tr>
          <tr><td>Few-shot (v2)</td><td class="said">no ayudó en nada</td><td class="ok">misma exactitud, consenso de 94% a 97%</td></tr>
        </table>
        <p class="rule" data-step="1">En un curso sobre medir, los números se leen de una tabla, no de memoria. Desde hoy, todos salen de <span class="mono">sesiones/04/PLAN.md</span>.</p>`,
      notes: `
        <p>Tres números que dije mal el sábado. La exactitud de v0 fue cincuenta y seis, no cincuenta. v1 usa 1,688 tokens de entrada. Y dije que few-shot no ayudó en nada: no movió la exactitud, pero sí subió el consenso, de noventa y cuatro a noventa y siete.</p>
        <p class="dir">[Clic.]</p>
        <p>Es justo lo que les pido a ustedes: en un curso sobre medir, el número sale de una tabla. Hoy todos los números de las láminas salen del PLAN de la sesión, y si alguno no cuadra, me lo dicen.</p>`,
    },
    {
      id: 'hoy',
      title: 'Hoy',
      time: 300,
      particles: { shape: 'catalog', opacity: 0.12 },
      html: `
        <div class="t-label">Sesión 04 · 2 h 40 con pausa</div>
        <h2 class="t-title">Hoy</h2>
        <ul class="hy">
          <li><span class="n">01</span><span>El diccionario ya no cabe: 90, 2,000, 10,000 métricas</span><span class="m">20 min</span></li>
          <li class="lab"><span class="n">02</span><span>Palabras contra significado: BM25 y embeddings · lab</span><span class="m">38 min</span></li>
          <li class="lab"><span class="n">03</span><span>Gánale al buscador · lab</span><span class="m">25 min</span></li>
          <li><span class="n">04</span><span>Las ambiguas y el agente con grep</span><span class="m">28 min</span></li>
          <li><span class="n">05</span><span>De punta a punta: ¿falló la búsqueda o el modelo?</span><span class="m">17 min</span></li>
          <li><span class="n">06</span><span>Bucle abierto, bucle cerrado · entregable</span><span class="m">10 min</span></li>
        </ul>
        ${window.agentBadge('contexto', '→ hoy, sesión 04')}`,
      notes: `
        <p>El mapa de hoy. Primero el problema: el diccionario creció a dos mil y a diez mil métricas, como crecen los catálogos de verdad. Luego dos labs: medir dos buscadores y tratar de ganarle a uno. Después la pregunta difícil, las ambiguas, y un agente que busca solo. Y al final, de punta a punta: cuando el número sale mal, ¿falló la búsqueda o falló el modelo?</p>
        <p>En el diagrama del agente, hoy es la palabra contexto: qué entra a la ventana del modelo.</p>
        <p class="dir">[Los números de cada lámina están en sesiones/04/PLAN.md. Pausa a las 12:10 aprox.]</p>`,
    },
  ]);
})();
