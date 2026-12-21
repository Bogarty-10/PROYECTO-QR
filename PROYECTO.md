# Proyecto QR — Digitame

## 🎯 Objetivo
Crear una web y una aplicación Android para identificar máquinas y repuestos mediante QR, localizar los repuestos en el almacén y consultar su stock y manuales.

## 🚀 Qué hacemos ahora
**Primer módulo: generador de códigos QR en local.**

Objetivo de la semana: generar un QR de máquina y otro de repuesto, leerlos con un dispositivo y comprobar que contienen la información correcta.

| Tarea (en orden) | Tiempo estimado | Estado | Cómo comprobarla |
|---|---:|---|---|
| 1. Revisar Python, VS Code, Git y código existente | 45 min | Pendiente · siguiente paso | Herramientas operativas y carpeta identificada |
| 2. Elegir biblioteca QR y definir datos de prueba | 30 min | Pendiente | Biblioteca y formato de prueba definidos |
| 3. Crear generador básico | 90 min | Pendiente | Dos imágenes QR guardadas |
| 4. Validar entradas y leer los QR | 90 min | Pendiente | Lectura correcta y errores controlados |
| 5. Revisar código, Git y preparar demostración | 90 min | Pendiente | Pruebas registradas y explicación propia |

Prioridad alta para todas estas tareas. Cada una depende de la anterior. Tiempos orientativos, repartidos en jornadas de hasta tres horas, reservando tiempo para aprender, probar y registrar avances.

## 1. Cómo funcionará el sistema

| Web de gestión | Aplicación Android |
|---|---|
| Registrar y consultar máquinas y repuestos | Escanear QR de máquinas y repuestos |
| Relacionar máquinas con repuestos | Consultar las relaciones entre ellos |
| Registrar ubicaciones | Mostrar almacén, pasillo, estantería y balda |
| Generar QR únicos y preparar etiquetas | Consultar stock y manuales disponibles |

Ejemplo: escanear el QR de un rodamiento para saber qué máquinas lo utilizan, dónde está y cuántas unidades hay.

El QR identifica la ficha. La ubicación, el stock y el manual se consultan en el sistema, de modo que pueden cambiar sin sustituir la etiqueta (diseño propuesto).

## 2. Lo acordado con Digitame
- Web de gestión y aplicación Android instalada directamente, sin Google Play.
- Identificar máquinas y repuestos con QR y consultar sus relaciones y ubicaciones.
- Mostrar stock y consultar los manuales que facilite la empresa.
- Sistema final en la nube, dispositivos conectados por WiFi; SIM si fuese necesaria.
- Desarrollar y revisar por bloques en local, usando VS Code e IA como apoyo. El generador QR fue indicado como posible primer bloque.
- Mantener un documento de continuidad.

El encargo inicial es del 16/11/2026, la asignación del 23/11 y la reunión de seguimiento del 14/12. Stock, manuales y conectividad se recogen también de las aclaraciones de Andy. No equivalen a una validación del software.

## 3. Generador QR: primera versión

**Propuesta para pruebas, no para etiquetas definitivas.**

- Entrada: tipo de elemento e identificador interno.
- Ejemplos ficticios: `maquina:M-01` y `repuesto:REP-0001`.
- Salida: imagen PNG que pueda guardarse y escanearse.
- Rechazar tipos desconocidos e identificadores vacíos; definir las demás reglas del identificador antes de probarlas.
- No guardar stock, ubicación, manuales ni secretos dentro del QR.
- No necesita servidor, base de datos ni aplicación Android para esta primera prueba.

### Cuándo estará terminado
- [ ] Genera y guarda un QR legible de máquina y otro de repuesto.
- [ ] Un lector independiente recupera exactamente el texto esperado de ambos.
- [ ] Rechaza identificadores vacíos o con solo espacios y tipos desconocidos.
- [ ] Diferencia máquina y repuesto aunque tengan el mismo identificador.
- [ ] Al regenerar el mismo tipo e identificador, conserva el contenido leído.
- [ ] Rechaza identificadores inválidos según las reglas que acordemos.
- [ ] Código revisado, pruebas registradas y explicación del funcionamiento.

Ninguna prueba ejecutada acreditada todavía. El formato definitivo y qué identifica cada etiqueta requieren confirmación antes de usarla en planta.

## 4. Herramientas y datos

