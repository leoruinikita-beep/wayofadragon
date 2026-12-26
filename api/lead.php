<?php

declare(strict_types=1);

require __DIR__ . '/bootstrap.php';

function read_lead_input(): array
{
    $length = (int) ($_SERVER['CONTENT_LENGTH'] ?? 0);
    if ($length > 65536) {
        json_response(400, ['ok' => false, 'error' => 'bad_body']);
    }

    $raw = file_get_contents('php://input');
    if (strlen($raw) > 65536) {
        json_response(400, ['ok' => false, 'error' => 'bad_body']);
    }

    $type = strtolower(trim((string) ($_SERVER['CONTENT_TYPE'] ?? '')));
    if (strpos($type, 'application/json') === 0) {
        $data = json_decode($raw, true);
        if (json_last_error() !== JSON_ERROR_NONE || !is_array($data)) {
            json_response(400, ['ok' => false, 'error' => 'bad_body']);
        }
        return $data;
    }

    if (strpos($type, 'application/x-www-form-urlencoded') === 0) {
        parse_str($raw, $data);
        if (!is_array($data)) {
            json_response(400, ['ok' => false, 'error' => 'bad_body']);
        }
        return $data;
    }

    json_response(400, ['ok' => false, 'error' => 'bad_body']);
}

function validation_error(string $field, string $detail): void
{
    log_event('validation_failed', ['field' => $field]);
    json_response(422, [
        'ok' => false,
        'error' => 'validation_failed',
        'field' => $field,
        'detail' => $detail,
    ]);
}

function rate_limit_error(string $ip): ?string
{
    $directory = __DIR__ . '/storage/rate-limit';
    if (!is_dir($directory) && !mkdir($directory, 0700, true) && !is_dir($directory)) {
        return null;
    }

    $file = $directory . '/' . hash('sha256', $ip) . '.json';
    $handle = @fopen($file, 'c+b');
    if (!$handle || !flock($handle, LOCK_EX)) {
        return null;
    }

    $raw = stream_get_contents($handle);
    $times = $raw ? json_decode($raw, true) : [];
    $now = time();
    if (!is_array($times)) {
        $times = [];
    }
    $times = array_values(array_filter($times, function ($timestamp) use ($now) {
        return is_int($timestamp) && $timestamp > $now - 86400;
    }));

    $minute = count(array_filter($times, function ($timestamp) use ($now) {
        return $timestamp > $now - 60;
    }));
    $hour = count(array_filter($times, function ($timestamp) use ($now) {
        return $timestamp > $now - 3600;
    }));
    $day = count($times);

    $error = null;
    if ($minute >= 3) {
        $error = 'too many requests per minute (3)';
    } elseif ($hour >= 10) {
        $error = 'too many requests per hour (10)';
    } elseif ($day >= 40) {
        $error = 'too many requests per day (40)';
    } else {
        $times[] = $now;
        rewind($handle);
        ftruncate($handle, 0);
        fwrite($handle, json_encode($times));
    }

    flock($handle, LOCK_UN);
    fclose($handle);
    return $error;
}

