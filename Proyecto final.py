# from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox
from tkinter import scrolledtext


grave = ["baja", "media", "alta", "critica"]
prioridad = ["baja", "media", "alta", "urgente"]
maquina = ["produccion", "corte", "embalaje"]

historial_folios = []
historial_fechas = []
historial_responsables = []
historial_maquinas = []
historial_gravedades = []
historial_estados = []

folio = 0

BG = "#1e1e2e"
BG_PANEL = "#262637"
BG_FIELD = "#33334a"
FG = "#e9e9f2"
FG_MUTED = "#9a9ab0"
ACCENT = "#7c8cff"
ACCENT_DARK = "#5865c9"
DANGER = "#e05263"
DANGER_DARK = "#c23e50"
OK_COLOR = "#3ddc97"
OK_DARK = "#2bb87f"
INFO_COLOR = "#4c9eeb"
INFO_DARK = "#3a86d1"
WARN_COLOR = "#f4a259"
WARN_DARK = "#d98a3e"
PURPLE_COLOR = "#8e7cc3"
PURPLE_DARK = "#7566a8"
NEUTRAL = "#3a3a4d"
NEUTRAL_DARK = "#4a4a63"

FONT_TITULO = ("Helvetica Neue", 20, "bold")
FONT_BOTON = ("Helvetica Neue", 12)
FONT_TEXTO = ("Menlo", 11)


def log(mensaje):
    """Reemplaza los print() del programa original, mostrando el texto en el area de salida."""
    salida_texto.configure(state="normal")
    salida_texto.insert(tk.END, str(mensaje) + "\n")
    salida_texto.see(tk.END)
    salida_texto.configure(state="disabled")


def configurar_estilos():
    style = ttk.Style()
    try:
        style.theme_use("clam")
    except tk.TclError:
        pass

    style.configure("App.TFrame", background=BG)
    style.configure("Panel.TFrame", background=BG_PANEL)
    style.configure("Dialog.TFrame", background=BG_PANEL)

    style.configure("App.TLabel", background=BG, foreground=FG, font=FONT_BOTON)
    style.configure("Titulo.TLabel", background=BG, foreground=FG, font=FONT_TITULO)
    style.configure("Subtitulo.TLabel", background=BG, foreground=FG_MUTED, font=("Helvetica Neue", 11))
    style.configure("Aviso.TLabel", background=BG, foreground=WARN_COLOR, font=("Helvetica Neue", 10))
    style.configure("Dialog.TLabel", background=BG_PANEL, foreground=FG, font=FONT_BOTON)
    style.configure("DialogTitulo.TLabel", background=BG_PANEL, foreground=FG, font=("Helvetica Neue", 13, "bold"))
    style.configure("PanelTitulo.TLabel", background=BG_PANEL, foreground=FG, font=("Helvetica Neue", 12, "bold"))

    style.configure("TEntry", fieldbackground=BG_FIELD, foreground=FG, insertcolor=FG, bordercolor=NEUTRAL_DARK, lightcolor=BG_FIELD, darkcolor=BG_FIELD)
    style.configure("TCombobox", fieldbackground=BG_FIELD, background=BG_FIELD, foreground=FG, arrowcolor=FG)
    style.map("TCombobox", fieldbackground=[("readonly", BG_FIELD)], foreground=[("readonly", FG)])

    def estilo_boton(nombre, color, color_activo):
        style.configure(nombre, background=color, foreground="white", font=FONT_BOTON,
                         padding=(14, 10), borderwidth=0, relief="flat")
        style.map(nombre, background=[("active", color_activo), ("pressed", color_activo)],
                   foreground=[("disabled", FG_MUTED)])

    estilo_boton("Accent.TButton", ACCENT, ACCENT_DARK)
    estilo_boton("Info.TButton", INFO_COLOR, INFO_DARK)
    estilo_boton("Warn.TButton", WARN_COLOR, WARN_DARK)
    estilo_boton("Purple.TButton", PURPLE_COLOR, PURPLE_DARK)
    estilo_boton("Success.TButton", OK_COLOR, OK_DARK)
    estilo_boton("Danger.TButton", DANGER, DANGER_DARK)
    estilo_boton("Neutral.TButton", NEUTRAL, NEUTRAL_DARK)



