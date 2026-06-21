<<<<<<< HEAD
package PRUEBA.JAVA;

import  java.util.Scanner;

public class Clave {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.println("Que edad tienes? ");
        int edad = sc.nextInt();

        if (edad >= 18) {
            System.out.println("Que lenguaje de programacion sabes (Python / Java)");
            String lenguaje = sc.next();

            if (lenguaje.equals("Pyhon") || lenguaje.equals("Java")) {
                System.out.println("Cuanta experiencia tienes? ");
                int experiencia = sc.nextInt();

                if (experiencia > 5) {
                    System.out.println("Eres senior te pagaremos : 2500000");
                } else {
                    System.out.println("Eres junior te pagaremos: 1000000");
                }
            }
        }else {
            System.out.println("Eres menor de eda no pues pasar");
        }
    }
=======
package PRUEBA.JAVA;

import  java.util.Scanner;

public class Clave {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.println("Que edad tienes? ");
        int edad = sc.nextInt();

        if (edad >= 18) {
            System.out.println("Que lenguaje de programacion sabes (Python / Java)");
            String lenguaje = sc.next();

            if (lenguaje.equals("Pyhon") || lenguaje.equals("Java")) {
                System.out.println("Cuanta experiencia tienes? ");
                int experiencia = sc.nextInt();

                if (experiencia > 5) {
                    System.out.println("Eres senior te pagaremos : 2500000");
                } else {
                    System.out.println("Eres junior te pagaremos: 1000000");
                }
            }
        }else {
            System.out.println("Eres menor de eda no pues pasar");
        }
    }
>>>>>>> 813decbeb85458f1013f312a26d7becb28997b6a
}