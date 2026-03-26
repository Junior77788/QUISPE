// ============================================
// Proyecto: Quispe
// Archivo: Calculos.java
// Descripción: Multiplicación, suma de cuadrados y factorial
// ============================================

public class Calculos {

    // --- 1. Multiplicación de 2 números ---
    public static double multiplicacion(double a, double b) {
        return a * b;
    }

    // --- 2. Suma de cuadrados N=5 ---
    public static int sumaCuadrados(int n) {
        int suma = 0;
        for (int i = 1; i <= n; i++) {
            suma += i * i;
        }
        return suma;
    }

    // --- 3. Factorial de un número ---
    public static long factorial(int n) {
        if (n < 0) {
            System.out.println("Error: no existe factorial de números negativos");
            return -1;
        }
        if (n == 0 || n == 1) return 1;
        long resultado = 1;
        for (int i = 2; i <= n; i++) {
            resultado *= i;
        }
        return resultado;
    }

    // ============================================
    // Método principal
    // ============================================
    public static void main(String[] args) {

        System.out.println("========================================");
        System.out.println("  PROYECTO QUISPE - Ingeniería Web");
        System.out.println("========================================");

        // Multiplicación
        double a = 7, b = 8;
        System.out.println("\n✦ Multiplicación:");
        System.out.printf("  %.0f x %.0f = %.0f%n", a, b, multiplicacion(a, b));

        // Suma de cuadrados
        int N = 5;
        int resultadoSC = sumaCuadrados(N);
        System.out.println("\n✦ Suma de Cuadrados (N=" + N + "):");
        StringBuilder detalleSC = new StringBuilder("  ");
        for (int i = 1; i <= N; i++) {
            detalleSC.append(i).append("²");
            if (i < N) detalleSC.append(" + ");
        }
        System.out.println(detalleSC + " = " + resultadoSC);

        // Factorial
        int numero = 6;
        long resultadoF = factorial(numero);
        System.out.println("\n✦ Factorial:");
        StringBuilder detalleF = new StringBuilder("  ");
        for (int i = 1; i <= numero; i++) {
            detalleF.append(i);
            if (i < numero) detalleF.append(" x ");
        }
        System.out.println(detalleF + " = " + resultadoF);
        System.out.println("  " + numero + "! = " + resultadoF);

        // Tabla de factoriales
        System.out.println("\n  Tabla de Factoriales (0 al 10):");
        for (int i = 0; i <= 10; i++) {
            System.out.println("    " + i + "! = " + factorial(i));
        }

        System.out.println("\n========================================");
    }
}
