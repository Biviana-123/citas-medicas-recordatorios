"""Funciones auxiliares del sistema de citas medicas."""


def generar_recordatorio(paciente, fecha, hora):
    """Devuelve el texto del recordatorio de una cita medica."""
    return (
        f"Hola {paciente}, le recordamos que tiene una cita medica "
        f"el {fecha} a las {hora}. Por favor, no olvide asistir."
    )