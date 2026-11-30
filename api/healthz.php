<?php

declare(strict_types=1);

require __DIR__ . '/bootstrap.php';

if ($_SERVER['REQUEST_METHOD'] !== 'GET') {
    json_response(405, ['ok' => false, 'error' => 'method_not_allowed']);
}

try {
    load_config();
    json_response(200, [
        'ok' => true,
        'service' => 'lead-receiver-timeweb',
        'php' => PHP_MAJOR_VERSION . '.' . PHP_MINOR_VERSION,
        'curl' => function_exists('curl_init'),
    ]);
} catch (Throwable $error) {
    json_response(500, ['ok' => false, 'error' => 'configuration_error', 'detail' => $error->getMessage()]);
}
