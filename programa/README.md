# 🤖 Firmware T.A.I.L.S. (STM32 Blue Pill)

Este directorio contiene el firmware del controlador del brazo robótico T.A.I.L.S.: **3 ejes articulares** (base, hombro y codo) movidos por motores paso a paso, más una **pinza** accionada por servo. Corre sobre un **STM32F103C8T6 (Blue Pill)** y se desarrolló en **STM32CubeIDE** con la librería **HAL**.

---

## 📂 Contenido de la carpeta

| Carpeta | Qué es |
| :--- | :--- |
| **`RobotArm/`** | **Firmware final.** Proyecto de STM32CubeIDE con el código modular descrito abajo. |
| `testPorts/` | Prueba de GPIO: conmuta salidas para detectar pines dañados de la Blue Pill. |
| `test pap/` | Primer movimiento de los tres A4988 (STEP/DIR con `HAL_Delay`). |
| `EjeX-StopX/` | EXTI con finales de carrera, TIM3 con LED y un eje con STEP por PWM de TIM2. |
| `usb_comand/` | USB CDC: eco de comandos y encendido de un LED desde la PC. |
| `USB-Eje-servo/` | Primer prototipo integrado (USB, tres ejes, servo, LCD y LEDs en un solo `main.c`). |

Los proyectos de prueba se conservan como registro del desarrollo incremental; sus resultados están en la sección 6 del informe.

### Compilar y cargar
1. Abrir **STM32CubeIDE** → *File → Open Projects from File System…* → seleccionar `programa/RobotArm`.
2. *Project → Build Project*.
3. Conectar un ST-Link a los pines SWD de la Blue Pill y usar *Run → Debug* (o *Run*).

La configuración de pines, relojes y periféricos está en `RobotArm.ioc` (se abre con el mismo STM32CubeIDE).

---

## 🗂️ Arquitectura de `RobotArm/Core`

| Archivo | Propósito |
| :--- | :--- |
| **`main.c` / `.h`** | Punto de entrada: inicializa periféricos, arranca los timers y corre el lazo principal (comandos USB, telemetría, LCD, LEDs). |
| **`robot_logic.c` / `.h`** | Intérprete de comandos ASCII, máquina de estados (`IDLE`, `HOMING`, `MOVING`, `ESTOP`), telemetría y ayuda por consola. |
| **`motor_driver.c` / `.h`** | Generación de pasos desde la ISR de TIM2, rampas trapezoidales, rutina de *homing* y límites articulares. |
| **`gripper_driver.c` / `.h`** | Servo de la pinza por PWM (TIM4); traduce ángulos a ancho de pulso y abre/cierra. |
| **`comm_manager.c` / `.h`** | Envío por USB CDC con espera acotada y utilidades de parseo (`BuscarValor`). |
| **`stm32f1xx_it.c`** | Manejadores de interrupción (TIM2, TIM3, EXTI15_10, USB). |
| **`lcd_i2c.c` / `.h`** | Driver del LCD 16x2 por I²C (PCF8574), con autodetección de dirección (0x27 / 0x3F). |
| **`robot_defines.h`** | Estructura `StepperMotor`, constantes del sistema y recorrido de cada eje (`MAX_POS_X/Y/Z`). |

---

## ⚙️ Funciones clave

### 🧠 Lógica (`robot_logic.c`)
* `Robot_ProcesarComando()`: verifica el enclavamiento de emergencia (en E-STOP solo acepta `:-R`) y despacha según el segundo carácter de la trama: `-` configuración, `#` movimiento, `+` aprendizaje, `*` test.
* `Robot_ModoEjecucion()`: extrae X, Y, Z, la velocidad del segmento y la pinza; recorta cada destino a `[0, MAX]` si el robot está calibrado y llama a `moveMotors()`.
* `Robot_UpdateTelemetry()`: se evalúa cada 50 ms y envía `STATUS|...` solo si algo cambió, más un *heartbeat* cada 2 s.
* `Robot_ReportInterrupts()`: imprime fuera de la ISR el origen de la última interrupción (`IRQ|...`).

### 💪 Motores (`motor_driver.c`)
* `moveMotors()`: fija destino y velocidad objetivo; no genera pasos por sí misma. Si el motor estaba quieto, arranca a la velocidad mínima.
* `Motor_Timer_Callback()`: se ejecuta en cada *tick* de TIM2 (50 µs). Por cada eje cuenta *ticks*, genera el flanco de STEP, actualiza la posición y recalcula la rampa (`CalculateSpeed`).
* `HomingMotors()`: rutina **bloqueante** y secuencial **Y → Z → X**. Si un sensor ya está presionado, primero se aleja hasta liberarlo; al final retrocede unos pasos (*back-off*) y fija el cero. Durante las esperas manda telemetría y atiende `:-S`.

