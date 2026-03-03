import tkinter as tk
from tkinter import ttk
import time #IMPORTACION QUE MANEJA EL PROCESO DE CARGA

#FUNCIONES

# SIMULACION DE LA BARRA Y CARGA
def cargar_sistema():
    
    for i in range(101):
        barra['value'] = i # ACTUALIZA EL VALOR DE LA BARRA HASTA LLEGAR A 100
        ventana.update_idletasks() #ñ FUERZA A LA VENTANA A REDIBUJARSE
        time.sleep(0.01) #PAUSA PEQUEÑA PARA QUE EL MENU CARGUE
    
    # CUANDO SE TERMINA LA CARGA, SE ELIMINAN LAS FUNCIONES DE CARGA
    label_estado.destroy()
    barra.destroy()
    boton_inicio.destroy()
    
    # LLAMAMOS AL MENU PRINCIPAL
    mostrar_menu()

# LAS FUNCIONES PARA LOS BOTONES DEL MENU PRINCIPAL
def boton1():
    label_mensaje.config(text="hola")

def boton2():
    label_mensaje.config(text="buenas")

#CONSTRUCCIÓN DE LA INTERFAZ

def mostrar_menu():
    # DECLARAMOS LA ETIQUETA COMO GLOBAL PARA QUE LAS FUNCIONES DE TEXTO DE LOS BOTONES SE PUEDAN MODIFICAR
    global label_mensaje 
    
    # TITULO DEL MENU
    tk.Label(ventana, text=" MENÚ PRINCIPAL ", font=("Arial", 12, "bold")).pack(pady=10)
    
    # AL PULSAR EL BOTON 1 EJECUTA LA FUNCION
    tk.Button(ventana, text="Opción 1", width=20, command=boton1).pack(pady=5)
    
    # AL PULSAR EL BOTON 1 EJECUTA LA FUNCION
    tk.Button(ventana, text="Opción 2", width=20, command=boton2).pack(pady=5)
    
    # BOTON PARA SALIR DEL INTERFAZ
    tk.Button(ventana, text="Salir", width=20, command=ventana.quit).pack(pady=5)
    
    # ETIQUETA PARA PERMITIR QUE EL TEXTO APAREZCA DEBAJO DE LOS BOTONES
    label_mensaje = tk.Label(ventana, text="", font=("Arial", 10))
    label_mensaje.pack(pady=10)

#CONFIGURACIÓN DE LA VENTANA PRINCIPAL

ventana = tk.Tk()
ventana.title("MENU, Alberto, Mauricio y Mikel")
ventana.geometry("350x300") 

# ELEMENTOS INICIALES DE LA PANTALLA DE CARGA
label_estado = tk.Label(ventana, text="PRESIONA EL BOTÓN PARA CARGAR EL MENÚ")
label_estado.pack(pady=10)

# BARRA DE PROGRESO: EN MODO DETERMINATE PARA QUE TENGA UN INICIO Y UN FIN CLARO
barra = ttk.Progressbar(ventana, length=200, mode="determinate")
barra.pack(pady=10)

# BOTON QUE DA INICIO A LA CARGA 
boton_inicio = tk.Button(ventana, text="CARGAR", command=cargar_sistema)
boton_inicio.pack(pady=10)

# MANTIENE LA VENTANA ABIERTA
ventana.mainloop()