function validate_lead(array $input): array
{
    $data = [];
    foreach (['name', 'channel', 'channel_other', 'country_code', 'phone', 'comment',
        'source', 'source_name', 'page_url', 'lang', 'agree', 'website'] as $field) {
        $data[$field] = input_text($input, $field);
    }
    foreach (['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term',
        'gclid', 'gbraid', 'wbraid'] as $field) {
        $data[$field] = input_text($input, $field);
    }

    if (text_length($data['name']) < 2 || text_length($data['name']) > 60 ||
        preg_match('/[\d<>\{\}\[\]@]/u', $data['name'])) {
        validation_error('name', 'Имя: 2–60 символов, без цифр и специальных символов');
    }
    if (!in_array($data['channel'], ['WhatsApp', 'Telegram', 'MAX', 'Phone', 'Other'], true)) {
        validation_error('channel', 'Канал: WhatsApp, Telegram, MAX, Phone или Other');
    }
    if (!preg_match('/^\+\d{1,4}$/', $data['country_code'])) {
        validation_error('country_code', 'Код страны: от +1 до +9999');
    }
    $phoneLength = text_length($data['phone']);
    $isQuiz = $data['source'] === 'ua_quiz';
    $phonePattern = $isQuiz ? '/^\+?[\d\s()\-]+$/u' : '/^[\d\s()\-]+$/u';
    if ($phoneLength < 5 || $phoneLength > 25 || !preg_match($phonePattern, $data['phone'])) {
        validation_error('phone', 'Телефон: 5–25 символов, только цифры, пробелы, скобки и тире' .
            ($isQuiz ? ', можно + в начале' : ''));
    }
    if (!in_array(strtolower($data['agree']), ['true', '1', 'yes', 'on'], true)) {
        validation_error('agree', 'Нужно согласие на обработку персональных данных');
    }
    if (text_length($data['channel_other']) > 120) {
        validation_error('channel_other', 'Не более 120 символов');
    }
    if (text_length($data['comment']) > 2000) {
        validation_error('comment', 'Комментарий: не более 2000 символов');
    }
    if (text_length($data['source']) > 50) {
        validation_error('source', 'Источник: не более 50 символов');
    }
    if (text_length($data['source_name']) > 120) {
        validation_error('source_name', 'Название источника: не более 120 символов');
    }
    if (text_length($data['page_url']) > 500) {
        validation_error('page_url', 'URL страницы: не более 500 символов');
    }
    if ($data['lang'] === '') {
        $data['lang'] = 'ru';
    }
    if (!in_array($data['lang'], ['ru', 'en', 'zh'], true)) {
        validation_error('lang', 'Язык: ru, en или zh');
    }
    foreach (['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term'] as $field) {
        if (text_length($data[$field]) > 120) {
            validation_error($field, 'Не более 120 символов');
        }
    }
    foreach (['gclid', 'gbraid', 'wbraid'] as $field) {
        if (text_length($data[$field]) > 200) {
            validation_error($field, 'Не более 200 символов');
        }
    }
    return $data;
}

function lead_comments(array $data, string $phone, string $ip): string
{
    $isQuiz = $data['source'] === 'ua_quiz';
    $channel = $data['channel'] === 'Phone' ? ($isQuiz ? 'Звонок' : 'Позвонить') : $data['channel'];
    if ($isQuiz && $data['channel'] === 'Other' && $data['channel_other'] !== '') {
        $channel = $data['channel_other'];
    }
    $lines = [
        'Заявка с сайта wayofadragon.com',
        '',
        'Имя: ' . $data['name'],
        'Канал: ' . $channel,
        'Телефон: ' . $phone,
    ];
    if (!$isQuiz && $data['channel_other'] !== '') {
        $lines[] = 'Другой канал: ' . $data['channel_other'];
    }
    if ($data['comment'] !== '') {
        $lines[] = '';
        $lines[] = 'Комментарий клиента:';
        $lines[] = $data['comment'];
    }
    $lines[] = '';
    $lines[] = '───';
    $sourceName = $data['source_name'] !== '' ? $data['source_name'] : 'Сайт wayofadragon.com';
    $source = $data['source'] !== '' ? $data['source'] : 'site';
    $lines[] = 'Источник: ' . $sourceName . ' (кнопка: ' . $source . ')';
    $lines[] = 'Страница: ' . $data['page_url'];
    $lines[] = 'Язык: ' . $data['lang'];

    $marks = [];
    foreach (['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term',
        'gclid', 'gbraid', 'wbraid'] as $field) {
        if ($data[$field] !== '') {
            $marks[] = $field . '=' . $data[$field];
        }
    }
    if ($marks) {
        $lines[] = 'Метки: ' . implode(', ', $marks);
    }
    $lines[] = 'IP клиента: ' . $ip;
    return implode("\n", $lines);
}

