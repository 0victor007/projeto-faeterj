<?php
// Script PHP Gerado Aleatoriamente

function gerarDadosAleatorios($quantidade = 5) {
    $resultados = [];
    $tipos = ['Sucesso', 'Aviso', 'Erro', 'Info'];

    for ($i = 1; $i <= $quantidade; $i++) {
        $resultados[] = [
            'id' => $i,
            'codigo' => strtoupper(substr(md5(uniqid(rand(), true)), 0, 8)),
            'status' => $tipos[array_rand($tipos)],
            'valor' => rand(10, 1000) / 10,
            'timestamp' => date('Y-m-d H:i:s', strtotime("-" . rand(0, 30) . " days"))
        ];
    }
    return $resultados;
}

$dados = gerarDadosAleatorios(10);

header('Content-Type: application/json');
echo json_encode([
    'status' => 'sucesso',
    'mensagem' => 'Dados aleatórios gerados com sucesso!',
    'data' => $dados
], JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE);
?>
