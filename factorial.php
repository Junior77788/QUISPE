<?php
// ============================================
// Proyecto: Quispe
// Archivo: factorial.php
// Descripción: Calcular el factorial de un número
// ============================================

function factorial($n) {
    if ($n < 0) {
        return "Error: no existe factorial de números negativos";
    }
    if ($n == 0 || $n == 1) {
        return 1;
    }
    $resultado = 1;
    for ($i = 2; $i <= $n; $i++) {
        $resultado *= $i;
    }
    return $resultado;
}

$numero = 6;
$resultado = factorial($numero);

echo "=== Factorial de un número ===\n";
echo "Número: $numero\n";

// Mostrar detalle
$detalle = "";
for ($i = 1; $i <= $numero; $i++) {
    $detalle .= "$i";
    if ($i < $numero) $detalle .= " x ";
}

echo "Operación: $detalle\n";
echo "Resultado: $numero! = $resultado\n";

// Tabla de factoriales del 0 al 10
echo "\n--- Tabla de Factoriales (0 al 10) ---\n";
for ($i = 0; $i <= 10; $i++) {
    echo "$i! = " . factorial($i) . "\n";
}
?>
