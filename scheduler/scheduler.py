import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent

SCRAPE_CMD = [sys.executable, str(ROOT / "scrape.py")]
GENERATE_HTML_CMD = [sys.executable, str(ROOT / "web" / "generate_html.py")]

# intervalo entre ejecuciones en segundos (ej: 300 = 5 minutos)
INTERVAL_SECONDS = 10


def run_command(cmd, label: str):
    print(f"\n[{datetime.now().isoformat(timespec='seconds')}] ▶ Ejecutando {label}...")
    try:
        result = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        print(f"[{label}] Código de salida:", result.returncode)
        if result.stdout:
            print(f"[{label}] STDOUT:\n{result.stdout}")
        if result.stderr:
            print(f"[{label}] STDERR:\n{result.stderr}")
    except Exception as e:
        print(f"[{label}] ❌ Error al ejecutar comando: {e}")


def main():
    print("=== Scheduler de scraping MULTICORE iniciado ===")
    print(f"Intervalo: {INTERVAL_SECONDS} segundos\n")

    while True:
        # 1) refrescar resultados (scraping multicore)
        run_command(SCRAPE_CMD, "scrape.py")

        # 2) regenerar HTML (opcional pero muy útil)
        run_command(GENERATE_HTML_CMD, "generate_html.py")

        print(f"\n[{datetime.now().isoformat(timespec='seconds')}] ✅ Ciclo completo. "
              f"Durmiendo {INTERVAL_SECONDS} segundos...")
        try:
            time.sleep(INTERVAL_SECONDS)
        except KeyboardInterrupt:
            print("\n⏹ Scheduler detenido por el usuario.")
            break


if __name__ == "__main__":
    main()
