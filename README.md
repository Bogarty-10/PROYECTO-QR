# Generador QR local

Primer módulo experimental de Digitame. Usa únicamente datos ficticios y funciona
sin servidor ni base de datos. Python 3.14.

## Preparación en PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

La instalación necesita acceso a Internet; generar los QR no lo necesita.
En VS Code, selecciona `.venv\Scripts\python.exe` como intérprete de Python.
No es necesario activar el entorno para ejecutar estos comandos.

## Uso

```powershell
.\.venv\Scripts\python.exe generador_qr.py maquina M-01
.\.venv\Scripts\python.exe generador_qr.py repuesto REP-0001
```

Generan `salida/maquina.png` y `salida/repuesto.png`, con los textos exactos
`maquina:M-01` y `repuesto:REP-0001`.

Para elegir otro destino:

```powershell
.\.venv\Scripts\python.exe generador_qr.py maquina M-02 --salida salida/maquina_M-02.png
```

Las rutas son relativas a la carpeta desde la que ejecutas el comando. Un destino
existente se sobrescribe. El nombre por defecto depende solo del tipo: usa
`--salida` si quieres conservar varias imágenes del mismo tipo. El identificador
no se utiliza como ruta de archivo.

Se admiten exactamente `maquina` y `repuesto`. Se eliminan los espacios exteriores
del identificador y se rechazan identificadores vacíos o con solo espacios.
Esta versión no impone otras reglas de formato; quedan pendientes de acordar.
El texto debe caber en un QR; si excede su capacidad se muestra un error.

`crear_contenido` valida y construye el texto; `generar_qr` crea la imagen y la
guarda; `main` recoge los argumentos de terminal y presenta los errores.

## Comprobaciones

```powershell
.\.venv\Scripts\python.exe -m unittest -v
.\.venv\Scripts\python.exe generador_qr.py otro M-01
.\.venv\Scripts\python.exe generador_qr.py maquina "   "
```

Los dos últimos comandos deben terminar con error. Las pruebas automáticas
comprueban el contenido preparado, el rechazo sin crear archivos, el formato PNG
y que la regeneración produce la misma imagen.

Para validar la lectura, abre ambas imágenes y escanéalas con un lector
independiente, por ejemplo el móvil. Comprueba el texto completo mostrado:

| Imagen | Texto esperado | Lectura independiente |
|---|---|---|
| `salida/maquina.png` | `maquina:M-01` | Pendiente |
| `salida/repuesto.png` | `repuesto:REP-0001` | Pendiente |

Repite la lectura tras regenerarlas. No se considera completado el módulo hasta
registrar estas lecturas. Estas etiquetas son de prueba, no definitivas para planta.
