# -*- coding: utf-8 -*-
"""求是终端 · 局域网服务（只暴露一个页面，给手机 / 平板打开用）

用法：
    python scripts/terminal_server.py                # 默认 0.0.0.0:8765
    python scripts/terminal_server.py --port 9000

只响应 / 与 /求是终端.html，其余路径一律 404，不会把 references/、原文库等暴露出去。
同一 Wi-Fi 下，手机浏览器打开本程序打印的「手机」地址即可。
"""
from __future__ import annotations

import argparse
import http.server
import os
import socket
import socketserver
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = "求是终端.html"


class Handler(http.server.BaseHTTPRequestHandler):
    server_version = "QiushiTerminal/1.0"

    def _serve(self, head_only: bool) -> None:
        path = urllib.parse.unquote(urllib.parse.urlparse(self.path).path)
        if path in ("/", "/index.html"):
            path = "/" + PAGE
        if path != "/" + PAGE:
            self.send_error(404, "Not Found")
            return
        fp = os.path.join(ROOT, PAGE)
        if not os.path.isfile(fp):
            self.send_error(404, "求是终端.html 不存在")
            return
        with open(fp, "rb") as f:
            data = f.read()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        if not head_only:
            self.wfile.write(data)

    def do_GET(self) -> None:
        self._serve(False)

    def do_HEAD(self) -> None:
        self._serve(True)

    def log_message(self, fmt, *args):
        try:
            sys.stderr.write("[terminal] " + (fmt % args) + "\n")
        except Exception:
            pass


def lan_ips():
    ips = []
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            s.connect(("8.8.8.8", 80))
            ips.append(s.getsockname()[0])
        finally:
            s.close()
    except OSError:
        pass
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            ip = info[4][0]
            if ip not in ips and not ip.startswith("127."):
                ips.append(ip)
    except OSError:
        pass
    return ips


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description="求是终端 · 局域网静态服务（只暴露 求是终端.html）")
    ap.add_argument("--host", default="0.0.0.0", help="监听地址，默认 0.0.0.0（允许局域网访问）")
    ap.add_argument("--port", type=int, default=8765, help="端口，默认 8765")
    args = ap.parse_args()

    page = os.path.join(ROOT, PAGE)
    if not os.path.isfile(page):
        print("找不到页面：%s" % page)
        return 1

    socketserver.ThreadingTCPServer.allow_reuse_address = True
    httpd = socketserver.ThreadingTCPServer((args.host, args.port), Handler)
    print("求是终端 已启动（只暴露 %s）" % PAGE)
    print("  本机： http://127.0.0.1:%d/" % args.port)
    for ip in lan_ips():
        print("  手机（同一 Wi-Fi）： http://%s:%d/" % (ip, args.port))
    print("手机与电脑需在同一局域网；API Key 只存在手机浏览器本地。按 Ctrl+C 停止。")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n已停止。")
    finally:
        httpd.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
