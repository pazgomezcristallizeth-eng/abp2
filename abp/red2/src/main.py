import flet as ft
from urllib.parse import urlparse
import serial
import time

# Definición de colores (ahora solo relevantes para la UI, no para el Makey Makey)
GUINDA = "#880016"
BLANCO = "#FFFFFF"
ARENA = "#F5E603"
FONDO = "#EDEDED"
ROJO = "#FF0000"
VERDE = "#00FF00"
CIAN = "#00FFFF"
MAGENTA = "#FF00FF"
AMARILLO = "#FFFF00"

# Función para convertir URLs de GitHub a raw
def to_raw_github(url: str) -> str:
    if not url:
        return url
    p = urlparse(url)
    if "github.com" in p.netloc and "/blob/" in p.path:
        parts = p.path.strip("/").split("/")
        if len(parts) > 5 and parts[2] == "blob":
            user, repo, branch, rest = parts
            return f"https://raw.githubusercontent.com/{user}/{repo}/{branch}/" + "/".join(rest)
    return url

# Lista de tuplas: (route, titulo, imagen, audio)
ROUTES = [
    ("/intro", "Introducción",
     "https://raw.githubusercontent.com/Prof-Luis1986/Proyctos_3roB/1.2/intro.gif",
     "https://raw.githubusercontent.com/Prof-Luis1986/Proyctos_3roB/1.2/intro.mp3"),
    ("/paso/1", "Capa de Entrada - Activacion",
     "https://raw.githubusercontent.com/Prof-Luis1986/Proyctos_3roB/refs/heads/1.2/1.png",
     "https://raw.githubusercontent.com/Prof-Luis1986/Proyctos_3roB/1.2/1.mp3"),
    ("/paso/2", "Capa Oculta - Procesamiento",
     "https://raw.githubusercontent.com/Prof-Luis1986/Proyctos_3roB/refs/heads/1.2/2.png",
     "https://raw.githubusercontent.com/Prof-Luis1986/Proyctos_3roB/1.2/2.mp3"),
    ("/paso/3", "Capa de Salida - Resultado",
     "https://raw.githubusercontent.com/Prof-Luis1986/Proyctos_3roB/refs/heads/1.2/3.png",
     "https://raw.githubusercontent.com/Prof-Luis1986/Proyctos_3roB/1.2/3.mp3"),
    ("/paso/4", "",
     "https://raw.githubusercontent.com/Prof-Luis1986/Proyctos_3roB/refs/heads/1.2/4.png",
     "https://raw.githubusercontent.com/Prof-Luis1986/Proyctos_3roB/1.2/4.mp3"),
    ("/paso/5", "Cerebro (Amarillo)",
     "https://raw.githubusercontent.com/Prof-Luis1986/Proyctos_3roB/refs/heads/1.2/5.png",
     "https://raw.githubusercontent.com/Prof-Luis1986/Proyctos_3roB/1.2/5.mp3"),
    ("/paso/6", "Paso 6",
     "https://raw.githubusercontent.com/Prof-Luis1986/Proyctos_3roB/refs/heads/1.2/6.png",
     "https://raw.githubusercontent.com/Prof-Luis1986/Proyctos_3roB/1.2/6.mp3"),
    ("/paso/7", "Paso 7",
     "https://raw.githubusercontent.com/Prof-Luis1986/Proyctos_3roB/refs/heads/1.2/7.png",
     "https://raw.githubusercontent.com/Prof-Luis1986/Proyctos_3roB/1.2/7.mp3"),
    ("/paso/8", "Paso 8",
     "https://github.com/Prof-Luis1986/Proyctos_3roB/blob/1.2/8.png",  # se normaliza abajo
     "https://raw.githubusercontent.com/Prof-Luis1986/Proyctos_3roB/1.2/8.mp3"),
    ("/paso/9", "Paso 9",
     "https://raw.githubusercontent.com/Prof-Luis1986/Proyctos_3roB/refs/heads/1.2/9.png",
     "https://raw.githubusercontent.com/Prof-Luis1986/Proyctos_3roB/1.2/9.mp3"),
    ("/paso/10", "Paso 10",
     "https://raw.githubusercontent.com/Prof-Luis1986/Proyctos_3roB/refs/heads/1.2/10.png",
     "https://raw.githubusercontent.com/Prof-Luis1986/Proyctos_3roB/1.2/10.mp3"),
    ("/cierre", "Cierre",
     "https://raw.githubusercontent.com/Prof-Luis1986/Proyctos_3roB/1.2/Cierre.gif",
     "https://raw.githubusercontent.com/Prof-Luis1986/Proyctos_3roB/1.2/Cierre.mp3"),
]

