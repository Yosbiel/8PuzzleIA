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
