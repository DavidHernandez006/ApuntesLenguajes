/**
 * ============================================================================
 * 5. BUCLES (LOOPS) EN JAVASCRIPT
 * ============================================================================
 * Los bucles sirven para repetir un bloque de código varias veces de forma 
 * automática, hasta que se cumpla una condición.
 */

console.log("--- 1. Bucle FOR ---");
// 🔹 for: El bucle más común. Ideal cuando sabes exactamente cuántas veces quieres iterar.
// Estructura: for (inicialización; condición; incremento/decremento)
for (let i = 0; i < 5; i++) {
    console.log(`Bucle FOR: Iteración número ${i}`);
}


console.log("\n--- 2. Bucle WHILE ---");
// 🔹 while: Se repite MIENTRAS la condición sea verdadera. 
// Útil cuando NO sabes cuántas iteraciones habrá (ej. esperar a que un usuario acierte una contraseña).
// ¡CUIDADO! Debes asegurarte de modificar la variable de control, o harás un bucle infinito.
let contador = 0;
while (contador < 3) {
    console.log(`Bucle WHILE: Contador va en ${contador}`);
    contador++; // Modificamos la variable para que algún día termine
}


console.log("\n--- 3. Bucle DO...WHILE ---");
// 🔹 do...while: Muy parecido al while, pero se asegura de ejecutar el código 
// AL MENOS UNA VEZ antes de evaluar la condición.
let intentos = 0;
do {
    console.log(`Bucle DO...WHILE: Intento número ${intentos}`);
    intentos++;
} while (intentos < 1); // Aunque la condición ya sea falsa, se ejecutó una vez.


console.log("\n--- 4. Bucle FOR...OF (Para Arrays) ---");
// 🔹 for...of: La forma más moderna, limpia y recomendada para recorrer ARRAYS (y strings).
// No necesitas llevar la cuenta del índice (i). Simplemente extrae cada elemento.
const lenguajes = ["JavaScript", "Python", "Java", "C++"];

for (const lenguaje of lenguajes) {
    console.log(`Bucle FOR...OF: Aprendiendo ${lenguaje}`);
}


console.log("\n--- 5. Bucle FOR...IN (Para Objetos) ---");
// 🔹 for...in: Sirve para recorrer las PROPIEDADES (claves) de un OBJETO.
// Nota: No se recomienda usar for...in para arrays, para arrays usa for...of.
const usuario = {
    nombre: "David",
    rol: "Desarrollador",
    edad: 25
};

for (const propiedad in usuario) {
    // 'propiedad' es la clave (ej: "nombre"). usuario[propiedad] es el valor (ej: "David")
    console.log(`Bucle FOR...IN: ${propiedad} -> ${usuario[propiedad]}`);
}

/* ============================================================================
   RESUMEN RÁPIDO:
   - Usa "for" si necesitas contar (1, 2, 3...)
   - Usa "while" si dependes de un evento o condición indeterminada.
   - Usa "for...of" para recorrer Arrays (listas).
   - Usa "for...in" para recorrer Objetos (diccionarios/JSON).
   ============================================================================ */
