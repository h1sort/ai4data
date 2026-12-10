// Act 5 · Las ambiguas y el agente con grep: ninguna búsqueda trae las dos, el agente, demo, resultado.
(() => {
  Deck.css(`
    #s-ambiguas .am { display: grid; grid-template-columns: 1fr 1fr; gap: 72px; margin-top: 10px; }
    #s-ambiguas .am .n { font-size: 150px; font-weight: 500; letter-spacing: -0.04em; line-height: 1; margin: 14px 0 14px; }
    #s-ambiguas .am p { font-size: 30px; color: var(--dim); margin: 0 0 12px; line-height: 1.35; }
    #s-ambiguas .q { font-size: 46px; font-weight: 500; margin: 12px 0 18px; }
    #s-ambiguas .take { margin-top: 40px; font-size: 40px; border-left: 3px solid var(--accent); padding-left: 32px; max-width: 1600px; line-height: 1.3; }

    #s-agente .ag { display: grid; grid-template-columns: 1fr 1fr; gap: 72px; align-items: start; }
    #s-agente .tool { display: grid; grid-template-columns: 170px 1fr; padding: 18px 0; border-top: 2px solid var(--hair); font-size: 29px; line-height: 1.3; }
    #s-agente .tool .k { font-family: var(--mono); color: var(--accent); }
    #s-agente .tool .d { color: var(--dim); }
    #s-agente ul.bullets li { font-size: 29px; margin-bottom: 18px; }

    #s-agente-demo pre.code { font-size: 21px; white-space: pre-wrap; word-break: break-all; margin: 6px 0 26px; }
    #s-agente-demo .predict { font-size: 44px; line-height: 1.2; margin: 6px 0 26px; max-width: 1500px; }
    #s-agente-demo .ex { font-family: var(--mono); font-size: 23px; line-height: 1.6; color: var(--dim); border: 2px solid var(--hair); border-radius: 14px; padding: 20px 26px; max-width: 1500px; }
    #s-agente-demo .ex b { color: var(--accent); font-weight: 400; }

    #s-agente-resultado .take { margin-top: 40px; font-size: 40px; border-left: 3px solid var(--accent); padding-left: 32px; max-width: 1600px; line-height: 1.3; }
  `);

  Deck.act(5, 'Las ambiguas y el agente', [
    {
      id: 'ambiguas',
      title: 'Ninguna búsqueda trae las dos',
      time: 300,
      particles: { shape: 'helix', opacity: 0.18 },
      html: `
        <div class="t-label">5 preguntas ambiguas · dos definiciones certificadas cada una</div>
        <h2 class="t-title">Ninguna búsqueda trae las dos</h2>
        <div class="am">
          <div><div class="t-label accent">BM25 · embeddings · híbrido</div><div class="n">20%</div><p>de las ambiguas con las dos definiciones entre las 5. Los tres, en 2k y en 10k.</p></div>
          <div data-step="1"><div class="t-label accent">R05 · con BM25 y con híbrido</div><div class="q">"¿Cuál fue el mejor mes?"</div><p>Contestó <span class="mono">2026-06</span>, las dos veces, sin preguntar. Por monto es junio; por transacciones, febrero.</p></div>
        </div>
        <p class="take" data-step="2">La regla de v3 dice "si hay dos definiciones, pregunta". Para preguntar, el modelo tiene que ver las dos.</p>`,
      notes: `
        <p>Regresemos a la pregunta tres del inicio: ¿qué hace v3 cuando hay dos definiciones? Pregunta. Pero hoy hay un paso antes. De las cinco preguntas ambiguas, los tres buscadores trajeron las dos definiciones en una sola: veinte por ciento. Los tres. En dos mil y en diez mil.</p>
        <p class="dir">[Clic.]</p>
        <p>Y eso tiene consecuencia. "¿Cuál fue el mejor mes?" Por monto es junio; por número de transacciones es febrero. El buscador trajo solo la de Comercial, el modelo vio una definición y contestó junio. Dos veces. Sin preguntar.</p>
        <p class="dir">[Clic.]</p>
        <p>La regla de v3 sigue ahí, en el prompt. No sirvió, porque para preguntar el modelo tiene que ver las dos. Un buscador de una sola pasada trae lo que más se parece; aquí necesitábamos las dos que se parecen igual.</p>`,
    },
    {
      id: 'agente',
      title: 'Buscador 4: un agente con grep',
      time: 420,
      particles: { shape: 'orbit', opacity: 0.2 },
      html: `
        <div class="t-label">"Grep is all you need" · la hipótesis</div>
        <h2 class="t-title">Buscador 4: un agente con grep</h2>
        <div class="ag">
          <div>
            <div class="tool"><span class="k">grep</span><span class="d">Expresión regular sobre el catálogo. Devuelve cuántas coinciden y las primeras 25.</span></div>
            <div class="tool"><span class="k">read</span><span class="d">Lee la definición completa de hasta 10 métricas.</span></div>
            <div class="tool"><span class="k">answer</span><span class="d">Entrega hasta 5 ids. Termina.</span></div>
          </div>
          <ul class="bullets" data-step="1">
            <li>Sin índice, sin vectores. grep es más tonto que BM25: no ordena nada.</li>
            <li>Pero el modelo busca, lee lo que encontró y <em>vuelve a buscar</em>. Hasta 8 turnos.</li>
            <li>Instrucciones: prefiere certificadas, ignora obsoletas, y si hay dos certificadas, entrega las dos.</li>
          </ul>
        </div>
        ${window.agentBadge('herramientas', '→ sesión 06')}`,
      notes: `
        <p>El cuarto buscador es el más tonto y el más listo a la vez. Le damos al modelo tres herramientas: grep, que es una expresión regular sobre el catálogo; read, para leer definiciones completas; y answer, para entregar.</p>
        <p class="dir">[Clic.]</p>
        <p>grep es más tonto que BM25: no ordena, no sabe qué palabra es rara. Pero hay una diferencia de fondo: el modelo busca, lee lo que encontró y vuelve a buscar. Si "clientes reactivados" no encuentra nada, prueba "reactivad". Si encuentra mil, afina.</p>
        <p>Es el agente del diagrama: un modelo, en un loop, con herramientas. Lo vemos a fondo en la sesión seis. Y hay una hipótesis que circula: grep is all you need. Vamos a ver si los datos la sostienen.</p>
        <p class="dir">[¿? al chat: "¿qué hace el agente que BM25 no puede hacer?" (volver a buscar con lo que aprendió).]</p>`,
    },
    {
      id: 'agente-demo',
      title: 'Míralo buscar',
      time: 480,
      particles: { shape: 'orbit', opacity: 0.14 },
      html: `
        <div class="t-label">Demo · con llave · catálogo 10k</div>
        <h2 class="t-title">Míralo buscar</h2>
<pre class="code">uv run sesiones/04/lab-rag/score_retrieval.py --retriever agent --size 10k --questions R05,R21 --trace</pre>
        <p class="predict" data-step-hide="1">¿Cuántas búsquedas necesita para "billetes y monedas", que ningún otro buscador encontró en 10k?</p>
        <div class="ex" data-step="1">
          10,000 métricas · 28 preguntas visibles · <b>4.3</b> llamadas a herramientas por pregunta en promedio<br>
          <b>3.6 s</b> por pregunta · <b>$0.00074</b> por pregunta (Haiku 5.5)
        </div>`,
      notes: `
        <p>Lo corro yo, en vivo, con diez mil métricas. Dos preguntas: R05, el mejor mes, la ambigua; y R21, billetes y monedas, que ningún buscador de una pasada encontró con diez mil.</p>
        <p>Antes de darle enter: ¿cuántas búsquedas va a necesitar?</p>
        <p class="dir">[Leer predicciones. Correr. Leer en voz alta cada línea de "agente →": qué patrón probó, cuántas coincidencias, qué leyó. Si R21 falla en vivo: decirlo; en la corrida del 10 dic falló en 2k y acertó en 10k. Una corrida no prueba nada. Clic.]</p>
        <p>En las veintiocho visibles, en promedio, cuatro llamadas por pregunta, tres segundos y medio, y siete centésimas de centavo de dólar.</p>`,
    },
    {
      id: 'agente-resultado',
      title: 'Grep les ganó a todos',
      time: 480,
      particles: { shape: 'bars', opacity: 0.1 },
      html: `
        <div class="t-label">Catálogo 10k · acierto @5 · 10 de diciembre</div>
        <h2 class="t-title">Grep les ganó a todos</h2>
        ${window.tableHTML([
          ['BM25', '71%', '25%', '20%', '$0', '< 0.01 s'],
          ['Embeddings', '57%', '62%', '20%', '$0', '0.03 s'],
          ['Híbrido', '71%', '62%', '20%', '$0', '0.02 s'],
          ['<span class="hi">Agente con grep</span>', '<span class="hi">100%</span>', '<span class="hi">100%</span>', '<span class="hi">100%</span>', '$0.00074', '3.6 s'],
        ], ['Buscador', 'Visibles', 'Ocultas', 'Ambiguas', 'Costo (visibles)', 'Latencia'])}
        <p class="take" data-step="1">36 de 36 con 10,000 métricas. No buscó mejor la primera vez: buscó otra vez. Yo había apostado 80%.</p>`,
      notes: `
        <p>Diez mil métricas. BM25: setenta y uno, y veinticinco en las ocultas. Embeddings: cincuenta y siete y sesenta y dos. Híbrido: setenta y uno y sesenta y dos. Los tres, veinte por ciento en ambiguas. El agente con grep: cien, cien, cien.</p>
        <p class="dir">[Clic.]</p>
        <p>Treinta y seis de treinta y seis. Yo había apostado ochenta. Y no es que su primera búsqueda sea mejor; grep es peor que BM25. Es que busca otra vez.</p>
        <p>Lo que no les voy a decir es que siempre es así. Son treinta y seis preguntas, un catálogo que generamos nosotros y un modelo. Lo que sí: con estos datos, la hipótesis aguanta.</p>
        <p class="dir">[¿Y el costo? Siguiente acto: de punta a punta.]</p>`,
    },
  ]);
})();
