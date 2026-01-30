import tkinter as tk
from tkinter import ttk
import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import random

# Parámetros de la simulación
p_infeccion = 0.1  # Probabilidad de propagar el rumor
p_recuperacion = 0.2  # Probabilidad de dejar de propagar el rumor

# Crear la red
G = nx.erdos_renyi_graph(200, 0.08)  # Red aleatoria con 150 nodos
estado = {n: "S" for n in G.nodes}  # "S" = susceptible, "I" = infectado, "R" = recuperado

# Infectar a algunos nodos iniciales
infectados_iniciales = random.sample(list(G.nodes), 5)
for n in infectados_iniciales:
    estado[n] = "I"

# Función para actualizar la propagación del rumor
def propagar_rumor():
    global estado
    nuevo_estado = estado.copy()
    
    for nodo in G.nodes:
        if estado[nodo] == "I":
            # Intentar infectar vecinos
            for vecino in G.neighbors(nodo):
                if estado[vecino] == "S" and random.random() < p_infeccion:
                    nuevo_estado[vecino] = "I"
            # Intentar recuperarse
            if random.random() < p_recuperacion:
                nuevo_estado[nodo] = "R"

    estado = nuevo_estado
    actualizar_grafico()

# Función para actualizar la visualización
def actualizar_grafico():
    colores = {"S": "blue", "I": "blue", "R": "red"}
    node_colors = [colores[estado[n]] for n in G.nodes]
    
    ax.clear()
    nx.draw(G, pos, node_color=node_colors, with_labels=False, node_size=50, ax=ax)
    canvas.draw()

# Crear interfaz gráfica con Tkinter
root = tk.Tk()
root.title("Simulación de Propagación de Rumor")

# Crear figura de Matplotlib dentro de Tkinter
fig, ax = plt.subplots(figsize=(7, 7))
pos = nx.spring_layout(G)  # Posiciones de los nodos
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack()

# Botón para propagar el rumor
btn_propagar = ttk.Button(root, text="Propagar Rumor", command=propagar_rumor)
btn_propagar.pack()

# Mostrar gráfico inicial
actualizar_grafico()

# Iniciar la interfaz
root.mainloop()
