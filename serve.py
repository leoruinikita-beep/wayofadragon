#!/usr/bin/env python3
"""
Локальный просмотр сайта — так же, как он будет работать в бою.

Зачем отдельный файл. Встроенный `python3 -m http.server` ищет файл строго
по имени и на адрес /gidy-i-perevodchiki-v-kitae отвечает 404. Боевой хостинг
(Cloudflare Pages, Netlify) сам подставляет .html и адреса на сайте идут без
расширения — ровно как на действующем wayofadragon.com. Этот сервер
повторяет то же поведение, чтобы локально видеть настоящие адреса.

Запуск:   python3 serve.py        (откроется на http://localhost:8080)
          python3 serve.py 3000   (другой порт)
"""

import http.server
import os
import socketserver
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8080


class Handler(http.server.SimpleHTTPRequestHandler):

    def __init__(self, *a, **kw):
        super().__init__(*a, directory=ROOT, **kw)

    def translate_path(self, path):
        full = super().translate_path(path)

        # /gidy-i-perevodchiki-v-kitae  ->  gidy-i-perevodchiki-v-kitae.html
        if not os.path.exists(full) and not path.rstrip('/').endswith('/'):
            if os.path.isfile(full + '.html'):
                return full + '.html'

        # /staty/ и /staty  ->  staty/index.html
        # Так же ведут себя Cloudflare Pages и Netlify: каталог отдаётся
        # файлом index.html внутри него.
        if os.path.isdir(full):
            idx = os.path.join(full, 'index.html')
            if os.path.isfile(idx):
                return idx

        # /page.html -> в бою такого адреса нет, 301 отдаёт хостинг.
        # Здесь просто показываем файл, чтобы не мешать работе.
        return full

    def end_headers(self):
        self.send_header('Cache-Control', 'public, max-age=0, must-revalidate')
        super().end_headers()

    def send_error(self, code, message=None, explain=None):
        """Несуществующий адрес должен отдавать код 404 И нашу страницу,
        а не служебную заглушку Python (требования к сайтам, п. 5.1)."""
        page = os.path.join(ROOT, '404.html')
        if code == 404 and os.path.isfile(page):
            with open(page, 'rb') as f:
                body = f.read()
            self.send_response(404)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            if self.command != 'HEAD':
                self.wfile.write(body)
            return
        super().send_error(code, message, explain)

    def log_message(self, fmt, *args):
        sys.stderr.write("%s\n" % (fmt % args))


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


if __name__ == '__main__':
    with Server(('127.0.0.1', PORT), Handler) as httpd:
        print('Сайт открыт: http://localhost:%d' % PORT)
        print('Адреса — как в бою, без .html. Остановить: Ctrl+C')
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print('\nОстановлено.')
