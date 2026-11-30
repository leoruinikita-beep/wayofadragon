<?php

declare(strict_types=1);

function json_response(int $status, array $payload): void
{
    http_response_code($status);
    header('Content-Type: application/json; charset=utf-8');
    header('Cache-Control: no-store');
    header('X-Content-Type-Options: nosniff');
    echo json_encode($payload, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    exit;
}

function load_config(): array
{
    $override = getenv('LEAD_CONFIG');
    $path = $override ?: dirname(__DIR__, 2) . '/pd/lead-receiver/config.php';
    if (!is_file($path)) {
        throw new RuntimeException('Lead config is missing');
    }
    $config = require $path;
    if (!is_array($config) || empty($config['bitrix_webhook'])) {
        throw new RuntimeException('Lead config is invalid');
    }
    return $config;
}

function text_length(string $value): int
{
    return function_exists('mb_strlen') ? mb_strlen($value) : strlen($value);
}

function text_substr(string $value, int $start, int $length): string
{
    return function_exists('mb_substr') ? mb_substr($value, $start, $length) : substr($value, $start, $length);
}

function input_text(array $data, string $key): string
{
    if (!isset($data[$key]) || is_array($data[$key])) {
        return '';
    }
    return trim((string) $data[$key]);
}

function client_ip(): string
{
    if (!empty($_SERVER['HTTP_X_REAL_IP'])) {
        return $_SERVER['HTTP_X_REAL_IP'];
    }
    if (!empty($_SERVER['HTTP_X_FORWARDED_FOR'])) {
        $parts = explode(',', $_SERVER['HTTP_X_FORWARDED_FOR']);
        return trim($parts[0]);
    }
    return $_SERVER['REMOTE_ADDR'] ?? 'unknown';
}

function log_event(string $event, array $context = []): void
{
    $directory = dirname(__DIR__, 2) . '/pd/lead-receiver';
    if (!is_dir($directory) && !mkdir($directory, 0700, true) && !is_dir($directory)) {
        return;
    }
    $safe = ['event' => $event];
    foreach (['field', 'deal_id', 'error', 'ip'] as $key) {
        if (isset($context[$key])) {
            $safe[$key] = $context[$key];
        }
    }
    if (isset($context['name'])) {
        $safe['name'] = text_substr($context['name'], 0, 1) . '***';
    }
    if (isset($context['phone'])) {
        $digits = preg_replace('/\D+/', '', $context['phone']);
        $safe['phone'] = '*******' . substr($digits, -4);
    }
    $line = json_encode($safe, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    file_put_contents($directory . '/lead.log', $line . PHP_EOL, FILE_APPEND | LOCK_EX);
}

function bitrix_call(array $config, string $method, array $params)
{
    if (!function_exists('curl_init')) {
        throw new RuntimeException('PHP cURL is unavailable');
    }

    $url = rtrim($config['bitrix_webhook'], '/') . '/' . $method . '.json';
    $ch = curl_init($url);
    curl_setopt_array($ch, [
        CURLOPT_POST => true,
        CURLOPT_POSTFIELDS => http_build_query($params, '', '&', PHP_QUERY_RFC3986),
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_HTTPHEADER => ['Content-Type: application/x-www-form-urlencoded'],
        CURLOPT_CONNECTTIMEOUT => 8,
        CURLOPT_TIMEOUT => 25,
        CURLOPT_SSL_VERIFYPEER => true,
        CURLOPT_SSL_VERIFYHOST => 2,
    ]);

    $raw = curl_exec($ch);
    if ($raw === false) {
        $message = curl_error($ch);
        curl_close($ch);
        throw new RuntimeException($method . ': ' . $message);
    }
    $status = (int) curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);

    $response = json_decode($raw, true);
    if ($status >= 400 || !is_array($response) || isset($response['error'])) {
        $detail = is_array($response) && isset($response['error_description'])
            ? $response['error_description']
            : 'HTTP ' . $status;
        throw new RuntimeException($method . ': ' . $detail);
    }
    return $response['result'] ?? $response;
}