if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    http_response_code(204);
    header('Allow: POST, OPTIONS');
    exit;
}
if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    json_response(405, ['ok' => false, 'error' => 'method_not_allowed']);
}

$input = read_lead_input();
if (input_text($input, 'website') !== '') {
    json_response(200, ['ok' => true]);
}

$ip = client_ip();
$rateError = rate_limit_error($ip);
if ($rateError !== null) {
    log_event('too_many_requests', ['ip' => $ip]);
    json_response(429, ['ok' => false, 'error' => 'too_many_requests', 'detail' => $rateError]);
}

$data = validate_lead($input);
$data['source'] = $data['source'] !== '' ? $data['source'] : 'site';
$data['source_name'] = $data['source_name'] !== '' ? $data['source_name'] : 'Сайт wayofadragon.com';
$fullPhone = $data['source'] === 'ua_quiz' && strpos($data['phone'], '+') === 0
    ? $data['phone']
    : $data['country_code'] . $data['phone'];

try {
    $config = load_config();
    $contactId = null;
    $duplicate = bitrix_call($config, 'crm.duplicate.findbycomm', [
        'type' => 'PHONE',
        'values' => [$fullPhone],
    ]);
    if (is_array($duplicate) && isset($duplicate[0]) && is_numeric($duplicate[0])) {
        $contactId = (int) $duplicate[0];
    }

    if (!$contactId) {
        $nameParts = preg_split('/\s+/u', $data['name'], 2);
        $contactId = bitrix_call($config, 'crm.contact.add', [
            'fields' => [
                'NAME' => $nameParts[0],
                'LAST_NAME' => $nameParts[1] ?? '',
                'PHONE' => [['VALUE' => $fullPhone, 'VALUE_TYPE' => 'WORK']],
                'SOURCE_ID' => $config['source_id'] ?? 'WEB',
                'TYPE_ID' => 'CLIENT',
                'OPENED' => 'Y',
                'COMMENTS' => text_substr($data['comment'], 0, 500),
            ],
        ]);
    }

    $dealFields = [
        'CATEGORY_ID' => $config['category_id'] ?? 1,
        'STAGE_ID' => $config['stage_id'] ?? 'C1:NEW',
        'SOURCE_ID' => $config['source_id'] ?? 'WEB',
        'CONTACT_ID' => $contactId,
        'ASSIGNED_BY_ID' => $config['assigned_by_id'] ?? 17,
        'TITLE' => 'Сайт · ' . $data['source_name'] . ' · ' . $data['name'],
        'COMMENTS' => lead_comments($data, $fullPhone, $ip),
        'UF_CRM_1776778649205' => 'https://wayofadragon.com',
        'UF_CRM_DEAL_AMO_LNVUEDRBCKLPMRZE' => 117,
    ];
    if ($data['gclid'] !== '') {
        $dealFields[$config['gclid_field'] ?? 'UF_CRM_GCLID'] = $data['gclid'];
    }
    foreach (['utm_source' => 'UTM_SOURCE', 'utm_medium' => 'UTM_MEDIUM',
        'utm_campaign' => 'UTM_CAMPAIGN', 'utm_content' => 'UTM_CONTENT',
        'utm_term' => 'UTM_TERM'] as $inputField => $bitrixField) {
        if ($data[$inputField] !== '') {
            $dealFields[$bitrixField] = $data[$inputField];
        }
    }

    $dealId = bitrix_call($config, 'crm.deal.add', ['fields' => $dealFields]);
    log_event('lead_created', [
        'deal_id' => $dealId,
        'name' => $data['name'],
        'phone' => $fullPhone,
    ]);
    json_response(200, ['ok' => true, 'deal_id' => $dealId]);
} catch (Throwable $error) {
    log_event('bitrix_unavailable', ['error' => $error->getMessage()]);
    json_response(502, ['ok' => false, 'error' => 'bitrix_unavailable']);
}
