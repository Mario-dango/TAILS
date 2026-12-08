# ⚡ Diseño Electrónico y PCB - T.A.I.L.S.

Este directorio contiene el proyecto de hardware de la placa de control principal del brazo robótico T.A.I.L.S.

El diseño se hizo íntegramente en **KiCad**, con el objetivo de reemplazar el cableado sobre protoboard, reducir el ruido eléctrico y centralizar en una sola placa la potencia y las señales.

---

## 📐 Diagrama esquemático

El núcleo de la placa es una **Blue Pill (STM32F103C8T6)** montada en zócalo. El circuito se divide en bloques funcionales:

![Diagrama esquemático de T.A.I.L.S.](resources/schematic.png)

### 🧠 Bloques principales

1. **Controlador STM32F103C8T6:** placa de desarrollo *Blue Pill* como microcontrolador principal, conectada por zócalo para poder reemplazarla.

![Bloque del microcontrolador](resources/sch03.png)

2. **Control de motores (ejes X, Y, Z):** tres zócalos para drivers de motores paso a paso **Pololu A4988**, con puentes de selección de micropaso (MS1, MS2, MS3) y capacitores de desacople en la alimentación de potencia (VMOT). El firmware trabaja en paso completo.

![Drivers A4988](resources/sch05.png)

![Conexión de los motores](resources/sch08.png)

3. **Finales de carrera e indicación:** tres entradas para los sensores ópticos (señal, 3,3 V, GND), activas en bajo y con *pull-up* de 47 kΩ. Cada línea gobierna además un transistor PNP **BC558** que enciende un LED testigo cuando el sensor se activa, sin cargar la señal que lee el STM32.

![Acondicionamiento de un final de carrera](resources/sch07.png)
![Finales de carrera de los tres ejes](resources/sch01.png)

4. **Alimentación:** a partir del riel de 12 V de una fuente AT (VCC, que alimenta VMOT de los A4988) se obtienen:
   * **5 V** con un regulador lineal **KIA7805** (TO-220, con disipador), que alimenta el servo de la pinza, el LCD y la entrada del regulador de 3,3 V.
   * **3,3 V** con un regulador ajustable **LM317** alimentado desde los 5 V (R1 = 330 Ω y preset de 1 kΩ), para la lógica de sensores y los LEDs.

   La verificación térmica del KIA7805 está en el Anexo C del informe: el disipador montado alcanza en reposo y con la pinza cerrando en forma intermitente, pero no para mantenerla haciendo fuerza indefinidamente.

![Etapa de alimentación](resources/sch04.png)

5. **Interfaz de usuario y salidas:**
   * LEDs de estado (`HOME`, `WAIT`, `FINISH`) y testigos de tensión (`VCC`, `5V`, `3.3V`).

![LEDs de estado y testigos](resources/sch06.png)

   * Salida PWM de 5 V para el servo de la pinza (PB9, TIM4 CH4).
   * Entrada para el pulsador externo de parada de emergencia (PB15, EXTI de máxima prioridad).

![Servo y parada de emergencia](resources/sch09.png)
![Conectores](resources/sch02.png)

---

## 🛤️ Diseño de la placa (layout)

![Layout 2D de la PCB](resources/layout.png)

### Consideraciones de diseño
* **Planos de masa:** polígonos de cobre en GND para disipar calor y aislar el ruido de la conmutación de los motores.
* **Pistas de potencia:** mayor ancho en las líneas de VCC y VMOT de los drivers A4988.
* **Motores PaP bipolares:** cada motor se conecta a su driver A4988 mediante un conector SIL de 4 pines:
   * `J1` → eje X (base).
   * `J3` → eje Y (hombro).
   * `J4` → eje Z (codo).

![Detalle del ruteo](resources/lay02.png)

### Indicadores LED y salidas de tensión
* **Salidas de tensión:** la placa expone las dos tensiones reguladas: la salida de la izquierda entrega 5 V y la de la derecha, 3,3 V.
* **LEDs de estado:** tres LEDs muestran los estados `HOME`, `WAIT` y `FINISH`.

![Salidas de tensión y LEDs](resources/lay03.png)

### Entrada de alimentación
* **Bornera de 12 V:** una bornera señalizada recibe los 12 V de la fuente, que alimentan directamente los motores (VMOT) y la etapa de regulación (5 V con el KIA7805 y, a partir de ellos, 3,3 V con el LM317).
* **Mejora posible:** reemplazar los reguladores lineales por convertidores *step-down* para mejorar la eficiencia energética y reducir el calor en el disipador.

![Entrada de alimentación](resources/lay04.png)

### Microcontrolador y pulsadores
* **Blue Pill:** procesa las señales y maneja la comunicación por USB con la PC.
* **Pulsadores:** la placa tiene un pulsador de parada de emergencia, que también puede llevarse a un botón externo por el conector SIL `J18`, y el pulsador de reset del microcontrolador.

![Microcontrolador y pulsadores](resources/lay05.png)

---

## 📦 Modelo 3D

Vista 1: cara superior de la PCB.
![Modelo 3D de la placa](resources/model.png)

Vista 2.
![Vista 3D 2](resources/mod01.png)

Vista 3.
![Vista 3D 3](resources/mod02.png)

Vista 4.
![Vista 3D 4](resources/mod03.png)

Vista 5: cara inferior del layout.
![Vista 3D 5](resources/mod04.png)

Vista 6: renderizado superior.
![Vista 3D 6](resources/mod05.png)

---

## 📋 Lista de materiales (BOM)
La lista interactiva está en [`bom/ibom.html`](./bom/ibom.html): permite ubicar cada componente en la placa y marcar los que ya se soldaron.

![Lista de materiales](resources/boom.png)

---
*Para editar o visualizar el proyecto completo, abrir el archivo `.kicad_pro` en KiCad 8.0 o superior. La carpeta `Kicad-STM32-master/` es una biblioteca de terceros con los símbolos y huellas de la Blue Pill.*