ROUTES = [(r, t, to_raw_github(img), aud) for (r, t, img, aud) in ROUTES]
ROUTE_INDEX = {r: i for i, (r,*_) in enumerate(ROUTES)}

# Configuración del puerto serial (¡Ajusta esto!)
SERIAL_PORT = "COM3"  # Reemplaza con el puerto correcto
SERIAL_BAUDRATE = 9600
try:
    arduino = serial.Serial(SERIAL_PORT, SERIAL_BAUDRATE)
    print(f"Conectado a Arduino en {SERIAL_PORT}")
except serial.SerialException as e:
    arduino = None
    print(f"Error al conectar con Arduino: {e}")
    print("La funcionalidad de Makey Makey estará desactivada.")

def main(page: ft.Page):
    page.title = "Sala Guía con Makey Makey"
    page.bgcolor = FONDO
    page.padding = 0
    page.spacing = 0

    # Estado
    indice_actual = 0
    reproduciendo = True
    led_encendido = False

    # Audio (ft.Audio aún existe en 0.28)
    audio = ft.Audio(src=ROUTES[0][3], autoplay=True, volume=1.0)
    page.overlay.append(audio)

    # Funciones de control
    def cambiar_indice(nuevo_indice):
        nonlocal indice_actual
        indice_actual = nuevo_indice % len(ROUTES)
        actualizar_contenido()
        
    def automatizar(e):
        indice

    def anterior_paso(e):
        cambiar_indice(indice_actual - 1)

    def siguiente_paso(e):
        cambiar_indice(indice_actual + 1)

    def ir_a_inicio(e):
        cambiar_indice(0)

    def ir_a_cierre(e):
        cambiar_indice(len(ROUTES) - 1)

    def toggle_play_pausa(e):
        nonlocal reproduciendo
        reproduciendo = not reproduciendo
        if reproduciendo:
            audio.resume()
        else:
            audio.pause()
        actualizar_botones()
        page.update()

    def repetir_paso(e):
        audio.seek(0)
        audio.play()
        
    def automatizar(e):

    # UI - Botones de control
    boton_automatico = ft.ElevatedButton(text="Automatico", on_click=automatizar)
    boton_anterior = ft.ElevatedButton(text="Anterior", on_click=anterior_paso)
    boton_siguiente = ft.ElevatedButton(text="Siguiente", on_click=siguiente_paso)
    boton_inicio = ft.ElevatedButton(text="Inicio", on_click=ir_a_inicio)
    boton_cierre = ft.ElevatedButton(text="Cierre", on_click=ir_a_cierre)
    boton_play_pausa = ft.ElevatedButton(text="Pausa", on_click=toggle_play_pausa) # Inicialmente "Pausa"
    boton_repetir = ft.ElevatedButton(text="Repetir", on_click=repetir_paso)
    

    # UI - Header guinda
    header = ft.Container(
        bgcolor=GUINDA,
        padding=20,
        content=ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[
                ft.Icon(ft.Icons.MUSEUM, color=BLANCO, size=40),
                ft.Text("MUSEO DE LA INFORMÁTICA - CETIS 50",
                        size=20, color=BLANCO, weight=ft.FontWeight.BOLD),
            ]
        )
    )

    # UI principal - Elementos que se actualizan
    titulo = ft.Text(ROUTES[0][1], size=36, weight=ft.FontWeight.BOLD, color=GUINDA, text_align=ft.TextAlign.CENTER)
    contador = ft.Text(f"1/{len(ROUTES)}", size=16, color=GUINDA, text_align=ft.TextAlign.CENTER)
    imagen = ft.Image(ROUTES[0][2], height=440, fit=ft.ImageFit.CONTAIN, gapless_playback=True, border_radius=12)

    instrucciones = ft.Container(
        bgcolor=ARENA,
        padding=10,
        border_radius=10,
        border=ft.border.all(2, GUINDA),
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=6,
            controls=[
                ft.Text("CONTROLES MAKEY MAKEY", size=18, weight=ft.FontWeight.BOLD, color=GUINDA),
                ft.Text(
                    "Makey Makey controla los modos de la tira LED:  Tocar la placa cambia el modo.",
                    size=13, color="#682A3A", text_align=ft.TextAlign.CENTER
                ),
                ft.DataTable(
                    columns=[
                        ft.DataColumn(ft.Text("Conexión Makey Makey")),
                        ft.DataColumn(ft.Text("Acción")),
                    ],
                    rows=[
                        ft.DataRow([
                            ft.DataCell(ft.Text("Tocar la placa")),
                            ft.DataCell(ft.Text("Cambiar Modo LED (Apagado -> Fijo -> Ráfaga)")),
                        ]),
                    ]
                )
            ]
        )
    )

    # Layout de la página
    page.add(
        header,
        ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                titulo,
                contador,
                imagen,
                instrucciones,
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[
                        boton_anterior,
                        boton_siguiente,
                    ]
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[
                        boton_inicio,
                        boton_cierre,
                        boton_play_pausa,
                        boton_repetir,
                    ]
                )
            ]
        )
    )

    # Funciones de actualización de la UI
    def actualizar_contenido():
        titulo.value = ROUTES[indice_actual][1]
        contador.value = f"{indice_actual + 1}/{len(ROUTES)}"
        imagen.src = ROUTES[indice_actual][2]
        audio.src = ROUTES[indice_actual][3]
        page.update()

    def actualizar_botones():
        boton_play_pausa.text = "Play" if not reproduciendo else "Pausa"

    # Key handler (desactivado por ahora, la Makey Makey es el principal input)
    def route_change(e):
        page.update()

    def view_pop(e):
        page.update()

    def keyboard_event(e: ft.KeyboardEvent):
        page.update()

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    page.on_keyboard_event = keyboard_event
    page.overlay.append(audio)
    page.focus(focus=True)  # Enable keyboard focus for the page
    page.update()

    # Lógica para leer datos del puerto serial (Makey Makey)
    if arduino:
        def read_serial():
            while True:
                if arduino.in_waiting > 0:
                    try:
                        data = arduino.readline().decode('utf-8').rstrip()
                        print(f"Datos recibidos de Arduino: {data}")

                        # Aquí va la lógica para interpretar los datos
                        # del Arduino y actualizar la interfaz de Flet.
                        # Por ejemplo, si recibes un "1" cambia al siguiente modo,
                        # si recibes un "0" vuelve al modo apagado, etc.

                        # Ejemplo (¡ADAPTAR SEGÚN TU CÓDIGO DE ARDUINO!):
                        if data == "1":
                            #Simula pulsar un botón para pasar al siguiente modo
                            pass
                        elif data == "0":
                            #Simula pulsar un botón para volver al modo apagado
                            pass
                        page.update()  # Actualiza la UI después de recibir datos
                    except UnicodeDecodeError:
                        print("Error al decodificar datos del puerto serial.")
                    except Exception as e:
                        print(f"Error al leer del puerto serial: {e}")
                time.sleep(0.1)  # Pausa para no consumir demasiados recursos

        import threading
        serial_thread = threading.Thread(target=read_serial, daemon=True)
        serial_thread.start()
    else:
        print("Puerto serial no configurado. La Makey Makey no funcionará.")

if __name__ == "__main__":
    ft.app(target=main)