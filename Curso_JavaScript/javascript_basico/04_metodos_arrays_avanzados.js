/**
 * ============================================================================
 * 4. MÉTODOS AVANZADOS DE ARRAYS
 * ============================================================================
 * Estos métodos son FUNDAMENTALES en el desarrollo web moderno. 
 * Todos ellos reciben una función (generalmente una Arrow Function) como parámetro.
 */

const numeros = [1, 2, 3, 4, 5];
const estudiantes = [
    { nombre: "Ana", nota: 8 },
    { nombre: "Luis", nota: 5 },
    { nombre: "Carlos", nota: 9 },
    { nombre: "Marta", nota: 4 }
];

// 🔹 forEach() -> Recorre el array. NO devuelve nada (es solo para hacer acciones).
console.log("--- 1. forEach ---");
numeros.forEach((num) => {
    console.log(`Número iterado: ${num}`); 
});


// 🔹 map() -> Transforma elementos. Devuelve un NUEVO ARRAY con la misma cantidad de elementos.
console.log("\n--- 2. map ---");
// Ejemplo: Multiplicar todos los números por 2
const numerosDobles = numeros.map(num => num * 2);
console.log("Original:", numeros);
console.log("Con map (x2):", numerosDobles);

// Ejemplo: Extraer solo los nombres de los estudiantes (muy usado para renderizar listas)
const nombres = estudiantes.map(est => est.nombre);
console.log("Nombres extraídos:", nombres);


// 🔹 filter() -> Filtra elementos. Devuelve un NUEVO ARRAY solo con los que cumplen la condición.
console.log("\n--- 3. filter ---");
// Ejemplo: Obtener solo los números pares
const pares = numeros.filter(num => num % 2 === 0);
console.log("Números pares:", pares);

// Ejemplo: Estudiantes que aprobaron (nota >= 6)
const aprobados = estudiantes.filter(est => est.nota >= 6);
console.log("Aprobados:", aprobados);


// 🔹 find() -> Busca UN elemento. Devuelve el PRIMER elemento que cumpla la condición.
console.log("\n--- 4. find ---");
// Útil cuando buscas un objeto específico por su ID o nombre único.
const estudianteBuscado = estudiantes.find(est => est.nombre === "Carlos");
console.log("Estudiante encontrado:", estudianteBuscado); 


// 🔹 some() -> Condición O. Devuelve TRUE si AL MENOS UN elemento cumple la condición.
console.log("\n--- 5. some ---");
const hayReprobados = estudiantes.some(est => est.nota < 6);
console.log("¿Hay algún reprobado?", hayReprobados); // true


// 🔹 every() -> Condición Y. Devuelve TRUE solo si TODOS los elementos cumplen la condición.
console.log("\n--- 6. every ---");
const todosAprobados = estudiantes.every(est => est.nota >= 6);
console.log("¿Todos aprobaron?", todosAprobados); // false


// 🔹 reduce() -> Acumulador. Reduce todo el array a un solo valor (ej: un total).
console.log("\n--- 7. reduce ---");
// Parámetros: (acumulador, elementoActual) => lógica, valorInicialDelAcumulador
const sumaTotal = numeros.reduce((acumulador, numActual) => acumulador + numActual, 0);
console.log("Suma de todos los números:", sumaTotal); 


// 🔹 sort() -> Ordenar. ¡ATENCIÓN: Modifica el array original!
console.log("\n--- 8. sort ---");
const desordenados = [5, 2, 8, 1, 4];
desordenados.sort((a, b) => a - b); // Lógica matemática para ordenar números de menor a mayor
console.log("Array ordenado:", desordenados); 


// 🔹 includes() -> Búsqueda simple. Devuelve TRUE si el array incluye un valor exacto.
console.log("\n--- 9. includes ---");
const mascotas = ["Perro", "Gato", "Loro"];
console.log("¿Incluye 'Gato'?", mascotas.includes("Gato")); // true
console.log("¿Incluye 'Pez'?", mascotas.includes("Pez")); // false
