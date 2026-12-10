// Act 7 · Cierre: bucle abierto y cerrado, entregable, siguiente, fuentes.
(() => {
  Deck.css(`
    #s-bucle .bc { display: grid; grid-template-columns: 1fr 1fr; gap: 72px; margin-top: 4px; }
    #s-bucle .bc > div { border-top: 3px solid var(--fg); padding-top: 22px; }
    #s-bucle .bc h3 { font-size: 44px; font-weight: 500; margin: 12px 0 14px; }
    #s-bucle .bc p { font-size: 29px; color: var(--dim); line-height: 1.35; margin: 0 0 12px; }
    #s-bucle .art { margin-top: 40px; font-size: 28px; line-height: 1.4; max-width: 1640px; border-left: 3px solid var(--accent); padding-left: 32px; }
    #s-bucle .art .cite { display: block; margin-top: 10px; }

    #s-entregable .en { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 72px; }
    #s-entregable ol { margin: 0; padding-left: 40px; }
    #s-entregable li { font-size: 32px; line-height: 1.35; padding: 10px 0; }
    #s-entregable li small { display: block; font-size: 26px; color: var(--dim); margin-top: 4px; }
    #s-entregable pre.code { font-size: 21px; white-space: pre-wrap; word-break: break-all; }
    #s-entregable .take { font-size: 46px; font-weight: 500; letter-spacing: -0.02em; margin-top: 40px; }

    #s-siguiente .sg { display: grid; grid-template-columns: repeat(3, 1fr); gap: 44px; margin-top: 20px; }
    #s-siguiente .sg > div { border-top: 3px solid var(--fg); padding-top: 22px; }
    #s-siguiente .sg h3 { font-size: 44px; font-weight: 500; margin: 14px 0 14px; letter-spacing: -0.01em; }
    #s-siguiente .sg p { font-size: 29px; color: var(--dim); line-height: 1.35; margin: 0; }

    #s-fuentes ol { font-size: 25px; line-height: 1.4; max-width: 1680px; padding-left: 36px; }
    #s-fuentes li { margin-bottom: 14px; }
  `);

  Deck.act(7, 'Cierre', [
    {
      id: 'bucle',
      title: 'Bucle abierto, bucle cerrado',
      time: 180,
      particles: { shape: 'orbit', opacity: 0.14 },
      html: `
        <div class="t-label">Lo que cambió hoy</div>
        <h2 class="t-title">Bucle abierto, bucle cerrado</h2>
        <div class="bc">
          <div><div class="t-label">BM25 · embeddings · híbrido</div><h3>Buscar una vez</h3><p>Una búsqueda, cinco resultados, y lo que no trajo, no existe. Rápido y barato.</p></div>
          <div data-step="1"><div class="t-label accent">Agente</div><h3>Buscar, leer, volver a buscar</h3><p>Lo que encuentra cambia la siguiente búsqueda. Más lento y más caro, y no se perdió con 10,000.</p></div>
        </div>
        <p class="art" data-step="2">La provocación: guarda todo sin resumir y deja que un modelo cada vez mejor busque. Lo dice un proveedor, con benchmarks de memoria de conversación, no de datos. Hoy, con 36 preguntas, lo vimos aguantar. No lo vimos probado.<span class="cite">Hatchery, "The bitter lesson for agent memory" · hatchery.build/blog</span></p>`,
      notes: `
        <p>Lo que cambió hoy cabe en dos palabras: bucle abierto y bucle cerrado. Los tres primeros buscadores buscan una vez: lo que no trajeron, para el modelo no existe.</p>
        <p class="dir">[Clic.]</p>
        <p>El agente cierra el bucle: lo que encuentra cambia lo que busca después.</p>
        <p class="dir">[Clic.]</p>
        <p>Hay un artículo que lo lleva al extremo: no resumas, no organices de antemano; guarda todo y deja que un modelo cada vez mejor busque. Es la lección amarga de Sutton, aplicada a la memoria. Léanlo con cuidado: lo escribe un proveedor, y sus pruebas son de memoria de conversación, no de catálogos de datos. Hoy vimos que, con nuestras treinta y seis preguntas, la idea aguanta. No la vimos probada. Y algo que el artículo no dice: una definición no se encuentra, se decide. Eso lo discutimos en la sesión once.</p>`,
    },
    {
      id: 'entregable',
      title: 'Entregable · tu buscador',
      time: 240,
      particles: { shape: 'beam', opacity: 0.12 },
      html: `
        <div class="t-label">Entregable · sesiones/04/lab-rag/mine.py</div>
        <h2 class="t-title" style="margin-bottom:30px">Tu buscador, con su acierto</h2>
        <div class="en">
          <ol>
            <li>Tu mejor versión de <span class="mono">mine.py</span><small>Lo que probaste en el lab, o algo nuevo.</small></li>
            <li>Su acierto en 2k y en 10k, visibles y ocultas<small>Pégalo como comentario al inicio del archivo.</small></li>
            <li>Una pregunta que le gane a tu buscador<small>En un <span class="mono">.jsonl</span> propio, con su métrica esperada.</small></li>
            <li>Tres líneas: qué cambiaste y qué se movió<small>Commit en tu fork.</small></li>
          </ol>
          <div>
            <div class="t-label accent" style="margin-bottom:16px">Empieza aquí</div>
<pre class="code">uv run sesiones/04/lab-rag/score_retrieval.py --retriever mine --size 10k --golden caso/metrics/hidden_04.jsonl
uv run sesiones/04/lab-rag/compare.py</pre>
          </div>
        </div>
        <p class="take" data-step="1">RAG trae definiciones; SQL trae números. <span class="accent">Si no trajo la definición, el modelo no tuvo oportunidad.</span></p>`,
      notes: `
        <p>El entregable es su buscador. Su mejor versión de mine.py, con su acierto en dos mil y diez mil, visibles y ocultas, como comentario al inicio del archivo. Una pregunta que le gane a su propio buscador, en un jsonl suyo con la métrica que debería traer. Y tres líneas: qué cambiaron y qué se movió. Commit a su fork.</p>
        <p class="dir">[Clic.]</p>
        <p>Y las dos frases de hoy. RAG trae definiciones; SQL trae números. Y si no trajo la definición, el modelo no tuvo oportunidad: menos veinte días.</p>`,
    },
    {
      id: 'siguiente',
      title: 'Siguiente sesión',
      time: 120,
      particles: { shape: 'cache', opacity: 0.14 },
      html: `
        ${window.agentBadge('herramientas', '→ Sesión 05 · copilotos')}
        <div class="t-label">Sesión 05 · LLMs vía copilotos en entornos de datos</div>
        <h2 class="t-title">Lo que sigue</h2>
        <div class="sg">
          <div><div class="t-label accent">El cambio</div><h3>La IA escribe el modelo de datos</h3><p>Un copiloto en el editor, en notebooks y en proyectos de transformación.</p></div>
          <div><div class="t-label accent">La pregunta</div><h3>¿Qué revisas en su diff?</h3><p>Y qué tests automáticos lo atrapan cuando se equivoca.</p></div>
          <div><div class="t-label accent">La medida</div><h3>Tests en verde</h3><p>La capa de modelos del caso, construida con un copiloto, con tests que deben pasar.</p></div>
        </div>`,
      notes: `
        <p>Hoy el modelo buscó definiciones. La próxima sesión escribe código: los modelos analíticos del caso, con un copiloto. Y la pregunta va a ser la de siempre con otra cara: ¿cómo sabes que lo que escribió está bien? Con tests que tienen que pasar. Gracias, nos vemos el próximo sábado.</p>`,
    },
    {
      id: 'fuentes',
      title: 'Fuentes',
      time: 30,
      particles: { shape: 'grid', opacity: 0.1 },
      html: `
        <div class="t-label">Fuentes</div>
        <h2 class="t-title" style="margin-bottom:30px">Fuentes</h2>
        <ol>
          <li><b>Números de la sesión</b>: corridas de <span class="mono">sesiones/04/lab-rag/</span> del 9 y 10 dic 2026: BM25, embeddings e híbrido en la laptop de Carlos; agente y punta a punta con Claude Haiku 5.5 por OpenRouter. Tabla completa en <span class="mono">sesiones/04/PLAN.md</span>.</li>
          <li><b>Precios</b>: platform.claude.com/docs/en/about-claude/pricing (5 dic 2026): Haiku 5.5, $0.10 por millón de tokens de entrada y $0.50 de salida, para prompts de hasta 100 mil tokens.</li>
          <li><b>Catálogo y preguntas</b>: caso/metrics/core.md, generate_metrics.py y build_questions.py. Predicciones escritas antes de correr: sesiones/04/PREDICCIONES.md.</li>
          <li><b>BM25</b>: Robertson y Zaragoza, "The Probabilistic Relevance Framework: BM25 and Beyond", Foundations and Trends in Information Retrieval, 2009.</li>
          <li><b>Embeddings</b>: intfloat/multilingual-e5-small; Wang et al., "Multilingual E5 Text Embeddings: A Technical Report", 2024.</li>
          <li><b>Híbrido</b>: Cormack, Clarke y Büttcher, "Reciprocal Rank Fusion outperforms Condorcet and individual rank learning methods", SIGIR 2009.</li>
          <li><b>Provocación</b>: Hatchery, "The bitter lesson for agent memory", hatchery.build/blog/the-bitter-lesson-for-agent-memory.</li>
        </ol>`,
      notes: `<p>Fuentes de la sesión.</p>`,
    },
  ]);
})();
