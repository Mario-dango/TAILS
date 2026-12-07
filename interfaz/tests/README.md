# 🧪 Módulo QA y Pruebas - Proyecto T.A.I.L.S.

Este directorio contiene toda la infraestructura de **Aseguramiento de Calidad (QA)** del proyecto T.A.I.L.S. 

Dado que probar interfaces gráficas dependientes de hardware físico suele ser un cuello de botella (*Hardware-in-the-Loop bottleneck*), este módulo implementa una estrategia de **Mocking** (simulación). Esto permite aislar la capa de software, garantizando que la lógica del patrón MVC y la UI funcionen perfectamente sin necesidad de tener el brazo robótico conectado por USB.

---

## 🛠️ Stack Tecnológico
La automatización está construida sobre los estándares de la industria para Python:
* **`pytest`**: Motor principal de ejecución de pruebas (Test Runner).
* **`pytest-qt`**: Extensión que permite inyectar eventos (clics de mouse, pulsaciones de teclado) directamente en el *Event Loop* de la memoria de PyQt5, simulando interacción humana real.
* **`unittest.mock` (MagicMock)**: Librería nativa para crear "objetos falsos", permitiendo anular llamadas a puertos COM físicos o fingir respuestas del microcontrolador.

---

## 🗂️ Estructura de Pruebas (Test Pyramid)

La suite de pruebas está dividida según su alcance y objetivo:

### 1. Pruebas Unitarias (`/unit`)
Pruebas ultrarrápidas de lógica pura (Backend). No levantan ventanas gráficas.
* **`test_model.py`**: Valida la capa de datos. Verifica que el motor de guardado y carga de rutinas en formato JSON serialice y deserialice la información sin corromperla.
* **`test_parsers.py`**: Valida la resiliencia del software. Asegura que el decodificador de telemetría extraiga bien las coordenadas de las tramas del STM32 (`STATUS|X:10...`) y, más importante, que el programa no sufra un *Crash* si el cable falla y recibe basura (`ASDF|X:??`).

### 2. Pruebas de Interfaz Automatizadas (`/ui`)
Pruebas visuales y de integración. Instancian la Ventana Principal y simulan a un usuario operando el software.
* **`test_learning_tab.py`**: Verifica que los botones de la pestaña "Aprendizaje" (como Guardar Punto o Limpiar Todo) interactúen correctamente con la tabla de memoria (`QTableWidget`), y que el **reordenamiento** de puntos (Subir / Bajar) mueva la fila, arrastre la selección, renumere la columna `#` y reindexe el mapa de "último valor válido" —que antes quedaba desfasado tras un borrado y podía restaurar el dato de otra fila—.
* **`test_execution.py`**: Valida el metrónomo automático (`QTimer`). Asegura que al presionar Play, la interfaz pase a estado de ejecución, y que el botón Stop detenga los temporizadores de manera segura para evitar fugas de memoria.
* **`test_telemetria.py`**: Cubre los tres defectos detectados sobre hardware real. (1) Los **LEDs de fines de carrera** se encienden al tocar cada final durante el homing y quedan retenidos ~0,7 s, porque el sensor se pisa unos milisegundos y sin retén el LED se prendía y apagaba entre dos refrescos sin que nadie lo viera. (2) Los badges **WAIT** y **FINISH** destellan: WAIT late mientras dura el movimiento y FINISH hace una ráfaga al terminarlo, sea un jog, un home o una rutina. (3) El **jogging y la ejecución respetan los topes articulares** (X=580, Y=130, Z=60) y recortan un JSON editado a mano. Incluye además la trama `STATUS|Homing...|M:1`, que no trae coordenadas y antes reventaba el parser sin dejar rastro.
* **`test_calibracion.py`**: Cubre la pestaña Calibración. El botón HOME cambia su título a *HOME OK* / *HOME ALL* sin que el texto se superponga y conserva el comando `:-H` en la segunda línea. Los campos de ángulo de la pinza no aceptan el signo menos, y solo se envía `:-A` / `:-P` con un entero de 0 a 180: un valor negativo, mayor a 180, vacío o no numérico se rechaza con un `ERROR` en la consola y no sale por el puerto.
* **`test_left_panel.py`**: Verifica el reparto del alto del panel izquierdo: los visores mantienen su proporción y el botón de parada solo toma el alto que sobra.
* **`test_view_facade.py`**: Fija el **contrato entre la Vista y el Controlador**. Recorre todos los widgets que `/controller` usa por nombre y falla si alguno desaparece, además de verificar el orden de columnas de la tabla de puntos y la sincronía de los dos toggles de Modo Kawaii. Nació de una regresión real: un rediseño de la capa `/view` dejó afuera el menú Herramientas y la app moría con `AttributeError` antes de abrir la ventana.

### 3. Emulación de Hardware (`/mocks`)
Herramientas para pruebas **Manuales y Exploratorias**.
* **`mock_stm32.py`**: Un script de Python diseñado para conectarse a un puerto COM virtual. Actúa como un "Espejo Falso" del robot: escucha los comandos ASCII del protocolo T.A.I.L.S. (`:-H`, `:#X..`, etc.) y responde con tramas de telemetría simuladas, permitiendo a los desarrolladores probar visualmente los LEDs y LCDs de T.A.I.L.S.

### 4. Documentación QA (`/manual`)
* **`test_plan.md`**: Define la matriz de cobertura y los Casos de Prueba (Smoke Tests) pensados para ejecutarse manualmente con el hardware físico real antes de liberar una nueva versión del software. Es un plan: sus casos no forman parte de la suite automatizada ni del informe.

---

## 🚀 Ejecución de Pruebas Automatizadas

Para correr toda la suite de regresión, abre una terminal en la raíz del proyecto (carpeta `interfaz`) y ejecuta:

```bash
python -m pytest
```

En una máquina sin pantalla se agrega `QT_QPA_PLATFORM=offscreen` (en PowerShell: `$env:QT_QPA_PLATFORM="offscreen"`).

### Resultado de la última ejecución

**117 pruebas, 117 aprobadas** (Python 3.10, PyQt5 5.15, `pytest` 9.2, `pytest-qt` 4.5). Reparto por archivo:

| Archivo | Pruebas |
| :--- | ---: |
| `unit/test_model.py` | 2 |
| `unit/test_parsers.py` | 2 |
| `ui/test_calibracion.py` | 14 |
| `ui/test_execution.py` | 4 |
| `ui/test_learning_tab.py` | 7 |
| `ui/test_left_panel.py` | 3 |
| `ui/test_telemetria.py` | 12 |
| `ui/test_view_facade.py` | 73 |
| **Total** | **117** |

El Anexo D del informe agrupa estas mismas pruebas por funcionalidad verificada.
