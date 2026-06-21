/**
 * ============================================================================
 * 2. FUNCIONES
 * ============================================================================
 * Una función es un bloque de código reutilizable que realiza una tarea específica.
 * Recibe datos de entrada (parámetros), hace un proceso y devuelve un resultado (return).
 */

// 🔹 2.1 Función Clásica (Declarativa)
// Tiene "hoisting", lo que significa que puedes llamarla antes de escribirla en el código.
function saludar(nombre) {
    return "Hola " + nombre + "!";
}
console.log("Función Clásica:", saludar("David"));

// 🔹 2.2 Función Anónima o Expresiva
// Se guarda dentro de una variable. No tiene hoisting (debes escribirla antes de usarla).
const despedir = function(nombre) {
    return "Adiós " + nombre;
};
console.log("Función Anónima:", despedir("David"));

// 🔹 2.3 Funciones Flecha (Arrow Functions) -> Modernas y más cortas (ES6+)
// Es la forma más común de escribir funciones hoy en día (especialmente en React/Angular).
const multiplicar = (a, b) => {
    return a * b;
};
console.log("Función Flecha (Multiplicar):", multiplicar(5, 4));

// ✨ MAGIA DE LAS FUNCIONES FLECHA:
// Si la función tiene una sola línea, podemos omitir la palabra "return" y las llaves {}:
const sumar = (a, b) => a + b;
console.log("Función Flecha (Sumar en 1 línea):", sumar(5, 10));

// Si solo recibe UN parámetro, podemos omitir los paréntesis:
const cuadrado = x => x * x;
console.log("Función Flecha (1 parámetro):", cuadrado(6));
