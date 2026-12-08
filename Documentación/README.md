# 📚 Documentación y Recursos Técnicos - T.A.I.L.S.

Este directorio reúne el informe técnico del proyecto, las hojas de datos de los componentes, las fotos del prototipo y las consignas de la cátedra.

---

## 🗂️ Contenido

| Ruta | Qué hay |
| :--- | :--- |
| [`Informe_LaTeX/`](./Informe_LaTeX) | **Informe técnico** del proyecto en LaTeX (fuentes y paquete para Overleaf). |
| [`datasheets/`](./datasheets) | Hojas de datos de los componentes usados. |
| [`Fotos/`](./Fotos) | Fotos del desarrollo y del prototipo; `extra/` reúne las del montaje y el robot terminado, y `motores/` las de los motores. |
| `Diagrama de Bloques.png` | Diagrama de bloques del sistema. |
| `conf_pines_stm32f103c8t6.png` | Asignación de pines del STM32 exportada de STM32CubeMX. |
| `Consignas.docx` | Consignas del trabajo integrador de la cátedra. |
| `Informe.docx` | Primera versión del informe, previa a la versión en LaTeX. |

---

## 📑 Informe técnico

El informe sigue la plantilla de la cátedra *Microcontroladores y Electrónica de Potencia* y cubre:

1. Introducción y objetivos.
2. Esquema tecnológico y arquitectura de software (MVC).
3. Detalle de cada módulo de hardware: microcontrolador, motores y drivers, servo, finales de carrera, parada de emergencia, LCD, alimentación, placa y mecánica.
4. Funcionamiento general y máquina de estados.
5. Programación: reloj, generación de pasos, rampa trapezoidal, *homing*, interrupciones, PWM, USB e interfaz gráfica.
6. Etapas de montaje y ensayos.
7. Resultados: cumplimiento de la consigna, consumo eléctrico y especificaciones finales.
8. Conclusiones y perspectivas de mejora.

Anexos: pinout y conexiones (A), protocolo de comandos (B), cálculos con la verificación térmica de los reguladores (C), pruebas automatizadas (D), código fuente (E), y PCB y lista de materiales (F).

### Compilar
* **Overleaf:** *New Project → Upload Project* con `Informe_LaTeX/Informe_TAILS_overleaf.zip`, compilador **pdfLaTeX**, documento principal `main.tex`.
* **Local:** desde `Informe_LaTeX/fuente/`, compilar `main.tex` con pdfLaTeX + BibTeX (por ejemplo `latexmk -pdf main.tex`).

Las fuentes `.tex` de `fuente/` son la versión de referencia; el `.zip` se genera a partir de ellas. Ver [`Informe_LaTeX/fuente/LEEME.md`](./Informe_LaTeX/fuente/LEEME.md) para la estructura del proyecto y [`Informe_LaTeX/fuente/figuras/LEEME.md`](./Informe_LaTeX/fuente/figuras/LEEME.md) para el origen de cada figura.

---

## 📄 Hojas de datos (`datasheets/`)

| Archivo | Componente |
| :--- | :--- |
| `stm32f103c8.pdf` | Microcontrolador STM32F103C8T6 (Blue Pill) |
| `A4988-Stepper-Motor-Driver-*.{jpg,png}` | Driver de motor paso a paso A4988 (pinout y esquema del módulo) |
| `drv8825.pdf` | Driver DRV8825 (alternativa compatible pin a pin con el A4988) |
| `17PM-K049U-NMB.pdf` | Motor paso a paso NMB 17PM-K049U (1,8°) |
| `PM42L-048-HHC9.pdf` | Motor paso a paso PM42L-048 |
| `SG903.jpg` | Servo de la pinza |
| `KIA7805AP.PDF` | Regulador lineal de 5 V |
| `LM117 (1).PDF` | Regulador ajustable LM117/LM317 (3,3 V) |
| `BC557.PDF` | Transistores PNP BC556–BC558 (indicación de finales de carrera) |
| `LCD1602_I2C_Module.pdf` | Display LCD 16x2 con adaptador I²C (PCF8574) |

---
*La documentación de cada parte del código está en el README de su carpeta: [`interfaz/`](../interfaz), [`programa/`](../programa), [`PCB/`](../PCB) y [`diseño 3D/`](../diseño%203D).*
