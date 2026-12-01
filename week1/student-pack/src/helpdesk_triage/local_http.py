"""Loopback-only classroom HTTP mock. Not a cloud or production server."""
from __future__ import annotations

import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import load_ticket
from .providers import MockProvider


class PracticeHandler(BaseHTTPRequestHandler):
    server_version = 'C275LocalPractice/1'
    sys_version = ''

    def setup(self):
        super().setup()
        self.connection.settimeout(3)

    def log_message(self, *args):
        pass  # No raw request, header, identifier or ticket logging.

    def reply(self, status, payload):
        data = json.dumps(payload).encode('utf-8')
        self.close_connection = True
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(data)))
        self.send_header('Connection', 'close')
        self.end_headers()
        try:
            self.wfile.write(data)
        except OSError:
            pass  # A disconnected local client is not a successful response.

    def do_GET(self):
        if self.path == '/health':
            return self.reply(200, {'status':'running', 'environment':'local HTTP mock'})
        self.reply(404, {'error':'Unknown practice route'})

    def do_POST(self):
        if self.path != '/triage':
            return self.reply(404, {'error':'Unknown practice route'})
        if self.headers.get('Origin'):
            return self.reply(403, {'error':'Use the local course client, not a browser page'})
        if self.headers.get('Transfer-Encoding'):
            return self.reply(400, {'error':'Send a bounded Content-Length request'})
        if self.headers.get_content_type() != 'application/json':
            return self.reply(415, {'error':'Content-Type must be application/json'})
        lengths = self.headers.get_all('Content-Length', [])
        if len(lengths) != 1:
            return self.reply(400, {'error':'Exactly one Content-Length is required'})
        try:
            length = int(lengths[0])
        except ValueError:
            return self.reply(400, {'error':'Invalid Content-Length'})
        if not 0 < length <= 4096:
            return self.reply(413, {'error':'Use 1 to 4096 bytes of synthetic JSON'})
        try:
            raw = self.rfile.read(length)
            if len(raw) != length:
                raise ValueError('Incomplete body')
            ticket = load_ticket(raw.decode('utf-8'))
        except (ValueError, OSError, RecursionError):
            return self.reply(400, {'error':'Use a JSON object with non-empty ticket_id and text strings'})
        result = MockProvider().triage(ticket)
        self.reply(200, json.loads(result.to_json()))


def create_server(port=8765):
    # Intentionally no host option: never expose this practice server to a network.
    server = ThreadingHTTPServer(('127.0.0.1', port), PracticeHandler)
    server.daemon_threads = True
    return server


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=8765)
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error('Choose a port from 1 to 65535')
    with create_server(args.port) as server:
        print(f'Local HTTP mock: http://127.0.0.1:{server.server_port}/triage', flush=True)
        print('Synthetic data only. No AWS/model API. Ctrl+C stops this server.', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print('\nLocal HTTP mock stopped.', flush=True)


if __name__ == '__main__':
    main()
