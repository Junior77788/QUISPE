<?php
// ============================================
// Proyecto: Quispe
// Archivo: multiplicacion.php
// Descripción: Calcular la multiplicación de 2 números
// ============================================

function multiplicar($a, $b) {
    return $a * $b;
}

// Valores de ejemplo
$num1 = 7;
$num2 = 8;
$resultado = multiplicar($num1, $num2);

echo "=== Multiplicación de dos números ===\n";
echo "Número 1: $num1\n";
echo "Número 2: $num2\n";
echo "Resultado: $num1 x $num2 = $resultado\n";

// Si se reciben parámetros por GET
if (isset($_GET['a']) && isset($_GET['b'])) {
    $a = (float)$_GET['a'];
    $b = (float)$_GET['b'];
    $res = multiplicar($a, $b);
    echo "\n--- Desde parámetros ---\n";
    echo "Resultado: $a x $b = $res\n";
}
?>
