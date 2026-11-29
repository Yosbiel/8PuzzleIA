#!/data/data/com.termux/files/usr/bin/bash
set -e

# Actualiza solo la interfaz visual del proyecto 8-Puzzle IA.
# No modifica los algoritmos Python ni los archivos experimentales.

BASE="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$BASE/templates" "$BASE/static"

cat > "$BASE/templates/index.html" <<'HTML'
<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#101827">
  <title>8-Puzzle IA</title>
  <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>
  <main class="app">
    <header class="encabezado">
      <div class="marca">IA <span>LAB</span></div>
      <h1>8-Puzzle <span>IA</span></h1>
      <p>Explora y compara algoritmos de búsqueda</p>
    </header>

    <section class="panel configuracion">
      <div class="titulo-seccion">
        <span class="numero-seccion">01</span>
        <div>
          <h2>Configuración</h2>
          <p>Selecciona cómo quieres resolver el tablero</p>
        </div>
      </div>

      <div class="campos">
        <label>
          <span>Algoritmo</span>
          <select id="algoritmo">
            <option value="A*">A*</option>
            <option value="IDA*">IDA*</option>
          </select>
        </label>
        <label>
          <span>Heurística</span>
          <select id="heuristica">
            <option value="manhattan">Distancia Manhattan</option>
            <option value="mal_colocadas">Fichas mal colocadas</option>
          </select>
        </label>
        <label>
          <span>Mezcla aleatoria</span>
          <select id="nivelAleatorio">
            <option value="10">10 movimientos</option>
            <option value="20">20 movimientos</option>
            <option value="30" selected>30 movimientos</option>
            <option value="50">50 movimientos</option>
            <option value="100">100 movimientos</option>
          </select>
        </label>
      </div>
    </section>

    <section class="panel zona-juego">
      <div class="titulo-seccion">
        <span class="numero-seccion">02</span>
        <div>
          <h2>Tablero</h2>
          <p>Desliza las fichas hacia el espacio vacío</p>
        </div>
      </div>

      <div class="tablero-marco">
        <div id="tablero" class="tablero" aria-label="Tablero de 8-Puzzle"></div>
      </div>

      <div class="acciones">
        <button id="resolver" class="boton principal">Resolver <span>▶</span></button>
        <button id="aleatorio" class="boton secundario">Aleatorio <span>⤨</span></button>
        <button id="reiniciar" class="boton secundario">Reiniciar <span>↺</span></button>
      </div>

      <div class="velocidad">
        <label for="velocidad">Velocidad de animación</label>
        <select id="velocidad">
          <option value="700">Lenta</option>
          <option value="350" selected>Normal</option>
          <option value="120">Rápida</option>
        </select>
      </div>
      <p id="mensaje" class="mensaje" role="status">Prepara un tablero para comenzar.</p>
    </section>

    <section class="panel personalizado">
      <div class="titulo-seccion">
        <span class="numero-seccion">03</span>
        <div>
          <h2>Tablero personalizado</h2>
          <p>Introduce nueve números del 0 al 8. El cero representa el espacio vacío.</p>
        </div>
      </div>
      <div class="entrada-personalizada">
        <input id="entradaTablero" type="text" inputmode="numeric"
          placeholder="Ejemplo: 1 2 3 4 5 6 7 8 0"
          aria-label="Nueve números del tablero">
        <button id="cargarTablero" class="boton secundario">Cargar tablero</button>
      </div>
    </section>

    <section class="panel resultados">
      <div class="titulo-seccion">
        <span class="numero-seccion">04</span>
        <div>
          <h2>Resultados</h2>
          <p>Datos de la ejecución realizada en Python</p>
        </div>
      </div>
      <div class="metricas">
        <article class="metrica">
          <span>Movimientos</span>
          <strong id="movimientos">--</strong>
        </article>
        <article class="metrica">
          <span>Estados expandidos</span>
          <strong id="expansiones">--</strong>
        </article>
        <article class="metrica">
          <span>Tiempo de búsqueda</span>
          <strong id="tiempo">--</strong>
          <small>segundos</small>
        </article>
      </div>
    </section>

    <footer>8-Puzzle IA · A* · IDA* · Python + Flask</footer>
  </main>
  <script src="{{ url_for('static', filename='script.js') }}"></script>
</body>
</html>
HTML

cat > "$BASE/static/style.css" <<'CSS'
:root {
  color-scheme: dark;
  --fondo: #101827;
  --panel: #1b293b;
  --borde: #30435b;
  --texto: #f3f7fc;
  --suave: #9eafc4;
  --azul: #438fe0;
  --azul-claro: #75b5ff;
  --verde: #48b58b;
}

