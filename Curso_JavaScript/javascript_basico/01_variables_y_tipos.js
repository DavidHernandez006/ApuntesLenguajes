/**
 * ============================================================================
 * 1. VARIABLES Y TIPOS DE DATOS
 * ============================================================================
 */

// ❌ var: Forma antigua de declarar variables. (EVITAR SU USO HOY EN DÍA)
// Tiene problemas de alcance (scope) que pueden causar errores difíciles de detectar.
var nombreAntiguo = "Juan"; 

// ✅ let: Variables que pueden cambiar su valor (mutables).
// Úsalas cuando sepas que el valor va a cambiar en el futuro, como en un contador.
let edad = 20;
console.log("Edad inicial:", edad);
edad = 21; // Permitido
console.log("Edad actualizada:", edad);

// ✅ const: Constantes, su valor NO puede cambiar. (USAR POR DEFECTO)
// Ayuda a prevenir errores evitando que sobrescribas datos importantes accidentalmente.
const PI = 3.1416;
// PI = 3.14; // ❌ Daría error de asignación a constante

/* ----------------------------------------------------------------------------
   TIPOS DE DATOS PRINCIPALES (PRIMITIVOS)
   ---------------------------------------------------------------------------- */

// 🔹 String (Cadena de texto) - Se puede usar comillas dobles "", simples '' o invertidas ``
const texto = "Hola Mundo"; 
const saludo = `El valor de PI es ${PI}`; // Las comillas invertidas permiten inyectar variables

// 🔹 Number (Número) - Sirve para enteros y decimales
const numero = 42;          
const precio = 19.99;

// 🔹 Boolean (Verdadero o Falso) - Usado para lógica condicional
const esVerdad = true;      
const esMentira = false;

// 🔹 Undefined - Una variable que ha sido declarada pero aún no tiene valor
let sinDefinir; 
console.log(sinDefinir); // Imprime: undefined

// 🔹 Null - Un valor vacío asignado INTENCIONALMENTE
const nulo = null;          
