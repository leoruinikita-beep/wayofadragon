<?php

declare(strict_types=1);

require __DIR__ . '/bootstrap.php';

if ($_SERVER['REQUEST_METHOD'] !== 'GET') {
    json_response(405, ['ok' => false, 'error' => 'method_not_allowed']);
}

$override = getenv('LEAD_CONFIG');
$path = $override ?: dirname(__DIR__, 2) . '/pd/lead-receiver/config.php';
$configForDiagnostics = include $path;
$configContents = @file_get_contents($path);
$diagnostics = [
    'config_exists' => is_file($path),
    'config_readable' => is_readable($path),
    'config_bytes' => $configContents === false ? false : strlen($configContents),
    'config_type' => gettype($configForDiagnostics),
    'config_keys' => is_array($configForDiagnostics) ? array_keys($configForDiagnostics) : [],
    'open_basedir' => ini_get('open_basedir'),
];

try {
    load_config();
    json_response(200, $diagnostics + [
        'ok' => true,
        'service' => 'lead-receiver-timeweb',
        'php' => PHP_MAJOR_VERSION . '.' . PHP_MINOR_VERSION,
        'curl' => function_exists('curl_init'),
    ]);
} catch (Throwable $error) {
    json_response(500, $diagnostics + [
        'ok' => false,
        'error' => 'configuration_error',
        'detail' => $error->getMessage(),
    ]);
}
