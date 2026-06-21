/**
 * ============================================================================
 * 3. ARRAYS Y SUS MÉTODOS BÁSICOS
 * ============================================================================
 * Un Array (Arreglo o Lista) es una estructura que permite guardar múltiples 
 * valores en una sola variable.
 */

const frutas = ["Manzana", "Pera", "Plátano", "Naranja"];

// 📌 Acceder a elementos 
// IMPORTANTE: Los índices en programación siempre empiezan en 0, no en 1.
console.log("Primera fruta:", frutas[0]); // "Manzana"
console.log("Segunda fruta:", frutas[1]); // "Pera"

// 📌 Saber cuántos elementos tiene el array
console.log("Cantidad de frutas:", frutas.length); // 4

/* ----------------------------------------------------------------------------
   MÉTODOS BÁSICOS: AÑADIR Y QUITAR ELEMENTOS
   ---------------------------------------------------------------------------- */
let carrito = ["Camisa", "Pantalón"];
console.log("Carrito Inicial:", carrito);

// 🔹 push(): Añade uno o más elementos al FINAL del array.
carrito.push("Zapatos"); 
console.log("Después de push('Zapatos'):", carrito); // ["Camisa", "Pantalón", "Zapatos"]

// 🔹 pop(): Elimina y devuelve el ÚLTIMO elemento del array.
let ultimoEliminado = carrito.pop(); 
console.log("Después de pop():", carrito); // ["Camisa", "Pantalón"]
console.log("Elemento eliminado con pop:", ultimoEliminado); // "Zapatos"

// 🔹 unshift(): Añade uno o más elementos al PRINCIPIO del array.
carrito.unshift("Gorra"); 
console.log("Después de unshift('Gorra'):", carrito); // ["Gorra", "Camisa", "Pantalón"]

// 🔹 shift(): Elimina y devuelve el PRIMER elemento del array.
let primerEliminado = carrito.shift(); 
console.log("Después de shift():", carrito); // ["Camisa", "Pantalón"]
console.log("Elemento eliminado con shift:", primerEliminado); // "Gorra"
