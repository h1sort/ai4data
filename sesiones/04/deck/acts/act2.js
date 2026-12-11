// Act 2 · El diccionario ya no cabe: crece, meter todo, no busques números.
(() => {
  Deck.css(`
    #s-crece .cr { display: grid; grid-template-columns: repeat(3, 1fr); gap: 56px; margin-top: 10px; }
    #s-crece .cr .n { font-size: 132px; font-weight: 500; letter-spacing: -0.04em; line-height: 1; margin: 12px 0 10px; }
    #s-crece .cr p { font-size: 28px; color: var(--dim); margin: 0; line-height: 1.35; }
    #s-crece .fam { margin-top: 54px; display: grid; grid-template-columns: 300px 1fr; gap: 12px 28px; max-width: 1680px; }
    #s-crece .fam .k { font-family: var(--mono); font-size: 21px; letter-spacing: .14em; text-transform: uppercase; color: var(--accent); padding-top: 8px; }
    #s-crece .fam .v { font-size: 29px; line-height: 1.3; border-top: 2px solid var(--hair); padding: 8px 0 10px; }
    #s-crece .fam .v .mono { font-size: 23px; color: var(--dim); }

    #s-meter-todo .mt { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 56px; margin-top: 30px; }
    #s-meter-todo .mt .n { font-size: 104px; font-weight: 500; letter-spacing: -0.04em; line-height: 1; margin: 14px 0 12px; }
    #s-meter-todo .mt p { font-size: 28px; color: var(--dim); margin: 0; line-height: 1.35; }
    #s-meter-todo .predict { font-size: 52px; line-height: 1.2; max-width: 1500px; margin: 10px 0 0; }
    #s-meter-todo .run { margin-top: 56px; font-size: 32px; max-width: 1600px; border-left: 3px solid var(--accent); padding-left: 32px; line-height: 1.35; }

    #s-no-numeros .nn { display: grid; grid-template-columns: 1fr 1fr; gap: 80px; margin-top: 14px; }
    #s-no-numeros .nn h3 { font-size: 46px; font-weight: 500; margin: 12px 0 20px; letter-spacing: -0.01em; }
    #s-no-numeros .nn ul.bullets li { font-size: 31px; margin-bottom: 20px; }
    #s-no-numeros .take { margin-top: 40px; font-size: 54px; font-weight: 500; letter-spacing: -0.02em; }
  `);

  Deck.act(2, 'El diccionario ya no cabe', [
    {
      id: 'crece',
      title: 'El catálogo crece',
      time: 300,
      particles: { shape: 'catalog', opacity: 0.22 },
      html: `
        <div class="t-label">caso/metrics · lo que pasa en cualquier empresa con datos</div>
        <h2 class="t-title">El catálogo crece</h2>
        <div class="cr">
          <div><div class="t-label">Escritas a mano · certificadas</div><div class="n">90</div><p>~14 mil tokens. Cabe en el prompt, como el diccionario de la sesión 03.</p></div>
          <div data-step="1"><div class="t-label">Catálogo 2k</div><div class="n">2,000</div><p>415 mil tokens por pregunta si lo mandas completo.</p></div>
          <div data-step="2"><div class="t-label">Catálogo 10k</div><div class="n">10,000</div><p>~2.2 millones de tokens. Ya no cabe en la ventana del modelo.</p></div>
        </div>
        <div class="fam" data-step="3">
          <div class="k">certificada</div><div class="v">Cliente activo · Marketing <span class="mono">MET-00035</span></div>
          <div class="k">corte</div><div class="v">Ticket mediano · segmento Estándar · Farmacia del Centro · Junio · Planeación</div>
          <div class="k">no certificada</div><div class="v">Cliente activo 30 días en la app · Operaciones</div>
          <div class="k">obsoleta</div><div class="v">Run rate anual (versión 2023) · Finanzas</div>
        </div>`,
      notes: `
        <p>El diccionario de la sesión tres tenía un puñado de métricas. Hoy empezamos con noventa, escritas a mano, cada una con su SQL verificado y su dueño: las certificadas. Catorce mil tokens; todavía caben.</p>
        <p class="dir">[Clic.]</p>
        <p>Pero los catálogos de verdad no se quedan en noventa. Cada equipo registra su corte, cada área su versión. Dos mil métricas: cuatrocientos quince mil tokens.</p>
        <p class="dir">[Clic.]</p>
        <p>Diez mil: unos dos millones doscientos mil tokens. La ventana del modelo es de un millón. Eso ya no es un prompt.</p>
        <p class="dir">[Clic.]</p>
        <p>Y lo que crece no es ruido al azar. Son cortes, la misma medida por región, comercio y mes. Son variantes: "cliente activo" tiene en el catálogo de 2k ciento cuarenta métricas con "activo" en el nombre, y solo dos certificadas. Y son versiones viejas que nadie borró. Así se ve un catálogo real.</p>
        <p class="dir">[¿? al chat: "en su trabajo, ¿cuántas definiciones de cliente activo conocen?"]</p>`,
    },
    {
      id: 'meter-todo',
      title: '¿Y si se lo mando todo?',
      time: 480,
      particles: { shape: 'rain', opacity: 0.14 },
      html: `
        <div class="t-label">Predice antes de medir · al chat</div>
        <h2 class="t-title">¿Y si se lo mando todo?</h2>
        <p class="predict" data-step-hide="1">Las 2,000 métricas completas en el prompt, en cada pregunta. ¿Qué pasa con la exactitud, el costo y la latencia?</p>
        <div class="mt" data-step="1">
          <div><div class="t-label">Tokens de entrada por pregunta</div><div class="n">415k</div><p>Contra ~2 mil buscando antes. 200 veces más.</p></div>
          <div><div class="t-label">Costo por pregunta</div><div class="n">$0.208</div><p>El agente: $0.001. Arriba de 100 mil tokens, Haiku 5.5 cuesta 5 veces más por token.</p></div>
          <div><div class="t-label">Latencia</div><div class="n">7.0 s</div><p>Por pregunta. Buscando antes, con el híbrido: 2 s.</p></div>
        </div>
        <p class="run" data-step="2">Con 2,000: <b>18 de 18</b> correctas, a 21 centavos de dólar cada una.<br>Con 10,000: <span class="mono">error 400</span>. La ventana es de 1 millón de tokens; no cabe.</p>`,
      notes: `
        <p>Primera idea obvia: si no sé cuál definición necesita, le mando todas. Predigan antes de que les enseñe: con las dos mil métricas en el prompt, ¿qué pasa con la exactitud, el costo y la latencia?</p>
        <p class="dir">[Leer predicciones. Clic.]</p>
        <p>Cuatrocientos quince mil tokens por pregunta, doscientas veces lo que mandamos buscando antes. Casi veintiún centavos de dólar por pregunta, porque arriba de cien mil tokens Haiku cobra cinco veces más por token. El agente que vamos a ver al rato cuesta una décima de centavo. Y siete segundos por respuesta; la más lenta, trece.</p>
        <p class="dir">[Clic.]</p>
        <p>¿Y la exactitud? Dieciocho de dieciocho. Seamos honestos: meter todo funciona. Medí dieciocho de las veintiocho porque cada corrida me costaba, y a media medición la llave contestó 402, pago requerido, igual que el sábado en vivo. Pero eso es con dos mil. Con diez mil, la API ni siquiera lo intentó: error 400, el catálogo no cabe en un millón de tokens. O sea: con dos mil funciona si alguien paga la cuenta; con diez mil, ni pagando. Entonces hay que escoger qué mandar.</p>
        <p>Y una cosa práctica: esto no lo corran ustedes. Con la llave que les regalo, una sola pregunta con todo el catálogo se come su saldo completo. Ya está medido; los números son estos.</p>
        <p class="dir">[¿? al chat: "¿cuántas preguntas al día hace tu equipo? multiplícalo por 21 centavos de dólar". Puente: antes de buscar, qué sí y qué no se busca.]</p>`,
    },
    {
      id: 'no-numeros',
      title: 'RAG trae definiciones; SQL trae números',
      time: 420,
      particles: { shape: 'fork', opacity: 0.18 },
      html: `
        <div class="t-label">La regla de hoy</div>
        <h2 class="t-title">No busques los números</h2>
        <div class="nn">
          <div>
            <div class="t-label accent">Lo que no se hace</div>
            <h3>RAG sobre la tabla de transacciones</h3>
            <ul class="bullets">
              <li>Son 500 filas. El buscador trae 5.</li>
              <li>"¿Cuánto vendimos en junio?" necesita las 80 de junio, no las 5 que más se parecen a la pregunta.</li>
              <li>Y sumar es justo lo que el nanoGPT de la sesión 01 no aprendió.</li>
            </ul>
          </div>
          <div data-step="1">
            <div class="t-label accent">Lo que sí</div>
            <h3>RAG sobre el catálogo</h3>
            <ul class="bullets">
              <li>Trae la <em>definición</em>: qué es revenue, qué filtro, con o sin IVA.</li>
              <li>El modelo escribe el SQL con esa definición.</li>
              <li>DuckDB suma las 500 filas. Exacto, siempre.</li>
            </ul>
          </div>
        </div>
        <p class="take" data-step="2">RAG trae definiciones; <span class="accent">SQL trae números.</span></p>`,
      notes: `
        <p>Antes de buscar, qué buscamos. La tentación es hacer RAG sobre los datos: meter las transacciones a un buscador y preguntarle cuánto vendimos. Son quinientas filas; el buscador trae cinco, las cinco que más se parecen a la pregunta. "¿Cuánto vendimos en junio?" necesita todas las de junio, no cinco parecidas. Y aunque las trajera todas, le estaríamos pidiendo al modelo que sume, que es justo lo que el nanoGPT de la sesión uno no aprendió y el modo que perdió en la sesión dos.</p>
        <p class="dir">[Clic.]</p>
        <p>Lo que sí: RAG sobre el catálogo. El buscador trae la definición; el modelo escribe el SQL; la base de datos suma.</p>
        <p class="dir">[Clic.]</p>
        <p>Si se llevan una frase de hoy, que sea esta: RAG trae definiciones; SQL trae números.</p>
        <p class="dir">[¿? al chat: "¿Para qué usarías RAG: para saber qué es el churn o para calcularlo?"]</p>`,
    },
  ]);
})();
