<?php
// ============================================
// Proyecto: Quispe
// Archivo: suma_cuadrados.php
// Descripción: Calcular la suma de cuadrados para N=5
// ============================================

function sumaCuadrados($n) {
    $suma = 0;
    for ($i = 1; $i <= $n; $i++) {
        $suma += $i * $i;
    }
    return $suma;
}

$N = 5;
$resultado = sumaCuadrados($N);

echo "=== Suma de Cuadrados (N = $N) ===\n";
echo "Fórmula: 1² + 2² + 3² + ... + N²\n\n";

$detalle = "";
for ($i = 1; $i <= $N; $i++) {
    $detalle .= "$i²=" . ($i*$i);
    if ($i < $N) $detalle .= " + ";
}

echo "Detalle: $detalle\n";
echo "Resultado: $resultado\n";
?>
