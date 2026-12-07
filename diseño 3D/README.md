# 🖨️ Diseño 3D y Estructura Mecánica - T.A.I.L.S.

Este directorio contiene los modelos 3D (archivos `.STL` para imprimir y fuentes CAD) de la estructura del brazo T.A.I.L.S. y de las piezas que se diseñaron para el proyecto.

![Prototipo T.A.I.L.S.](../Documentación/Informe_LaTeX/fuente/figuras/robot_general.jpg)

---

## 🗂️ Contenido

| Ruta | Qué hay |
| :--- | :--- |
| [`jackyltle_Structure/`](./jackyltle_Structure) | Estructura base del brazo (diseño de terceros, ver créditos): `files/` con los `.STL` y `images/` con las imágenes de la publicación original. |
| `soporteSensor1.SLDPRT` / `.STL` | Soporte de final de carrera (SolidWorks). |
| `soporteSensor2.SLDPRT` / `.STL` | Segundo modelo de soporte de final de carrera (SolidWorks). |
| `casePCB.par` / `.stl` | Carcasa de la placa de control (Solid Edge). |
| `CarcasaLCD_E-Stop.par` / `.stl` | Marco del display LCD y del pulsador de parada de emergencia (Solid Edge). |

Los `.par` se abren con Solid Edge y los `.SLDPRT` con SolidWorks; los `.STL` van directo al laminador.

---

## 🦾 Estructura base (créditos)

La estructura es el **Robot Arm MK2 Plus (Stepper Motor in Used)** de **jackyltle**, publicado en Thingiverse: <https://www.thingiverse.com/thing:2520572>. Es una versión del diseño MK2 adaptada a motores paso a paso.

* Licencia: **Creative Commons – Atribución – No Comercial** (ver [`jackyltle_Structure/LICENSE.txt`](./jackyltle_Structure/LICENSE.txt)).
* La base gira sobre un rodamiento de bolillas impreso, accionada por engranajes (eje X). El hombro (eje Y) y el codo (eje Z) se mueven con un mecanismo de paralelogramo que mantiene la orientación del efector.
* La pinza se acciona con un servo a través de un par de engranajes (`EBAmk2_016_claw_gear_drive` / `EBAmk2_018_claw_gear_driven`).

El diseño original se controla con Arduino + grbl; en T.A.I.L.S. se reemplazó toda la electrónica y el firmware (STM32F103 con drivers A4988, ver [`programa/`](../programa) y [`PCB/`](../PCB)).

### Relaciones de transmisión

Engranajes rectos entre el piñón del motor y el engranaje de salida de cada eje:

| Eje | Piñón (motor) | Conducido (salida) | Relación | Módulo |
| :--- | :---: | :---: | :---: | :---: |
| X (base) | 19 | 108 | 5,68 | 1 |
| Y (hombro) | 19 | 47 | 2,47 | 1 |
| Z (codo) | 19 | 47 | 2,47 | 1 |
| Pinza | 10 | 16 | 1,60 | 1,5 |

Los ejes X, Y y Z usan motores paso a paso de 1,8° (NMB 17PM-K049U y PM42L-048) y la pinza un microservo. Las hojas de datos están en [`Documentación/datasheets/`](../Documentación/datasheets).

---

## 🧩 Piezas diseñadas para el proyecto

Se agregaron a la estructura base, diseñadas en Solid Edge y SolidWorks:

* **Soportes de finales de carrera:** fijan los microinterruptores de *homing* de los ejes X, Y y Z.
* **Carcasa de la PCB:** aloja la placa de control.
* **Marco del LCD y la parada de emergencia:** frente del gabinete con el display 16x2 y el pulsador rojo.

| Soportes de sensores | Frente del gabinete |
| :---: | :---: |
| ![Soportes de finales de carrera](../Documentación/Informe_LaTeX/fuente/figuras/soportes_sensores.jpg) | ![Panel frontal con LCD y parada de emergencia](../Documentación/Informe_LaTeX/fuente/figuras/panel_frontal.jpg) |

---
*La descripción completa de la mecánica está en la sección 3 del informe ([`Documentación/Informe_LaTeX`](../Documentación/Informe_LaTeX)).*
