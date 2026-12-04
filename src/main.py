"""Archivo principal del sistema de citas medicas con recordatorios."""
from utils import generar_recordatorio


def main():
    paciente = "Maria Lopez"
    fecha = "10/12/2026"
    hora = "09:30"
    print(generar_recordatorio(paciente, fecha, hora))


if __name__ == "__main__":
    main()
    