| Parte | Herramienta prevista |
|---|---|
| Desarrollo | VS Code, Git e IA (Nemotron/NeMo u otros) |
| Generador y servidor de aplicación | Python y FastAPI |
| Web | React |
| Android | Kotlin y Android Studio |
| Datos | PostgreSQL |
| Diseño | Figma |
| Nube | Ubuntu, Docker y Docker Compose |

React, Kotlin, Python y FastAPI son propuestas. La infraestructura de nube está prevista, pero su configuración no está verificada. Web y Android consultarían los mismos datos mediante una API segura (HTTPS). Dominio, firewall, accesos y copias de seguridad se comprobarán antes del despliegue.

El modelo ya diseñado contiene máquinas, repuestos, ubicaciones y dos relaciones: máquina–repuesto y repuesto–ubicación. Se propone añadir cantidad a esta última para conocer el stock de cada balda y sumar el total sin duplicarlo. Ejemplo: 12 + 8 = 20 unidades. Una referencia comercial no tiene por qué ser el identificador interno.

## 5. Hoja de ruta

| Orden | Bloque | Estado | Resultado esperado |
|---|---|---|---|
| 1 | Análisis y diseño inicial | Realizado provisionalmente | Requisitos y modelo documentados |
| 2 | Entorno y generador QR | Pendiente · prioridad actual | QR generados y leídos |
| 3 | Revisar modelo y crear catálogo/API | Pendiente | Registrar y consultar fichas |
| 4 | Ubicaciones, compatibilidad y stock | Pendiente | Relaciones y cantidades correctas |
| 5 | Web de gestión | Pendiente | Altas, consultas y etiquetas |
| 6 | Android y manuales | Pendiente | Escaneo y consulta real |
| 7 | Integración y seguridad | Pendiente | Pruebas completas y permisos revisados |
| 8 | Nube y entrega | Pendiente | Acceso e instalación comprobados |

Orden propuesto, sujeto a las decisiones de Digitame. Revisar el ZIP de la primera reunión y los prototipos Figma cuando estén accesibles, antes de cerrar los diseños afectados.

### Pruebas para más adelante
- Cambiar ubicación y stock y consultar los datos actualizados con el mismo QR.
- Escanear un QR inexistente y mostrar un aviso.
- Abrir el manual correcto o avisar si falta; mostrar si no hay ubicación o máquinas asociadas.
- Consultar desde varios dispositivos; comprobar pérdida de conexión y reintento (propuesto).
- Comprobar instalación Android, permisos y seguridad antes de entregar.

## 6. Dudas para Digitame
- ¿QR por referencia, caja o unidad? ¿Identificador o URL? ¿Para qué sirve el hash mencionado? ¿Qué formato y material tendrán las etiquetas?
- ¿Se podrá modificar el stock desde la aplicación o solo consultarlo? ¿Habrá entradas, salidas, traslados y permisos?
- ¿Cómo se facilitarán los manuales y los datos iniciales (CSV/Excel u otro formato)?
- ¿Qué parte del sistema general de mantenimiento corresponde a Andy?
- ¿Qué dispositivos, cobertura, volumen de datos y tiempos de respuesta se esperan?

No bloquean el generador experimental, pero deben resolverse antes de las funcionalidades afectadas. No desarrollar todavía movimientos de stock, modo sin conexión, generación masiva ni módulos de mantenimiento sin concretar su alcance. WhatsApp es otro proyecto.

## 7. Forma de trabajar
Una tarea cada vez. Revisar el código existente antes de crear más; usar datos ficticios y no compartir claves. La IA debe respetar lo acordado, explicar los cambios y proponer pruebas. Revisar y comprender el código, probarlo y guardar cambios pequeños en Git. No dar por terminada una tarea sin evidencia.

Al cerrar cada jornada, actualizar aquí el estado de las tareas, resultados y siguiente paso. Registrar el aprendizaje personal en el diario independiente.

**Situación actual:** análisis, modelo y diseños documentados; entorno, código y pruebas sin verificar. Siguiente paso: comprobar Python, Git, VS Code y si existe código previo. No esperar al servidor.

Fuentes de consulta si surge una duda: encargo original, Especificaciones_almacen_QR, Modelo_almacen_QR, Propuesta_proyecto_QR_Digitame y Seguimiento.pdf. El índice completo, decisiones detalladas y pruebas numeradas se conservan en la versión 0.3 histórica; no usarla como instrucciones activas en paralelo. ZIP de reunión y Figma pendientes de inspección visual.