### ✋ Interrupciones
* `EXTI15_10_IRQHandler` → `Motor_Sensor_Triggered()`: distingue el pin. El **E-STOP** (PB15) frena los tres ejes y enclava `STATE_ESTOP`; un **final de carrera** frena solo su eje y da la meta por alcanzada.

---

## 📡 Protocolo de comandos (USB CDC)

Todo comando es ASCII, empieza con `:` y termina en Enter. La Blue Pill aparece como puerto COM virtual; la interfaz lo abre a 115200 8N1, aunque en CDC la velocidad no influye.

### ⚙️ Configuración / calibración — prefijo `:-`
| Comando | Formato | Acción |
| :--- | :--- | :--- |
| **Homing** | `:-H` | Busca los 3 finales de carrera y fija el cero de máquina (bloqueante). |
| **Set Zero** | `:-Z` | Fija la posición actual como (0,0,0) y marca el robot como calibrado. |
| **Apertura de pinza** | `:-A<grados>` | Ángulo de apertura, 0–180. Fuera de rango responde `ERROR: angulo fuera de rango (0-180)`. Ej: `:-A120`. |
| **Cierre de pinza** | `:-P<grados>` | Ángulo de cierre, 0–180, con la misma validación. Ej: `:-P030`. |
| **Enable motores** | `:-E<0\|1>` | `:-E1` habilita el torque, `:-E0` lo libera. |
| **Velocidad global** | `:-V<nnn>` | Porcentaje `010`–`100` → `v = 10·%` pasos/s. Ej: `:-V050`. |
| **Stop / E-STOP** | `:-S` | Frena y **enclava la parada de emergencia** (igual que el botón físico). Se atiende en la ISR de recepción, así que funciona también durante el *homing*. |
| **Rearme** | `:-R` | Solo válido en E-STOP: vuelve a IDLE, reactiva los drivers y pide recalibrar. |
| **Handshake** | `:-I` | Responde `TAILS USB OK` y el estado del LCD (dirección I²C o `NO DETECTADO`). |
| **Ayuda (lista)** | `:-?` | Lista todos los comandos. |
| **Ayuda (ejemplo)** | `:-?<Letra>` | Ejemplo de un comando puntual. Ej: `:-?V`. |

### 🎯 Movimiento — prefijo `:#`
| Comando | Formato | Acción |
| :--- | :--- | :--- |
| **Mover** | `:#X<n>Y<n>Z<n>` | Posición absoluta en pasos; cada eje es opcional. Usa la velocidad vigente. |
| **Mover con velocidad** | `:#X..Y..Z..V<nnn>` | Igual, con la velocidad del segmento (`V010`–`V100`). |
| **Pinza** | `:#A` / `:#C` | Abre / cierra la pinza. |
| **Combinado** | `:#X..Y..Z..V050\|C` | Movimiento, velocidad y pinza en un solo comando (así envía cada paso la interfaz). |

Responde `Ejecutando -> X:.. Y:.. Z:.. V:.. G:..` con el estado al recibir el comando, y `AVISO|Limite de eje ...` si tuvo que recortar un destino.

### 🎓 Aprendizaje — prefijo `:+`
El aprendizaje se gestiona en la PC (*jogging* con `:#` y guardado en JSON). El firmware solo responde.

### 🧪 Test / diagnóstico — prefijo `:*`
Para el **Panel de Test** de la interfaz: ejercita una parte del hardware por vez, sin calibración ni rutinas.
| Comando | Formato | Acción |
| :--- | :--- | :--- |
| **LED** | `:*L<C><0\|1>` | `C`: `H`=Home, `W`=Wait, `F`=Finish, `P`=LED de placa (PC13). Ej: `:*LH1`. |
| **Motor** | `:*M<eje><±><nnn>` | Movimiento **relativo** de un eje en pasos. Ej: `:*MX+100`, `:*MZ-050`. |
| **Pinza** | `:*G<A\|C>` | Abre (`A`) o cierra (`C`). |

> Durante el E-STOP se rechazan todos los comandos salvo `:-R`.

### 📤 Telemetría (salida automática)
```
STATUS|X:<x>|Y:<y>|Z:<z>|S:<sx><sy><sz>|C:<0/1>|M:<0/1>|E:<0/1>
```
Posición, finales de carrera, calibrado, en movimiento y E-STOP activo. El campo `E` permite que la interfaz detenga su secuencia sola cuando se dispara la parada.

