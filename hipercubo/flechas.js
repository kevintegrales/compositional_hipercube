// Los dos visores incorporan este archivo al generar el HTML autónomo.
function contarResultados(filas, primero, segundo, extremos) {
 const total = {primero: 0, segundo: 0, empate: 0, mixto: 0, incierto: 0};
 const localizados = new Set(), favorPrimero = new Set(), favorSegundo = new Set();
 for (const fila of filas) {
  const [a, b, resultado] = extremos(fila);
  if (!((a === primero && b === segundo) || (a === segundo && b === primero))) {
   total.incierto++;
   continue;
  }
  localizados.add(fila.paper_id);
  if (resultado === "mixto") total.mixto++;
  else if (resultado === "a ≈ b") total.empate++;
  else if (resultado === "a mejor que b" || resultado === "b mejor que a") {
   const ganador = resultado === "a mejor que b" ? a : b;
   total[ganador === primero ? "primero" : "segundo"]++;
   (ganador === primero ? favorPrimero : favorSegundo).add(fila.paper_id);
  } else total.incierto++;
 }
 total.articulos = localizados.size;
 total.articulosPrimero = favorPrimero.size;
 total.articulosSegundo = favorSegundo.size;
 total.ambos = [...favorPrimero].filter(id => favorSegundo.has(id)).length;
 return total;
}

function pesoArista(total, filas) {
 return document.getElementById("grosor").value === "articulos" ? total.articulos : filas.length;
}

function resumenArticulos(total, primero, segundo) {
 return `Artículos con el par identificado: ${total.articulos}. Con algún contraste a favor de ${primero}: ${total.articulosPrimero} · de ${segundo}: ${total.articulosSegundo}. En ambos sentidos: ${total.ambos}.`;
}

function resumenResultados(total, primero, segundo) {
 return `Favorecen ${primero}: ${total.primero} · Favorecen ${segundo}: ${total.segundo} · Empate: ${total.empate} · Mixto: ${total.mixto}` +
  (total.incierto ? ` · Sin asignar: ${total.incierto}` : "");
}

function dibujarPuntas(trazo, total, colores) {
 if (!document.getElementById("flechas").checked || !(total.primero || total.segundo)) return;
 const largo = trazo.getTotalLength();
 // Las puntas quedan sobre el trazo, despejadas de los vértices y sus etiquetas.
 for (const [indice, sentido] of ["primero", "segundo"].entries()) {
  if (!total[sentido]) continue;
  const signo = indice === 0 ? -1 : 1;
  const distancia = largo * (indice === 0 ? 0.32 : 0.68);
  const punta = trazo.getPointAtLength(distancia);
  const base = trazo.getPointAtLength(distancia - signo * 2);
  const angulo = Math.atan2(punta.y - base.y, punta.x - base.x) * 180 / Math.PI;
  el("path", {
   d: "M 5 0 L -8 -5 L -6 0 L -8 5 Z",
   transform: `translate(${punta.x} ${punta.y}) rotate(${angulo})`,
   class: "e flecha", fill: colores[indice], stroke: "var(--card)", "stroke-width": 1,
   "pointer-events": "none", "data-u": trazo.dataset.u, "data-v": trazo.dataset.v,
   "data-destino": indice === 0 ? trazo.dataset.u : trazo.dataset.v
  }, trazo.parentNode);
 }
}
