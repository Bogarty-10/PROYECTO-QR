"""Genera etiquetas QR locales con datos de prueba."""

import argparse
from pathlib import Path

import qrcode
from qrcode.exceptions import DataOverflowError


def crear_contenido(tipo: str, identificador: str) -> str:
    """Valida la entrada y devuelve el texto que contendrá el QR."""
    if tipo not in ("maquina", "repuesto"):
        raise ValueError("El tipo debe ser 'maquina' o 'repuesto'.")
    identificador = identificador.strip()
    if not identificador:
        raise ValueError("El identificador no puede estar vacío ni contener solo espacios.")
    return f"{tipo}:{identificador}"


def generar_qr(tipo: str, identificador: str, destino: Path) -> Path:
    """Guarda un PNG; si el destino existe, lo sustituye."""
    contenido = crear_contenido(tipo, identificador)
    destino = Path(destino)
    destino.parent.mkdir(parents=True, exist_ok=True)
    imagen = qrcode.make(contenido)
    imagen.save(destino, format="PNG")
    return destino


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tipo", choices=("maquina", "repuesto"))
    parser.add_argument("identificador", help="Identificador interno ficticio")
    parser.add_argument(
        "--salida", type=Path,
        help="Ruta del PNG. Por defecto: salida/<tipo>.png",
    )
    args = parser.parse_args()
    destino = args.salida or Path("salida") / f"{args.tipo}.png"
    try:
        generar_qr(args.tipo, args.identificador, destino)
    except DataOverflowError:
        parser.exit(1, "Error: el texto es demasiado largo para un código QR.\n")
    except (ValueError, OSError) as error:
        parser.exit(1, f"Error: {error}\n")
    print(f"QR guardado en {destino}")


if __name__ == "__main__":
    main()