### 🪵 Origen de las interrupciones
```
IRQ|E-STOP: boton fisico (PB15)      IRQ|Fin de carrera: eje X (PB12)
IRQ|E-STOP: comando :-S (software)   IRQ|Fin de carrera: eje Y (PB13) / Z (PB14)
```

---

## 🔌 Pinout

### ⚡ Motores paso a paso (drivers A4988, paso completo)
| Eje | STEP | DIR |
| :--- | :--- | :--- |
| **X** (base) | `PA2` | `PA5` |
| **Y** (hombro) | `PA1` | `PA4` |
| **Z** (codo) | `PA0` | `PA3` |
| **Enable** | `PB8` | activo en bajo |

### 🛑 Sensores y seguridad (entradas con *pull-up*, flanco descendente)
| Función | Pin | Interrupción |
| :--- | :--- | :--- |
| **Final X** | `PB12` | EXTI 12 |
| **Final Y** | `PB13` | EXTI 13 |
| **Final Z** | `PB14` | EXTI 14 |
| **E-STOP** | `PB15` | EXTI 15 (prioridad máxima) |

### 📟 Otros periféricos
* **Servo de la pinza:** `PB9` (TIM4 CH4, 50 Hz).
* **LCD I²C:** `PB6` (SCL), `PB7` (SDA).
* **LEDs de estado:** `PB3` (Home), `PB4` (Finish), `PB5` (Wait); LED de placa en `PC13`.
* **USB:** `PA11` (D−), `PA12` (D+).

---

## ⏱️ Timers y velocidad

| Timer | Uso |
| :--- | :--- |
| **TIM2** | Base de generación de pasos a **20 kHz** (un *tick* cada 50 µs). |
| **TIM3** | Interrupción de 1 Hz (contador de segundos). Los *timeouts* del *homing* se miden con `HAL_GetTick()`. |
| **TIM4** | PWM del servo a 50 Hz; pulso de 550 µs (0°) a 2450 µs (180°). |

### Paso y velocidad
Para una velocidad `v` (pasos/s), el intervalo entre pasos en *ticks* de TIM2 es

$$N = \left\lfloor \frac{20000}{v} \right\rfloor \qquad f_{paso} = \frac{20000}{N+1}$$

(el pulso de STEP dura un *tick* más). En un motor de 1,8° (200 pasos/vuelta): `RPM = 60·f/200`.

| Comando | v pedida | f real | RPM (1,8°) |
| :--- | :--- | :--- | :--- |
| `:-V010` | 100 pasos/s | 99,5 Hz | 29,9 |
| `:-V050` | 500 pasos/s | 487,8 Hz | 146,3 |
| `:-V100` | 1000 pasos/s | 952,4 Hz | 285,7 |

### Rampas y límites por eje
Cada eje arranca a 50 pasos/s y acelera o frena de a `a` pasos/s por paso hasta la velocidad pedida (perfil trapezoidal, o triangular en recorridos cortos). En `motor_driver.c` cada eje tiene su propio tope y aceleración:

| Eje | Velocidad máxima | Aceleración |
| :--- | :--- | :--- |
| X (base) | 1000 pasos/s | 5 pasos/s por paso |
| Y (hombro) | 300 pasos/s | 2 pasos/s por paso |
| Z (codo) | 150 pasos/s | 1 paso/s por paso |

Y y Z levantan el brazo contra la gravedad y perdían pasos con los valores de X; por eso tienen tope y aceleración menores.

### Recorrido y *homing*
* Recorrido útil (`MAX_POS_X/Y/Z`): **X 580, Y 130, Z 60 pasos**. Tienen que coincidir con `RANGO_X/Y/Z` de `interfaz/view/ui_widgets.py`.
* Velocidad de búsqueda: 60 pasos/s en X e Y, 30 pasos/s en Z.
* *Timeout* de búsqueda: **16 s en X** (tarda 10,9 s en recorrer todo su rango) y **10 s en Y/Z**. Tiempo medido del *homing* completo: 15,6 s.

---

## 🔭 Mejoras futuras
* Mostrar en el LCD los mensajes de error que hoy solo aparecen en la consola, para diagnosticar sin la PC.
* Velocidad individual por eje desde un comando (`:-v<...>` no está implementado).
* Cortar el torque de los motores al entrar en E-STOP (hoy se detienen los pulsos pero se mantiene la retención).
