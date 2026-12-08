# 🦾 T.A.I.L.S. (Technical Articulated Intelligent Linkage System)

![Badge Status](https://img.shields.io/badge/Estado-Prototipo%20funcional-brightgreen)
![Badge Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![Badge STM32](https://img.shields.io/badge/Hardware-STM32F103-green?logo=stmicroelectronics)
![Badge Tests](https://img.shields.io/badge/Tests-117%20aprobados-brightgreen?logo=pytest)
![Badge License](https://img.shields.io/badge/License-MIT-lightgrey)

**T.A.I.L.S.** es un brazo robótico articulado de **3 grados de libertad** (base, hombro y codo) con **pinza** como efector final, desarrollado como proyecto final de la cátedra *Microcontroladores y Electrónica de Potencia* (Facultad de Ingeniería, UNCuyo).

El sistema combina una estructura impresa en 3D, una placa de control propia basada en **STM32F103C8T6 (Blue Pill)** con drivers **A4988**, y una interfaz de escritorio en **Python + PyQt5** que se comunica con el robot por **USB CDC**. Permite calibrar los ejes con finales de carrera, moverlos a mano (*jogging*), grabar rutinas de puntos en JSON y reproducirlas con velocidad, estado de pinza y espera por punto.

---

## 📸 Galería

| El robot | La interfaz de control |
| :---: | :---: |
| ![Brazo robótico T.A.I.L.S.](Documentación/Fotos/extra/TAILS.jpg) | ![Pestaña de Aprendizaje con la terminal](Documentación/Informe_LaTeX/fuente/figuras/gui_aprendizaje.png) |
| *Brazo montado con su gabinete de control* | *Pestaña de Aprendizaje: jogging, tabla de puntos y terminal de comandos* |

---

## ✨ Funcionalidades

| Funcionalidad | Cómo se resuelve |
| :--- | :--- |
| Calibración de ejes | *Homing* automático con finales de carrera ópticos (`:-H`) y cero manual (`:-Z`) |
| Aprendizaje de posiciones | *Jogging* desde la interfaz o el teclado y captura de puntos en una tabla editable |
| Rutinas | Archivos JSON en la PC: destino XYZ, pinza, velocidad (10–100 %) y espera (0–60 s) por punto |
| Ejecución | Secuenciador en la PC con *play*, pausa, detención y barra de progreso |
| Perfil de velocidad | Rampa trapezoidal por eje, de 50 a 1000 pasos/s |
| Seguridad | Parada de emergencia enclavada (botón físico o `:-S`, rearme con `:-R`) y topes articulares en firmware y en PC |
| Diagnóstico | Telemetría `STATUS` en tiempo real, terminal de comandos, ayuda del firmware (`:-?`), panel de test (`:*`), LCD 16x2 y LEDs |

---

## 🗂️ Organización del repositorio

| Carpeta | Contenido |
| :--- | :--- |
| 🖥️ [`interfaz/`](./interfaz) | Aplicación de escritorio en PyQt5 (patrón MVC), carpeta de rutinas JSON y la suite de pruebas automatizadas. |
| ⚡ [`programa/`](./programa) | Firmware del STM32 (`RobotArm`, STM32CubeIDE + HAL) y los proyectos de prueba por módulo que se usaron durante el desarrollo. |
| 🔌 [`PCB/`](./PCB) | Placa de control en KiCad: esquemáticos, layout, modelo 3D y lista de materiales interactiva. |
| 🛠️ [`diseño 3D/`](./diseño%203D) | Estructura base (MK2 Plus) y piezas propias: soportes de sensores, carcasa de la PCB y carcasa del LCD con la parada de emergencia. |
| 📚 [`Documentación/`](./Documentación) | Informe técnico en LaTeX, hojas de datos, fotos y consignas de la cátedra. |

---

## 🚀 Uso rápido de la interfaz

Requisitos: Python 3.10 o superior.

```bash
git clone https://github.com/Mario-dango/TAILS.git
cd TAILS/interfaz
pip install -r requirements.txt
python main.py
```

Con el robot conectado por USB, elegir el puerto COM en la barra superior y pulsar **Conectar**. Antes de mover el brazo conviene hacer **HOME ALL** en la pestaña Calibración.

Para correr las pruebas automatizadas (no necesitan el robot):

```bash
cd TAILS/interfaz
python -m pytest
```

El firmware se compila y se carga desde **STM32CubeIDE** abriendo `programa/RobotArm` (ver [`programa/README.md`](./programa/README.md)).

---

## 📑 Informe técnico

El informe completo (diseño, cálculos, programación, ensayos y resultados) está en [`Documentación/Informe_LaTeX/`](./Documentación/Informe_LaTeX). Las fuentes `.tex` están en `fuente/` y se compilan con pdfLaTeX; `Informe_TAILS_overleaf.zip` es la misma fuente empaquetada para subir a Overleaf.

---

## 🤝 Créditos y autoría
* **Desarrollador principal:** [Mario-dango](https://github.com/Mario-dango)
* **Diseño 3D base:** *Robot Arm MK2 Plus (Stepper Motor in Used)*, de [jackyltle](https://www.thingiverse.com/thing:2520572) (CC BY-NC; ver `diseño 3D/jackyltle_Structure`).
* **Institución:** Universidad Nacional de Cuyo, Facultad de Ingeniería.

---

## 📄 Licencia

El firmware, la interfaz, la PCB, las piezas 3D propias y la documentación se distribuyen bajo licencia **MIT** (ver [`LICENSE`](./LICENSE)).

La excepción es la estructura base del brazo en `diseño 3D/jackyltle_Structure/`, que pertenece a su autor y mantiene su licencia original **CC BY-NC** (atribución, sin uso comercial).

---

Hecho con ❤️ y mucho café en Mendoza, Argentina.
