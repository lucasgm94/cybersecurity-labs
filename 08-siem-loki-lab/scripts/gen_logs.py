"""
Generador de logs simulados para el laboratorio SIEM casero.

Manda a Loki tres fuentes:
  - job="auth"    (host srv01)    -> logs de SSH estilo auth.log
  - job="nginx"   (host srv01)    -> logs de acceso web estilo nginx
  - job="windows" (host WIN-DC01) -> eventos de seguridad de Windows en JSON

Al arrancar carga las ultimas 2 horas (con algunos ataques) y despues sigue
generando trafico normal y ataques ocasionales de forma continua.
"""
import os
import time
import json
import random
import datetime
import requests

LOKI = os.getenv("LOKI_URL", "http://loki:3100/loki/api/v1/push")
INTERVAL = int(os.getenv("INTERVAL", "10"))             # segundos entre envios
BACKFILL_HOURS = float(os.getenv("BACKFILL_HOURS", "2"))
NORMAL_RATE = float(os.getenv("NORMAL_RATE", "0.15"))   # eventos/seg por fuente
ATTACK_PROB = float(os.getenv("ATTACK_PROB", "0.08"))   # prob. de ataque por ciclo

NORMAL_IPS = ["192.168.1.10", "192.168.1.22", "192.168.1.35", "192.168.1.40"]
ATTACKER_IPS = ["45.155.205.12", "185.220.101.7", "103.77.192.4",
                "91.240.118.50", "162.142.125.33"]
NORMAL_USERS = ["lucas", "maria", "deploy", "backup"]
ATTACK_USERS = ["root", "admin", "ubuntu", "test", "oracle", "postgres", "pi", "guest"]
NORMAL_PATHS = ["/", "/login", "/api/data", "/api/users", "/static/app.js",
                "/static/style.css", "/dashboard", "/health"]
SCAN_PATHS = ["/wp-admin", "/.env", "/phpmyadmin", "/etc/passwd", "/admin",
              "/.git/config", "/backup.zip", "/server-status", "/xmlrpc.php"]
NORMAL_UAS = ["Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0",
              "Mozilla/5.0 (X11; Linux x86_64) Firefox/121.0",
              "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_1) Safari/605.1.15"]
ATTACK_UAS = ["sqlmap/1.7.2", "Nikto/2.5.0", "python-requests/2.31.0", "curl/8.4.0", "masscan/1.3"]


def ns(ts):
    return str(int(ts * 1_000_000_000))


def ssh_line(ts, ok, ip, user):
    t = time.strftime("%b %d %H:%M:%S", time.localtime(ts))
    pid = random.randint(1000, 9999)
    port = random.randint(30000, 60000)
    if ok:
        return f"{t} srv01 sshd[{pid}]: Accepted password for {user} from {ip} port {port} ssh2"
    if user in ATTACK_USERS and random.random() < 0.5:
        return f"{t} srv01 sshd[{pid}]: Failed password for invalid user {user} from {ip} port {port} ssh2"
    return f"{t} srv01 sshd[{pid}]: Failed password for {user} from {ip} port {port} ssh2"


def web_line(ts, ip, method, path, status, ua):
    t = time.strftime("%d/%b/%Y:%H:%M:%S +0000", time.gmtime(ts))
    size = random.randint(200, 5000)
    return f'{ip} - - [{t}] "{method} {path} HTTP/1.1" {status} {size} "-" "{ua}"'


def win_line(ts, event_id, user, ip, logon_type=3):
    when = datetime.datetime.fromtimestamp(ts, datetime.timezone.utc).isoformat()
    return json.dumps({
        "EventID": event_id,
        "Computer": "WIN-DC01",
        "TargetUserName": user,
        "IpAddress": ip,
        "LogonType": logon_type,
        "TimeCreated": when,
    })


