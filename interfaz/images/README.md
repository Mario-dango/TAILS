# 🖼️ Recursos visuales de la interfaz

Imágenes que usa la interfaz gráfica (capa *View*) de T.A.I.L.S.

## Contenido

| Carpeta / archivo | Qué contiene | Quién lo usa |
| :--- | :--- | :--- |
| `icons/` | Iconos PNG de los botones (`play`, `pause`, `x+`, `homexy`, `rearmar`, …) y el logo `TAILS_icono.png` / `TAILS.ico`. | `view/view.py` (`ICON_DIR`), mediante `set_btn_icon()` y `assign_all_icons()`. |
| `Aprendizaje/`, `Calibración/`, `Ejecución/` | Capturas de la **versión 1** de la interfaz (marzo de 2026), una por pestaña. | Ningún archivo del código: se conservan como registro histórico. |

Las capturas de la interfaz actual (v2, tema *Instrument Dark*) están en
[`Documentación/Informe_LaTeX/fuente/figuras/`](../../Documentación/Informe_LaTeX/fuente/figuras) (`gui_*.png`).

## Modo Kawaii

El menú superior y el botón de la barra superior activan o desactivan el **Modo Kawaii**:

* **Activado (por defecto):** cada botón muestra su icono de `icons/`, con el tamaño que se le pasó a `set_btn_icon()`.
* **Desactivado:** la vista recorre su registro de iconos (`icon_registry`) y los quita; los botones quedan solo con texto.

Si falta un icono, `set_btn_icon()` admite un `fallback` (por ejemplo, `kawaii.png` todavía no está dibujado y se usa `showHide.png`) y, si tampoco existe, avisa por consola sin interrumpir la aplicación.

*Al agregar iconos nuevos, mantener proporciones cuadradas (32×32, 64×64) para que no se deformen al escalarlos.*
