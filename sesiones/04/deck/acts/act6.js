// Act 6 · De punta a punta: −20 días, ¿quién falló?, marcador.
(() => {
  Deck.css(`
    #s-menos-20 .q { font-size: 50px; font-weight: 500; line-height: 1.2; max-width: 1600px; margin: 6px 0 40px; letter-spacing: -0.01em; }
    #s-menos-20 .mz { display: grid; grid-template-columns: 1fr 1fr; gap: 80px; }
    #s-menos-20 .mz .n { font-size: 160px; font-weight: 500; letter-spacing: -0.04em; line-height: 1; margin: 14px 0 14px; }
    #s-menos-20 .mz p { font-size: 29px; color: var(--dim); margin: 0; line-height: 1.35; }
    #s-menos-20 .take { margin-top: 44px; font-size: 38px; border-left: 3px solid var(--accent); padding-left: 32px; max-width: 1600px; line-height: 1.3; }

    #s-quien-fallo .qf { display: grid; grid-template-columns: 1fr 1fr; gap: 72px; margin-top: 6px; }
    #s-quien-fallo .qf h3 { font-size: 44px; font-weight: 500; margin: 12px 0 18px; }
    #s-quien-fallo .qf .n { font-family: var(--mono); font-size: 34px; margin: 0 0 18px; }
    #s-quien-fallo .qf p { font-size: 28px; color: var(--dim); line-height: 1.35; margin: 0 0 14px; }
    #s-quien-fallo .take { margin-top: 34px; font-size: 40px; border-left: 3px solid var(--accent); padding-left: 32px; max-width: 1600px; line-height: 1.3; }

    #s-marcador table.tb { font-size: 31px; }
    #s-marcador .take { margin-top: 36px; font-size: 36px; border-left: 3px solid var(--accent); padding-left: 32px; max-width: 1650px; line-height: 1.3; }
  `);

  Deck.act(6, 'De punta a punta', [
    {
      id: 'menos-20',
      title: '−20 días',
      time: 360,
      particles: { shape: 'fork', opacity: 0.16 },
      html: `
        <div class="t-label">H03 · una de las ocultas · catálogo 10k</div>
        <p class="q">"¿Cuántos días tarda en promedio un cliente que se registró este año en estrenarse comprando?"</p>
        <div class="mz">
          <div><div class="t-label accent">Híbrido · no trajo la definición</div><div class="n bad">−20.14</div><p>días. Dos de dos veces. El SQL obvio: primera compra menos fecha de alta.</p></div>
          <div data-step="1"><div class="t-label accent">Agente · trajo la certificada</div><div class="n">25.3</div><p>días. "Primera compra <em>posterior al alta</em>": en el caso hay clientes con compras antes de registrarse.</p></div>
        </div>
        <p class="take" data-step="2">Un número imposible, entregado con la misma seguridad que uno correcto. La definición sabía algo de los datos que el modelo no.</p>`,
      notes: `
        <p>Ahora sí, de punta a punta: el buscador trae definiciones, el modelo escribe SQL, DuckDB calcula. Una de las preguntas ocultas: ¿cuántos días tarda en promedio un cliente que se registró este año en hacer su primera compra?</p>
        <p>Con el híbrido, en diez mil, el buscador no trajo la definición. El modelo escribió el SQL obvio: primera compra menos fecha de alta. Y contestó menos veinte días. Dos de dos veces.</p>
        <p class="dir">[Dejar que el chat reaccione. Clic.]</p>
        <p>Con el agente, que sí trajo la definición certificada: veinticinco punto tres. La diferencia está en tres palabras de la definición: "posterior al alta". En nuestros datos hay clientes que compraron antes de registrarse; pasa en todas las empresas. Quien escribió esa definición ya se había topado con eso.</p>
        <p class="dir">[Clic.]</p>
        <p>Menos veinte días es imposible, y llegó con la misma seguridad que un número correcto. En un dashboard, nadie lo cuestiona hasta que alguien pregunta en la junta. La definición sabía algo de los datos que el modelo no sabía.</p>`,
    },
    {
      id: 'quien-fallo',
      title: '¿Falló la búsqueda o el modelo?',
      time: 360,
      particles: { shape: 'helix', opacity: 0.14 },
      html: `
        <div class="t-label">Cada falla, con su culpable · score_rag.py lo anota</div>
        <h2 class="t-title">¿Falló la búsqueda o el modelo?</h2>
        <div class="qf">
          <div>
            <div class="t-label accent">BM25 e híbrido · visibles</div>
            <h3>Siempre la búsqueda</h3>
            <p class="n">10 · 7 · 12 · 10 fallas de búsqueda<br>0 del modelo</p>
            <p>Cuando trajo la definición, el modelo acertó. Y R17 acertó por la razón equivocada: preguntó porque no encontró nada.</p>
          </div>
          <div data-step="1">
            <div class="t-label accent">Agente · ocultas</div>
            <h3>Ahora es el modelo</h3>
            <p class="n">0 fallas de búsqueda<br>2 del modelo, en 2k y en 10k</p>
            <p>H07 "¿el mejor mes para Operaciones?": trajo la certificada y también "Mejor mes · Riesgo", no certificada. Una de dos veces contestó <span class="mono">2026-05</span>, el de Riesgo.</p>
          </div>
        </div>
        <p class="take" data-step="2">Arreglar la búsqueda no elimina el error: lo cambia de lugar. Ahora el problema es escoger entre lo que se parece.</p>`,
      notes: `
        <p>El marcador de hoy tiene una columna nueva: cuando una respuesta falla, ¿quién falló? Si el buscador no trajo la definición esperada, es de búsqueda. Si la trajo y aun así salió mal, es del modelo.</p>
        <p>Con BM25 y con híbrido, en las visibles, todas las fallas son de búsqueda. Cero del modelo. Cuando trajo la definición, el modelo acertó. Ojo con R17: el marcador la cuenta bien porque el modelo preguntó, pero preguntó porque no encontró ninguna de las dos definiciones, no porque viera dos. Acierto por la razón equivocada.</p>
        <p class="dir">[Clic.]</p>
        <p>Con el agente, al revés: cero de búsqueda, y las fallas son del modelo. En H07 el agente trajo la certificada de Operaciones y también una no certificada de Riesgo que se llama igual. Una de dos veces el modelo usó la de Riesgo: mayo, que es el mejor mes pagando con crédito.</p>
        <p class="dir">[Clic.]</p>
        <p>Arreglar la búsqueda no eliminó el error: lo movió de lugar. Mientras más contexto traes, más vecinos parecidos traes. Por eso en la sesión ocho y en la once hablamos de una sola definición certificada, y no de ciento cuarenta que dicen "activo".</p>`,
    },
    {
      id: 'marcador',
      title: 'El marcador',
      time: 300,
      particles: { shape: 'bars', opacity: 0.1 },
      html: `
        <div class="t-label">De punta a punta · Haiku 5.5 · 2 corridas por pregunta · catálogo 10k</div>
        <h2 class="t-title">El marcador</h2>
        ${window.tableHTML([
          ['BM25', '79%', '—', '95%', '$0.00030', '1.8 s'],
          ['Híbrido', '82%', '62%', '100%', '$0.00033', '2.1 s'],
          ['<span class="hi">Agente con grep</span>', '<span class="hi">100%</span>', '<span class="hi">88%</span>', '100%', '$0.00097', '5.3 s'],
        ], ['Buscador', 'Exactitud visibles', 'Exactitud ocultas', 'Consenso', 'Costo por respuesta', 'Latencia'])}
        <p class="take" data-step="1">El agente cuesta 3 veces más y tarda 2.5 veces más. En dinero: una décima de centavo de dólar por respuesta. ¿Lo pagarías por pasar de 82% a 100%?</p>`,
      notes: `
        <p>Las mismas cuatro columnas de siempre: exactitud, consenso, costo y latencia. Diez mil métricas. BM25: setenta y nueve. Híbrido: ochenta y dos, y sesenta y dos en las ocultas. El agente: cien en las visibles y ochenta y ocho en las ocultas, por las dos que vimos.</p>
        <p class="dir">[Clic.]</p>
        <p>El agente cuesta tres veces más y tarda dos veces y media más. En dinero es una décima de centavo de dólar por respuesta. La pregunta no es técnica, es de negocio: ¿lo pagarías por pasar de ochenta y dos a cien? Para un dashboard que ve un director, yo sí. Para un autocompletado que tiene que contestar en doscientos milisegundos, no.</p>
        <p class="dir">[¿? al chat: "¿en qué caso de su trabajo NO pagarían los 5 segundos?"]</p>`,
    },
  ]);
})();