def _centrar_y_enfocar(ventana, widget_foco):
    ventana.update_idletasks()
    ancho = ventana.winfo_reqwidth()
    alto = ventana.winfo_reqheight()
    x = root.winfo_x() + (root.winfo_width() // 2) - (ancho // 2)
    y = root.winfo_y() + (root.winfo_height() // 2) - (alto // 2)
    ventana.geometry(f"{ancho}x{alto}+{max(x,0)}+{max(y,0)}")
    ventana.lift()
    ventana.attributes("-topmost", True)
    ventana.after(60, lambda: ventana.attributes("-topmost", False))
    ventana.after(120, lambda: (widget_foco.focus_force(), widget_foco.selection_range(0, tk.END) if hasattr(widget_foco, "selection_range") else None))


def pedir_texto(titulo, mensaje):
    resultado = {"valor": None}
    ventana = tk.Toplevel(root)
    ventana.title(titulo)
    ventana.configure(bg=BG_PANEL)
    ventana.resizable(False, False)
    ventana.transient(root)
    ventana.grab_set()

    contenedor = ttk.Frame(ventana, style="Dialog.TFrame", padding=18)
    contenedor.pack(fill="both", expand=True)

    ttk.Label(contenedor, text=titulo, style="DialogTitulo.TLabel").pack(anchor="w", pady=(0, 6))
    ttk.Label(contenedor, text=mensaje, style="Dialog.TLabel", wraplength=320, justify="left").pack(anchor="w", pady=(0, 10))

    entrada = ttk.Entry(contenedor, width=34, font=FONT_BOTON)
    entrada.pack(pady=(0, 14), ipady=4)

    def confirmar(event=None):
        resultado["valor"] = entrada.get()
        ventana.destroy()

    def cancelar():
        ventana.destroy()

    entrada.bind("<Return>", confirmar)

    frame_btns = ttk.Frame(contenedor, style="Dialog.TFrame")
    frame_btns.pack()
    ttk.Button(frame_btns, text="Aceptar", command=confirmar, style="Accent.TButton").grid(row=0, column=0, padx=6)
    ttk.Button(frame_btns, text="Cancelar", command=cancelar, style="Neutral.TButton").grid(row=0, column=1, padx=6)

    _centrar_y_enfocar(ventana, entrada)
    ventana.wait_window()
    return resultado["valor"]


def pedir_entero(titulo, mensaje):
    valor = pedir_texto(titulo, mensaje)
    if valor is None or valor.strip() == "":
        return None
    try:
        return int(valor)
    except ValueError:
        return None


def pedir_opcion(titulo, mensaje, opciones):
    resultado = {"valor": None}
    ventana = tk.Toplevel(root)
    ventana.title(titulo)
    ventana.configure(bg=BG_PANEL)
    ventana.resizable(False, False)
    ventana.transient(root)
    ventana.grab_set()

    contenedor = ttk.Frame(ventana, style="Dialog.TFrame", padding=18)
    contenedor.pack(fill="both", expand=True)

    ttk.Label(contenedor, text=titulo, style="DialogTitulo.TLabel").pack(anchor="w", pady=(0, 6))
    ttk.Label(contenedor, text=mensaje, style="Dialog.TLabel", wraplength=320, justify="left").pack(anchor="w", pady=(0, 10))

    combo = ttk.Combobox(contenedor, values=opciones, state="readonly", width=32, font=FONT_BOTON)
    combo.current(0)
    combo.pack(pady=(0, 14), ipady=3)

    def confirmar():
        resultado["valor"] = combo.current()
        ventana.destroy()

    def cancelar():
        ventana.destroy()

    frame_btns = ttk.Frame(contenedor, style="Dialog.TFrame")
    frame_btns.pack()
    ttk.Button(frame_btns, text="Aceptar", command=confirmar, style="Accent.TButton").grid(row=0, column=0, padx=6)
    ttk.Button(frame_btns, text="Cancelar", command=cancelar, style="Neutral.TButton").grid(row=0, column=1, padx=6)

    _centrar_y_enfocar(ventana, combo)
    ventana.wait_window()
    return resultado["valor"]


def reportar_fallo(folio):
    try:
        folio += 1
        fecha = datetime.now().date().strftime("%d/%m/%Y")
        log(fecha)
        log("====================================================================================")

        responsable = pedir_texto("Reportar fallo", "Quien genera el reporte?:")
        if responsable is None or responsable.strip() == "":
            raise ValueError

        log("====================================================================================")
        log("numeros de identificacion de maquinas\n0.-produccion\n1.-corte\n2.-embalaje")
        log("====================================================================================")

        opciones_maquina = [f"{i}.- {m}" for i, m in enumerate(maquina)]
        identificacion = pedir_opcion("Reportar fallo", "Que maquina presenta problema?:", opciones_maquina)
        if identificacion is None:
            raise ValueError

        log("====================================================================================")
        maquina_afectada = maquina[identificacion]

        opciones_gravedad = [f"{i}.- {p}" for i, p in enumerate(prioridad)]
        identificar = pedir_opcion("Reportar fallo", "Que tan grave es el dano? (0 = bajo, 3 = critico):", opciones_gravedad)
        if identificar is None:
            raise ValueError

        log("===================================================================================")

        gravedad = prioridad[identificar]
        historial_folios.append(folio)
        historial_fechas.append(fecha)
        historial_responsables.append(responsable)
        historial_maquinas.append(maquina_afectada)
        historial_gravedades.append(gravedad)
        historial_estados.append("pendiente")
        log(f"Reporte creado con éxito. Folio: {folio}, Máquina: {maquina_afectada}, Prioridad: {gravedad}")
        messagebox.showinfo("Reporte creado", f"Folio: {folio}\nMáquina: {maquina_afectada}\nPrioridad: {gravedad}")
    except ValueError:
        log("Ingrese un valor valido")
        messagebox.showerror("Error", "Ingrese un valor valido")
    return folio


def guardar_reporte(folio, fecha, responsable, maquina_afectada, gravedad):
    try:
        archivo = open("Folio guardado.txt", "a", encoding="utf-8")
        archivo.write(f"Folio: {folio}, Fecha: {fecha}, Responsable: {responsable}, Máquina: {maquina_afectada}, Prioridad: {gravedad}\n")
        archivo.close()
        log("==========================================================")
        log(".           REPORTE GUARDADO CON EXITO.    .")
        log("==========================================================")
    except Exception:
        log("Error al guardar el reporte. Verifique que el archivo no este en uso y que tenga permisos de escritura.")
        messagebox.showerror("Error", "Error al guardar el reporte. Verifique que el archivo no este en uso y que tenga permisos de escritura.")


def cargar_reporte():
    try:
        archivo = open("Folio guardado.txt", "r", encoding="utf-8")
        historial_folios == archivo.read().splitlines()
        historial_fechas == archivo.read().splitlines()
        historial_responsables == archivo.read().splitlines()
        historial_maquinas == archivo.read().splitlines()
        historial_gravedades == archivo.read().splitlines()
        historial_estados == archivo.read().splitlines()
        log("==========================================================")
        archivo.close()
    except FileNotFoundError:
        for i in range(len(guardar_reporte)):
            log(f"Folio: {historial_folios[i]} | Fecha: {historial_fechas[i]} | Responsable: {historial_responsables[i]} | Máquina: {historial_maquinas[i]} | Prioridad: {historial_gravedades[i]} | Estado: {historial_estados[i]}")
        log("No se encontro el archivo de reprte guardado.")


def ver_historial():
    if len(historial_folios) == 0:
        log("No hay reportes registrados")
    log("==========================================")
    rango = {"urgente": 0, "alta": 1, "media": 2, "baja": 3}
    indices_ordenados = sorted(range(len(historial_folios)), key=lambda i: rango[historial_gravedades[i]])
    for i in indices_ordenados:
        log(f"Folio: {historial_folios[i]} | Fecha: {historial_fechas[i]} | Responsable: {historial_responsables[i]} | Máquina: {historial_maquinas[i]} | Prioridad: {historial_gravedades[i]} | Estado: {historial_estados[i]}")
    log("=========================================")


def actualizar_estatus():
    folio_buscar = pedir_entero("Actualizar estatus", "Ingrese Folio a actualizar:")
    if folio_buscar is None:
        log("Ingrese un valor valido")
        return

    if folio_buscar in historial_folios:
        idx = historial_folios.index(folio_buscar)
        log(f"Estado actual: {historial_estados[idx]}")
        log("1. pendiente\n2. En proceso\n3. Finalizado")
        nuevo = pedir_entero("Actualizar estatus", "Seleccione el nuevo estado (1, 2 o 3):")
        if nuevo is None:
            log("Opcion invalida: debe ingresar un numero")
            return

        estados_validos = {1: "pendiente", 2: "En proceso", 3: "Finalizado"}
        if nuevo in estados_validos:
            historial_estados[idx] = estados_validos[nuevo]
            log("Estado actualizado")
        else:
            log("Opcion invalida.")
    else:
        log("Folio no encontrado.")


# ==========================================================
# INTERFAZ GRAFICA (Tkinter) - capa de interfaz unicamente
# ==========================================================

def accion_reportar_fallo():
    global folio
    folio = reportar_fallo(folio)


def accion_ver_historial():
    try:
        ver_historial()
    except Exception as e:
        messagebox.showerror("Error", f"Ocurrio un error al mostrar el historial: {e}")


def accion_actualizar_estatus():
    try:
        actualizar_estatus()
    except Exception as e:
        messagebox.showerror("Error", f"Ocurrio un error al actualizar el estatus: {e}")


def accion_cargar_reporte():
    try:
        cargar_reporte()
    except Exception as e:
        log(f"Error al cargar el reporte: {e}")
        messagebox.showerror("Error", f"Error al cargar el reporte: {e}")


def accion_guardar_reporte():
    try:
        guardar_reporte(
            folio,
            historial_fechas[-1],
            historial_responsables[-1],
            historial_maquinas[-1],
            historial_gravedades[-1],
        )
    except IndexError:
        log("No hay reportes generados para guardar.")
        messagebox.showerror("Error", "No hay reportes generados para guardar.")


def accion_salir():
    log("=========================================================")
    log("Saliendo del sistema")
    root.after(500, root.destroy)


root = tk.Tk()
root.title("Sistema de Reporte de Fallos")
root.geometry("900x600")
root.configure(bg=BG)
root.minsize(780, 520)

configurar_estilos()

header = ttk.Frame(root, style="App.TFrame")
header.pack(fill="x", padx=24, pady=(20, 10))

ttk.Label(header, text="🛠  Sistema de Reporte de Fallos", style="Titulo.TLabel").pack(anchor="w")
ttk.Label(header, text="Planta: produccion · corte · embalaje", style="Subtitulo.TLabel").pack(anchor="w", pady=(2, 0))

cuerpo = ttk.Frame(root, style="App.TFrame")
cuerpo.pack(fill="both", expand=True, padx=24, pady=10)
cuerpo.columnconfigure(0, weight=0)
cuerpo.columnconfigure(1, weight=1)
cuerpo.rowconfigure(0, weight=1)

panel_botones = ttk.Frame(cuerpo, style="App.TFrame")
panel_botones.grid(row=0, column=0, sticky="n", padx=(0, 20))

botones_info = [
    ("📋  Reportar fallo", accion_reportar_fallo, "Accent.TButton"),
    ("📊  Ver historial de fallos", accion_ver_historial, "Info.TButton"),
    ("🔧  Actualizar status", accion_actualizar_estatus, "Warn.TButton"),
    ("📂  Historial guardado", accion_cargar_reporte, "Purple.TButton"),
    ("💾  Guardar reporte", accion_guardar_reporte, "Success.TButton"),
    ("🚪  Salir", accion_salir, "Danger.TButton"),
]

for texto, comando, estilo in botones_info:
    ttk.Button(panel_botones, text=texto, command=comando, style=estilo, width=26).pack(pady=6, fill="x")

ttk.Label(
    panel_botones,
    text="⚠️  Recuerda GUARDAR antes de salir,\nde lo contrario el reporte se perdera.",
    style="Aviso.TLabel", wraplength=230, justify="left",
).pack(pady=(14, 0), anchor="w")

panel_salida = ttk.Frame(cuerpo, style="Panel.TFrame")
panel_salida.grid(row=0, column=1, sticky="nsew")
panel_salida.rowconfigure(1, weight=1)
panel_salida.columnconfigure(0, weight=1)

ttk.Label(panel_salida, text="Salida del sistema", style="PanelTitulo.TLabel").grid(row=0, column=0, sticky="w", padx=14, pady=(12, 4))

salida_texto = scrolledtext.ScrolledText(
    panel_salida, font=FONT_TEXTO, bg="#15151f", fg="#c9d1d9",
    insertbackground=FG, relief="flat", state="disabled", wrap="word",
)
salida_texto.grid(row=1, column=0, sticky="nsew", padx=14, pady=(0, 14))

log("Bienvenido. Selecciona una opcion del menu para comenzar.")


def _forzar_render_inicial():

    root.update_idletasks()
    x, y = root.winfo_x(), root.winfo_y()
    w, h = root.winfo_width(), root.winfo_height()
    root.geometry(f"{w}x{h+1}+{x}+{y}")
    root.after(60, lambda: root.geometry(f"{w}x{h}+{x}+{y}"))


root.after(150, _forzar_render_inicial)

root.mainloop()