* { box-sizing: border-box; }

body {
  margin: 0;
  min-height: 100vh;
  padding: 24px 14px 40px;
  background:
    radial-gradient(ellipse at 50% 0%, #1d3653 0%, transparent 48%),
    var(--fondo);
  color: var(--texto);
  font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
}

button, input, select { font: inherit; }

.app { width: min(100%, 720px); margin: 0 auto; }

.encabezado { text-align: center; margin: 8px 0 26px; }
.marca {
  display: inline-block;
  padding: 5px 11px;
  border: 1px solid #45617e;
  border-radius: 20px;
  color: var(--azul-claro);
  font-size: 11px;
  font-weight: 800;
  letter-spacing: 2px;
}
.marca span { color: var(--suave); }
.encabezado h1 { margin: 13px 0 4px; font-size: clamp(32px, 8vw, 46px); letter-spacing: -1.5px; }
.encabezado h1 span { color: var(--azul-claro); }
.encabezado p { margin: 0; color: var(--suave); font-size: 14px; }

.panel {
  margin: 15px 0;
  padding: 20px;
  border: 1px solid var(--borde);
  border-radius: 17px;
  background: linear-gradient(145deg, #1e3045, var(--panel));
  box-shadow: 0 12px 30px #050b142b;
}

.titulo-seccion { display: flex; align-items: center; gap: 12px; margin-bottom: 18px; }
.numero-seccion {
  display: grid;
  place-items: center;
  flex: 0 0 34px;
  height: 34px;
  border-radius: 10px;
  background: #294766;
  color: var(--azul-claro);
  font-size: 12px;
  font-weight: 800;
}
.titulo-seccion h2 { margin: 0; font-size: 17px; }
.titulo-seccion p { margin: 3px 0 0; color: var(--suave); font-size: 12px; line-height: 1.45; }

.campos { display: grid; grid-template-columns: 1fr 1fr; gap: 13px; }
.campos label { display: grid; gap: 7px; min-width: 0; }
.campos label span, .velocidad label { color: #c4d1df; font-size: 12px; font-weight: 650; }
.campos label:last-child { grid-column: 1 / -1; }
select, input {
  width: 100%;
  min-width: 0;
  padding: 12px;
  border: 1px solid #40546d;
  border-radius: 10px;
  outline: none;
  background: #111d2c;
  color: var(--texto);
}
select:focus, input:focus { border-color: var(--azul-claro); }

.tablero-marco {
  width: min(100%, 390px);
  margin: 8px auto 19px;
  padding: 10px;
  border: 1px solid #3b5572;
  border-radius: 18px;
  background: #111d2b;
  box-shadow: inset 0 2px 14px #050b14a8;
}
.tablero {
  position: relative;
  width: 100%;
  aspect-ratio: 1;
  overflow: hidden;
  border-radius: 12px;
}
.casilla {
  position: absolute;
  display: grid;
  place-items: center;
  width: calc((100% - 16px) / 3);
  height: calc((100% - 16px) / 3);
  padding: 0;
  border: 1px solid #77b5f6;
  border-radius: 12px;
  background: linear-gradient(145deg, #559fe9, #2869b1);
  color: white;
  font-size: clamp(27px, 8vw, 43px);
  font-weight: 800;
  box-shadow: 0 5px 12px #07182b66, inset 0 1px 0 #ffffff35;
  transform: translate(var(--x), var(--y));
  transition: transform 260ms cubic-bezier(.2,.8,.2,1), background 180ms, box-shadow 180ms;
  cursor: pointer;
  -webkit-tap-highlight-color: transparent;
}
.casilla:active:not(.vacia) { filter: brightness(1.15); }
.casilla.vacia {
  border: 1px dashed #40546d;
  background: #19283a;
  box-shadow: none;
  cursor: default;
}
.casilla:disabled { opacity: 1; }

.acciones { display: flex; flex-wrap: wrap; justify-content: center; gap: 9px; }
.boton {
  min-height: 43px;
  padding: 10px 15px;
  border: 1px solid transparent;
  border-radius: 10px;
  font-size: 13px;
  font-weight: 750;
  cursor: pointer;
  transition: transform 150ms, filter 150ms, opacity 150ms;
}
.boton:active:not(:disabled) { transform: scale(.97); }
.boton:disabled { opacity: .45; cursor: not-allowed; }
.boton.principal { background: var(--verde); color: #08251c; }
.boton.secundario { border-color: #49617d; background: #263c55; color: #e5eef8; }
.boton span { margin-left: 5px; }

.velocidad {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  margin-top: 17px;
}
.velocidad select { width: auto; padding: 8px 10px; font-size: 12px; }

.mensaje {
  min-height: 22px;
  margin: 15px 0 0;
  color: var(--azul-claro);
  text-align: center;
  font-size: 13px;
}

.entrada-personalizada { display: flex; gap: 9px; }
.entrada-personalizada input { flex: 1; }
.entrada-personalizada .boton { flex: 0 0 auto; }

.metricas { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; }
.metrica {
  min-width: 0;
  padding: 14px 9px;
  border: 1px solid #354b64;
  border-radius: 12px;
  background: #142235;
  text-align: center;
}
.metrica span { display: block; min-height: 30px; color: var(--suave); font-size: 11px; line-height: 1.35; }
.metrica strong { display: block; margin-top: 5px; color: #8fc5ff; font-size: clamp(18px, 5vw, 25px); overflow-wrap: anywhere; }
.metrica small { color: var(--suave); font-size: 10px; }

footer { padding: 15px 0; color: #71869e; text-align: center; font-size: 11px; letter-spacing: .5px; }

@media (max-width: 480px) {
  body { padding: 14px 10px 30px; }
  .panel { padding: 16px 13px; }
  .campos { grid-template-columns: 1fr; }
  .campos label:last-child { grid-column: auto; }
  .entrada-personalizada { flex-direction: column; }
  .entrada-personalizada .boton { width: 100%; }
  .metricas { gap: 6px; }
  .metrica { padding: 11px 5px; }
  .metrica span { font-size: 10px; }
  .velocidad { flex-wrap: wrap; }
}
CSS

cat > "$BASE/static/script.js" <<'JS'
const META = [1, 2, 3, 4, 5, 6, 7, 8, 0];
let tablero = [...META];
let reproduciendo = false;

const tableroElemento = document.querySelector("#tablero");
const algoritmoElemento = document.querySelector("#algoritmo");
const heuristicaElemento = document.querySelector("#heuristica");
const mensajeElemento = document.querySelector("#mensaje");
const movimientosElemento = document.querySelector("#movimientos");
const expansionesElemento = document.querySelector("#expansiones");
const tiempoElemento = document.querySelector("#tiempo");
const entradaTablero = document.querySelector("#entradaTablero");
const nivelAleatorio = document.querySelector("#nivelAleatorio");
const velocidadElemento = document.querySelector("#velocidad");
const botones = [
  document.querySelector("#resolver"),
  document.querySelector("#aleatorio"),
  document.querySelector("#reiniciar"),
  document.querySelector("#cargarTablero")
];

function mensaje(texto) {
  mensajeElemento.textContent = texto;
}

function bloquear(estado) {
  reproduciendo = estado;
  botones.forEach(boton => boton.disabled = estado);
  algoritmoElemento.disabled = estado;
  heuristicaElemento.disabled = estado;
  nivelAleatorio.disabled = estado;
  velocidadElemento.disabled = estado;
}

function limpiarResultados() {
  movimientosElemento.textContent = "--";
  expansionesElemento.textContent = "--";
  tiempoElemento.textContent = "--";
}

function dibujarTablero() {
  tableroElemento.innerHTML = "";
  tablero.forEach((valor, indice) => {
    const ficha = document.createElement("button");
    const fila = Math.floor(indice / 3);
    const columna = indice % 3;
    ficha.type = "button";
    ficha.className = valor === 0 ? "casilla vacia" : "casilla";
    ficha.textContent = valor === 0 ? "" : valor;
    ficha.setAttribute("aria-label", valor === 0 ? "Espacio vacío" : `Ficha ${valor}`);
    ficha.disabled = reproduciendo || valor === 0;
    ficha.style.setProperty("--x", `calc(${columna} * (100% + 8px) / 3)`);
    ficha.style.setProperty("--y", `calc(${fila} * (100% + 8px) / 3)`);
    ficha.addEventListener("click", () => moverFicha(indice));
    tableroElemento.appendChild(ficha);
  });
}

function moverFicha(indice) {
  if (reproduciendo) return;
  const vacio = tablero.indexOf(0);
  const mismaFila = Math.floor(indice / 3) === Math.floor(vacio / 3);
  const distancia = Math.abs(indice - vacio);
  if ((mismaFila && distancia === 1) || distancia === 3) {
    [tablero[indice], tablero[vacio]] = [tablero[vacio], tablero[indice]];
    limpiarResultados();
    mensaje("Movimiento manual realizado.");
    dibujarTablero();
  }
}

function mezclar() {
  tablero = [...META];
  let anterior = -1;
  const cantidad = Number(nivelAleatorio.value);
  for (let paso = 0; paso < cantidad; paso++) {
    const vacio = tablero.indexOf(0);
    const fila = Math.floor(vacio / 3);
    const columna = vacio % 3;
    const opciones = [
      fila > 0 ? vacio - 3 : -1,
      fila < 2 ? vacio + 3 : -1,
      columna > 0 ? vacio - 1 : -1,
      columna < 2 ? vacio + 1 : -1
    ].filter(posicion => posicion >= 0 && posicion !== anterior);
    const siguiente = opciones[Math.floor(Math.random() * opciones.length)];
    [tablero[vacio], tablero[siguiente]] = [tablero[siguiente], tablero[vacio]];
    anterior = vacio;
  }
  limpiarResultados();
  dibujarTablero();
  mensaje(`Tablero mezclado con ${cantidad} movimientos legales.`);
}

function reiniciar() {
  tablero = [...META];
  limpiarResultados();
  dibujarTablero();
  mensaje("Tablero reiniciado.");
}

function cargarPersonalizado() {
  const valores = entradaTablero.value.trim().split(/[\\s,;]+/).map(Number);
  if (valores.length !== 9 || valores.some(n => !Number.isInteger(n)) ||
      [...valores].sort((a, b) => a - b).some((n, i) => n !== i)) {
    mensaje("Introduce los números del 0 al 8, sin repetir.");
    return;
  }
  let inversiones = 0;
  const fichas = valores.filter(n => n !== 0);
  for (let i = 0; i < fichas.length; i++) {
    for (let j = i + 1; j < fichas.length; j++) {
      if (fichas[i] > fichas[j]) inversiones++;
    }
  }
  if (inversiones % 2 !== 0) {
    mensaje("Este tablero no tiene solución. Prueba otra combinación.");
    return;
  }
  tablero = valores;
  limpiarResultados();
  dibujarTablero();
  mensaje("Tablero personalizado cargado.");
}

function esperar(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}

async function reproducirSolucion(movimientos) {
  const desplazamientos = {
    arriba: -3,
    abajo: 3,
    izquierda: -1,
    derecha: 1
  };
  const pausa = Number(velocidadElemento.value);
  for (const movimiento of movimientos) {
    const vacio = tablero.indexOf(0);
    const destino = vacio + desplazamientos[movimiento];
    if (destino < 0 || destino > 8) {
      throw new Error("La ruta recibida contiene un movimiento inválido.");
    }
    [tablero[vacio], tablero[destino]] = [tablero[destino], tablero[vacio]];
    dibujarTablero();
    await esperar(pausa);
  }
}

async function resolver() {
  if (reproduciendo) return;
  bloquear(true);
  limpiarResultados();
  mensaje("Python está buscando una solución...");
  try {
    const respuesta = await fetch("/api/resolver", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({
        estado: tablero,
        algoritmo: algoritmoElemento.value,
        heuristica: heuristicaElemento.value
      })
    });
    const datos = await respuesta.json();
    if (!respuesta.ok) throw new Error(datos.error || "No se pudo resolver el tablero.");

    movimientosElemento.textContent = datos.cantidad_movimientos;
    expansionesElemento.textContent = datos.expandidos;
    tiempoElemento.textContent = Number(datos.tiempo_segundos).toFixed(6);
    mensaje(`Solución encontrada. Reproduciendo ${datos.cantidad_movimientos} movimientos...`);
    await reproducirSolucion(datos.movimientos);
    mensaje("¡Tablero resuelto!");
  } catch (error) {
    mensaje(error.message || "Ocurrió un error al comunicarse con el servidor.");
  } finally {
    bloquear(false);
    dibujarTablero();
  }
}

document.querySelector("#resolver").addEventListener("click", resolver);
document.querySelector("#aleatorio").addEventListener("click", mezclar);
document.querySelector("#reiniciar").addEventListener("click", reiniciar);
document.querySelector("#cargarTablero").addEventListener("click", cargarPersonalizado);

dibujarTablero();
JS

echo "Interfaz actualizada correctamente."
echo "No se modificaron los algoritmos Python ni los resultados experimentales."
echo "Ejecuta: bash scripts/verificar.sh"
