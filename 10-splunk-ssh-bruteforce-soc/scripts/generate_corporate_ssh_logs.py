import random
from datetime import datetime, timedelta
from pathlib import Path

# 1. Configuración general de nuestro escenario corporativo
OUTPUT_FILE = Path("corporate_ssh_auth.log")
SEED = 42  # Fija la aleatoriedad para que puedas reproducir o variar cuando quieras
random.seed(SEED)

# Servidores Linux típicos en una empresa
HOSTS = ["prod-app-01", "prod-db-02", "dmz-bastion-01", "ci-runner-03"]

# Usuarios legítimos y usuarios objetivo habituales en ataques
LEGIT_USERS = ["jramirez", "mlopez", "cmendoza", "sdevops", "svc_deploy"]
TARGET_USERS = ["root", "admin", "ubuntu", "postgres", "test", "git", "oracle"]

# IPs internas/VPN legítimas vs IPs externas simuladas (rango TEST-NET-3 RFC 5737)
INTERNAL_IPS = ["10.10.20.15", "10.10.20.42", "172.16.8.10", "192.168.1.50"]
ATTACKER_IPS = ["203.0.113.45", "203.0.113.88", "203.0.113.120"]


def format_syslog_ts(dt: datetime) -> str:
    """Formatea una fecha al estilo clásico de /var/log/auth.log (ej: 'Dec 17 09:14:05')."""
    # En syslog, el día de un solo dígito suele llevar espacio extra; aquí usamos formato limpio
    return dt.strftime("%b %d %H:%M:%S")


def build_event(ts: datetime, host: str, event_type: str, user: str, ip: str, port: int) -> str:
    """Construye una línea de log realista estilo OpenSSH (sshd)."""
    prefix = f"{format_syslog_ts(ts)} {host} sshd[{random.randint(10000, 59999)}]:"

    if event_type == "accepted_key":
        return f"{prefix} Accepted publickey for {user} from {ip} port {port} ssh2: RSA SHA256:LabKeyFingerprint"
    if event_type == "accepted_pass":
        return f"{prefix} Accepted password for {user} from {ip} port {port} ssh2"
    if event_type == "failed_known_user":
        return f"{prefix} Failed password for {user} from {ip} port {port} ssh2"
    if event_type == "failed_invalid_user":
        return f"{prefix} Failed password for invalid user {user} from {ip} port {port} ssh2"
    if event_type == "disconnect_auth":
        return f"{prefix} Disconnected from authenticating user {user} {ip} port {port} [preauth]"

    raise ValueError(f"Tipo de evento no soportado: {event_type}")


def generate_logs() -> list[tuple[datetime, str]]:
    """Genera eventos normales y escenarios de ataque corporativos."""
    base_time = datetime(2026, 12, 17, 6, 0, 0)
    events: list[tuple[datetime, str]] = []

    # A) Actividad legítima recurrente (horario laboral y despliegues)
    for _ in range(140):
        offset_minutes = random.randint(0, 1080)  # 18 horas de ventana
        ts = base_time + timedelta(minutes=offset_minutes, seconds=random.randint(0, 59))
        host = random.choice(HOSTS)
        user = random.choice(LEGIT_USERS)
        ip = random.choice(INTERNAL_IPS)
        port = random.randint(40000, 62000)

        # El 85% de los accesos internos usan clave pública; el 15% contraseña
        etype = "accepted_key" if random.random() < 0.85 else "accepted_pass"
        events.append((ts, build_event(ts, host, etype, user, ip, port)))

    # B) Escenario 1: Fuerza bruta contra 'root' y 'admin' desde 203.0.113.45
    brute_start = base_time + timedelta(hours=3, minutes=10)
    attacker_1 = ATTACKER_IPS[0]
    host_1 = "dmz-bastion-01"
    for i in range(35):
        ts = brute_start + timedelta(seconds=i * 8)
        target = "root" if i % 3 != 0 else "admin"
        port = random.randint(40000, 62000)
        events.append((ts, build_event(ts, host_1, "failed_known_user", target, attacker_1, port)))
        if i % 5 == 0:
            events.append((ts + timedelta(seconds=1), build_event(ts, host_1, "disconnect_auth", target, attacker_1, port)))

    # C) Escenario 2: Password spraying / escaneo de usuarios inválidos desde 203.0.113.88
    spray_start = base_time + timedelta(hours=7, minutes=25)
    attacker_2 = ATTACKER_IPS[1]
    for i in range(28):
        ts = spray_start + timedelta(seconds=i * 15)
        host = random.choice(HOSTS[:3])
        invalid_user = random.choice(TARGET_USERS)
        port = random.randint(40000, 62000)
        events.append((ts, build_event(ts, host, "failed_invalid_user", invalid_user, attacker_2, port)))

    # D) Escenario 3: Ráfaga de fallos seguida de login exitoso sospechoso desde 203.0.113.120
    compromise_start = base_time + timedelta(hours=11, minutes=5)
    attacker_3 = ATTACKER_IPS[2]
    host_3 = "prod-app-01"
    for i in range(12):
        ts = compromise_start + timedelta(seconds=i * 6)
        events.append((ts, build_event(ts, host_3, "failed_known_user", "sdevops", attacker_3, random.randint(40000, 62000))))

    # Login exitoso 10 segundos después de los fallos
    success_ts = compromise_start + timedelta(seconds=82)
    events.append((success_ts, build_event(success_ts, host_3, "accepted_pass", "sdevops", attacker_3, 51422)))

    # Ordenar cronológicamente como ocurre en un archivo de log real
    events.sort(key=lambda item: item[0])
    return events


def main() -> None:
    events = generate_logs()
    lines = [line for _, line in events]
    OUTPUT_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")

    # Pequeño resumen para validar antes de cargar en Splunk
    total = len(lines)
    failed = sum(1 for l in lines if "Failed password" in l)
    accepted = sum(1 for l in lines if "Accepted " in l)
    invalid_u = sum(1 for l in lines if "invalid user" in l)

    print(f"Archivo generado: {OUTPUT_FILE.resolve()}")
    print(f"Total de eventos: {total}")
    print(f"  - Accesos exitosos (Accepted): {accepted}")
    print(f"  - Intentos fallidos (Failed password): {failed} (de los cuales {invalid_u} son 'invalid user')")


if __name__ == "__main__":
    main()