def build_window(t0, t1, bursts):
    """Genera eventos entre t0 y t1: trafico normal mas 'bursts' ataques."""
    streams = {("auth", "srv01"): [], ("nginx", "srv01"): [], ("windows", "WIN-DC01"): []}
    auth = streams[("auth", "srv01")]
    web = streams[("nginx", "srv01")]
    win = streams[("windows", "WIN-DC01")]
    duration = max(t1 - t0, 1)

    # Trafico normal
    n = max(int(duration * NORMAL_RATE), 1)
    for _ in range(n):
        ts = random.uniform(t0, t1)
        ip = random.choice(NORMAL_IPS)
        user = random.choice(NORMAL_USERS)
        if random.random() < 0.3:
            auth.append([ns(ts), ssh_line(ts, True, ip, user)])
        if random.random() < 0.9:
            web.append([ns(ts), web_line(ts, ip, "GET", random.choice(NORMAL_PATHS),
                                         random.choice([200, 200, 200, 304]),
                                         random.choice(NORMAL_UAS))])
        if random.random() < 0.3:
            win.append([ns(ts), win_line(ts, 4624, user, ip)])

    # Ataques
    for _ in range(bursts):
        ip = random.choice(ATTACKER_IPS)
        burst_len = min(120.0, duration * 0.8)
        start = random.uniform(t0, max(t1 - burst_len, t0))
        kind = random.choice(["ssh", "web", "windows"])
        count = random.randint(20, 60)
        times = sorted(random.uniform(start, start + burst_len) for _ in range(count))

        if kind == "ssh":
            for ts in times:
                auth.append([ns(ts), ssh_line(ts, False, ip, random.choice(ATTACK_USERS))])
            # A veces el atacante termina entrando
            if random.random() < 0.3:
                ts = start + burst_len
                auth.append([ns(ts), ssh_line(ts, True, ip, random.choice(["root", "admin"]))])
        elif kind == "web":
            ua = random.choice(ATTACK_UAS)
            for ts in times:
                web.append([ns(ts), web_line(ts, ip, "GET", random.choice(SCAN_PATHS),
                                             random.choice([404, 403, 404, 401]), ua)])
        else:
            for ts in times:
                win.append([ns(ts), win_line(ts, 4625, random.choice(ATTACK_USERS), ip,
                                             random.choice([3, 10]))])
            if random.random() < 0.3:
                ts = start + burst_len
                win.append([ns(ts), win_line(ts, 4624, "admin", ip, 10)])

    return streams


def push(streams):
    payload = {"streams": []}
    for (job, host), values in streams.items():
        if values:
            payload["streams"].append({
                "stream": {"job": job, "host": host},
                "values": sorted(values),
            })
    if not payload["streams"]:
        return
    try:
        r = requests.post(LOKI, json=payload, timeout=15)
        total = sum(len(s["values"]) for s in payload["streams"])
        if r.status_code >= 300:
            print(f"[error] Loki respondio {r.status_code}: {r.text[:200]}", flush=True)
        else:
            print(f"[ok] {total} eventos enviados", flush=True)
    except requests.RequestException as e:
        print(f"[error] no se pudo enviar a Loki: {e}", flush=True)


def wait_for_loki():
    base = LOKI.split("/loki/api")[0]
    print(f"Esperando a Loki en {base} ...", flush=True)
    while True:
        try:
            if requests.get(base + "/ready", timeout=5).status_code == 200:
                print("Loki listo.", flush=True)
                return
        except requests.RequestException:
            pass
        time.sleep(3)


def main():
    wait_for_loki()
    end = time.time()
    start = end - BACKFILL_HOURS * 3600
    print(f"Cargando las ultimas {BACKFILL_HOURS} horas de datos...", flush=True)
    push(build_window(start, end, bursts=8))

    last = end
    print(f"Generacion continua cada {INTERVAL}s. Ctrl+C para detener.", flush=True)
    while True:
        time.sleep(INTERVAL)
        now = time.time()
        bursts = 1 if random.random() < ATTACK_PROB else 0
        push(build_window(last, now, bursts))
        last = now


if __name__ == "__main__":
    main()
