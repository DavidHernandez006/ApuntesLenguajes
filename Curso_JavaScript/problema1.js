<<<<<<< HEAD
list_precios_helados = {
    "palito de agua": 0.6,
    "helado de crema": 1.0,
    "Bombon helado marca heladx": 1.6,
    "Bombon helado marca heladovich": 1.7,
    "Bombon helado marca helardo": 1.8,
    "Potecito de helado con confites": 2.9,
    "Pote de 1/4 kg": 2.9
}
let Dinero = parseFloat(prompt("Ingrese la cantidad de dinero que tiene: "));
let heladoMasCaro = 0;
let heladoMasBarato = 0;
for (let helado in list_precios_helados) {
    if (list_precios_helados[helado] > heladoMasCaro) {
        heladoMasCaro = list_precios_helados[helado];
    }
    if (list_precios_helados[helado] < heladoMasBarato || heladoMasBarato === 0) {
        heladoMasBarato = list_precios_helados[helado];
    }
}
if (Dinero >= heladoMasCaro) {
    alert("Puedes comprar el helado más caro: " + heladoMasCaro);
} else if (Dinero >= heladoMasBarato) {
    alert("Puedes comprar el helado más barato: " + heladoMasBarato);
} else {
    alert("No tienes suficiente dinero para comprar ningún helado.");
}   
=======
list_precios_helados = {
    "palito de agua": 0.6,
    "helado de crema": 1.0,
    "Bombon helado marca heladx": 1.6,
    "Bombon helado marca heladovich": 1.7,
    "Bombon helado marca helardo": 1.8,
    "Potecito de helado con confites": 2.9,
    "Pote de 1/4 kg": 2.9
}
let Dinero = parseFloat(prompt("Ingrese la cantidad de dinero que tiene: "));
let heladoMasCaro = 0;
let heladoMasBarato = 0;
for (let helado in list_precios_helados) {
    if (list_precios_helados[helado] > heladoMasCaro) {
        heladoMasCaro = list_precios_helados[helado];
    }
    if (list_precios_helados[helado] < heladoMasBarato || heladoMasBarato === 0) {
        heladoMasBarato = list_precios_helados[helado];
    }
}
if (Dinero >= heladoMasCaro) {
    alert("Puedes comprar el helado más caro: " + heladoMasCaro);
} else if (Dinero >= heladoMasBarato) {
    alert("Puedes comprar el helado más barato: " + heladoMasBarato);
} else {
    alert("No tienes suficiente dinero para comprar ningún helado.");
}   
>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
