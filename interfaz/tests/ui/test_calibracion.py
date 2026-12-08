"""
TEST UI CALIBRACIÓN — botón HOME y ángulos de la garra.

Cubre dos defectos:
 1. Al llegar la telemetría, el botón HOME mostraba el texto "HOME OK (:-H)"
    superpuesto a sus propias etiquetas (setText sobre un botón de dos líneas).
 2. Los campos de ángulo de la garra aceptaban valores negativos, que el
    firmware convertía a uint16_t y terminaban moviendo el servo a 180°.
"""
import pytest
from PyQt5.QtCore import Qt
from controller.main_controller import MainController


@pytest.fixture
def app_conectada(qtbot):
    controller = MainController()
    qtbot.addWidget(controller.view)
    controller.model.is_connected = lambda: True
    controller.connection_mgr.update_ui_connection_state(True)
    controller.enviados = []
    controller.connection_mgr.send_command = controller.enviados.append
    return controller


# ─────────────────────────────── 1. Botón HOME ───────────────────────────────
@pytest.mark.parametrize("calibrado, titulo", [(1, "HOME OK"), (0, "HOME ALL")])
def test_home_cambia_titulo_sin_texto_superpuesto(app_conectada, calibrado, titulo):
    app_conectada.connection_mgr.process_serial_data(
        "STATUS|X:0|Y:0|Z:0|S:000|C:%d|M:0|E:0" % calibrado)
    btn = app_conectada.view.btn_home
    assert btn.title() == titulo
    assert btn.text() == "", "El texto propio del botón se dibuja encima de las etiquetas."
    assert btn.lbl_command.text() == ":-H"


# ───────────────────────────── 2. Ángulos de garra ───────────────────────────
@pytest.mark.parametrize("campo", ["input_angle_open", "input_angle_close"])
def test_campo_de_angulo_no_acepta_signo_menos(app_conectada, qtbot, campo):
    w = getattr(app_conectada.view, campo)
    w.clear()
    qtbot.keyClicks(w, "-30")
    assert w.text() == "30"


@pytest.mark.parametrize("campo, boton, letra", [
    ("input_angle_open", "btn_set_open", "A"),
    ("input_angle_close", "btn_set_close", "P"),
])
def test_angulo_valido_se_envia(app_conectada, qtbot, campo, boton, letra):
    getattr(app_conectada.view, campo).setText("45")
    qtbot.mouseClick(getattr(app_conectada.view, boton), Qt.LeftButton)
    assert app_conectada.enviados[-1] == ":-%s45" % letra


@pytest.mark.parametrize("valor", ["-10", "181", "", "abc"])
@pytest.mark.parametrize("campo, boton", [
    ("input_angle_open", "btn_set_open"),
    ("input_angle_close", "btn_set_close"),
])
def test_angulo_invalido_no_se_envia(app_conectada, qtbot, campo, boton, valor):
    """setText() saltea el validador: el controlador igual tiene que frenarlo."""
    getattr(app_conectada.view, campo).setText(valor)
    antes = list(app_conectada.enviados)
    qtbot.mouseClick(getattr(app_conectada.view, boton), Qt.LeftButton)
    assert app_conectada.enviados == antes
