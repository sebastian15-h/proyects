"""
DROP TABLE IF EXISTS Hoteles;
DROP TABLE IF EXISTS Clientes;
DROP TABLE IF EXISTS Empleados;
DROP TABLE IF EXISTS Reservas;
"""

import tkinter as tk
from tkinter import ttk
import customtkinter as ctk



# Crear la ventana principal
root = ctk.CTk()
root.geometry('1000x1000')
root.title("hoteel Management")



# Crear el widget Notebook (pestañas)
notebook = ttk.Notebook(root)

# Crear los frames que irán dentro de las pestañas
tab1 = ttk.Frame(notebook)
tab2 = ttk.Frame(notebook)
tab3 = ttk.Frame(notebook)
tab4 = ttk.Frame(notebook)


# Añadir las pestañas al Notebook
notebook.add(tab1, text="Hoteles")
notebook.add(tab2, text="Clientes")
notebook.add(tab3, text="Empleados")
notebook.add(tab4, text="Temporadas")


# Empaquetar el Notebook para que se muestre en la ventana
notebook.pack(expand=True, fill="both")

# CONTENIDO DE LA PESTAÑA 1 (Hoteles)
# Título
titulo = tk.Label(tab1,
                  text="FORMULARIO DE HOTELES",
                  font=("Book Antiqua", 18, "bold"),
                  fg="black")
titulo.pack(pady=20)

# Frame para contener el formulario
form_frame = tk.Frame(tab1)
form_frame.pack(pady=20, anchor="w", padx=50)

# Fila 1: id_hotel
tk.Label(form_frame, text="Id_Hotel:", font=("Book Antiqua", 16,'bold')).grid(row=1, column=0, sticky="w", padx=(0, 10), pady=10)
Id_Hotel = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Id_Hotel.grid(row=1, column=1, sticky="w", pady=10)


# Fila 2: Nombre_hotel
tk.Label(form_frame, text="Nombre_Hotel:", font=("Book Antiqua", 16,'bold')).grid(row=2, column=0, sticky="w", padx=(0, 10), pady=10)
Nombre_Hotel = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Nombre_Hotel.grid(row=2, column=1, sticky="w", pady=10)


# Fila 3: Categoria
tk.Label(form_frame, text="Categoria:", font=("Book Antiqua", 16,'bold')).grid(row=3, column=0, sticky="w", padx=(0, 10), pady=10)
Categoria = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Categoria.grid(row=3, column=1, sticky="w", pady=10)


# Fila 4: Dirección
tk.Label(form_frame, text="Dirección:", font=("Book Antiqua", 16,'bold')).grid(row=4, column=0, sticky="w", padx=(0, 10), pady=10)
Dirección = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Dirección.grid(row=4, column=1, sticky="w", pady=10)


# Fila 5: Teléfono
tk.Label(form_frame, text="Teléfono:", font=("Book Antiqua", 16,'bold')).grid(row=5, column=0, sticky="w", padx=(0, 10), pady=10)
Teléfono = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Teléfono.grid(row=5, column=1, sticky="w", pady=10)


# Fila 6: Correo
tk.Label(form_frame, text="Correo:", font=("Book Antiqua", 16,'bold')).grid(row=6, column=0, sticky="w", padx=(0, 10), pady=10)
Correo = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Correo.grid(row=6, column=1, sticky="w", pady=10)


# Fila 7: Año_Inauguración
tk.Label(form_frame, text="Año_Inauguración:", font=("Book Antiqua", 16,'bold')).grid(row=7, column=0, sticky="w", padx=(0, 10), pady=10)
Año_Inauguración = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Año_Inauguración.grid(row=7, column=1, sticky="w", pady=10)


# Fila 8: Número_Total_Habitantes
tk.Label(form_frame, text="Número_Total_Habitantes:", font=("Book Antiqua", 16,'bold')).grid(row=8, column=0, sticky="w", padx=(0, 10), pady=10)
Número_Total_Habitantes = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Número_Total_Habitantes.grid(row=8, column=1, sticky="w", pady=10)


# Fila 9: Servicios_Disponibles
tk.Label(form_frame, text="Servicios_Disponibles:", font=("Book Antiqua", 16,'bold')).grid(row=9, column=0, sticky="w", padx=(0, 10), pady=10)
Servicios_Disponibles = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Servicios_Disponibles.grid(row=9, column=1, sticky="w", pady=10)


# Fila 10: Horarios_Check_In
tk.Label(form_frame, text="Horarios_Check_In:", font=("Book Antiqua", 16,'bold')).grid(row=10, column=0, sticky="w", padx=(0, 10), pady=10)
Horarios_Check_In = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Horarios_Check_In.grid(row=10, column=1, sticky="w", pady=10)


# Fila 11: Horarios_Check_Out
tk.Label(form_frame, text="Horarios_Check_Out:", font=("Book Antiqua", 16,'bold')).grid(row=11, column=0, sticky="w", padx=(0, 10), pady=10)
Horarios_Check_Out = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Horarios_Check_Out.grid(row=11, column=1, sticky="w", pady=10)


# Fila 12: Gerente_Responsable
tk.Label(form_frame, text="Gerente_Responsable:", font=("Book Antiqua", 16,'bold')).grid(row=12, column=0, sticky="w", padx=(0, 10), pady=10)
Gerente_Responsable = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Gerente_Responsable.grid(row=12, column=1, sticky="w", pady=10)


# Frame para botones
button_frame = tk.Frame(tab1)
button_frame.pack(pady=20)

# Botones de acción
btn_save = tk.Button(button_frame, text="Guardar", font=("Arial", 12), bg="#4CAF50", fg="white", width=10)
btn_save.pack(side=tk.LEFT, padx=5)

btn_update = tk.Button(button_frame, text="Actualizar", font=("Arial", 12), bg="#2196F3", fg="white", width=10)
btn_update.pack(side=tk.LEFT, padx=5)

btn_delete = tk.Button(button_frame, text="Eliminar", font=("Arial", 12), bg="#f44336", fg="white", width=10)
btn_delete.pack(side=tk.LEFT, padx=5)

btn_clear = tk.Button(button_frame, text="Limpiar", font=("Arial", 12), bg="#FF9800", fg="white", width=10)
btn_clear.pack(side=tk.LEFT, padx=5)



# CONTENIDO DE LA PESTAÑA 2 (CLIENTES)
titulo2 = tk.Label(tab2, text="GESTIÓN DE CLIENTES", font=("Book Antiqua", 18, "bold"), fg="black")
titulo2.pack(pady=20)

form_frame = tk.Frame(tab2)
form_frame.pack(pady=20, anchor="w", padx=50)


# Fila 1: Id_Cliente
tk.Label(form_frame, text="Id_Cliente:", font=("Book Antiqua", 16,'bold')).grid(row=1, column=0, sticky="w", padx=(0, 10), pady=10)
Id_Cliente = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Id_Cliente.grid(row=1, column=1, sticky="w", pady=10)


# Fila 2: Nombre
tk.Label(form_frame, text="Nombre:", font=("Book Antiqua", 16,'bold')).grid(row=2, column=0, sticky="w", padx=(0, 10), pady=10)
Nombre = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Nombre.grid(row=2, column=1, sticky="w", pady=10)


# Fila 3: Apellido
tk.Label(form_frame, text="Apellido:", font=("Book Antiqua", 16,'bold')).grid(row=3, column=0, sticky="w", padx=(0, 10), pady=10)
Apellido = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Apellido.grid(row=3, column=1, sticky="w", pady=10)


# Fila 4: Teléfono
tk.Label(form_frame, text="Teléfono:", font=("Book Antiqua", 16,'bold')).grid(row=4, column=0, sticky="w", padx=(0, 10), pady=10)
Teléfono = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Teléfono.grid(row=4, column=1, sticky="w", pady=10)


# Fila 5: Correo
tk.Label(form_frame, text="Correo:", font=("Book Antiqua", 16,'bold')).grid(row=5, column=0, sticky="w", padx=(0, 10), pady=10)
Correo = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Correo.grid(row=5, column=1, sticky="w", pady=10)


# Fila 6: Fecha_Registro
tk.Label(form_frame, text="Fecha_Registro:", font=("Book Antiqua", 16,'bold')).grid(row=6, column=0, sticky="w", padx=(0, 10), pady=10)
Fecha_Registro = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Fecha_Registro.grid(row=6, column=1, sticky="w", pady=10)


# Frame para botones
button_frame = tk.Frame(tab2)
button_frame.pack(pady=20)

# Botones de acción
btn_save = tk.Button(button_frame, text="Guardar", font=("Arial", 12), bg="#4CAF50", fg="white", width=10)
btn_save.pack(side=tk.LEFT, padx=5)

btn_update = tk.Button(button_frame, text="Actualizar", font=("Arial", 12), bg="#2196F3", fg="white", width=10)
btn_update.pack(side=tk.LEFT, padx=5)

btn_delete = tk.Button(button_frame, text="Eliminar", font=("Arial", 12), bg="#f44336", fg="white", width=10)
btn_delete.pack(side=tk.LEFT, padx=5)

btn_clear = tk.Button(button_frame, text="Limpiar", font=("Arial", 12), bg="#FF9800", fg="white", width=10)
btn_clear.pack(side=tk.LEFT, padx=5)


# CONTENIDO DE LA PESTAÑA 3 (EMPLEADOS)
titulo2 = tk.Label(tab3, text="GESTIÓN DE EMPLEADOS", font=("Book Antiqua", 18, "bold"), fg="black")
titulo2.pack(pady=20)

form_frame = tk.Frame(tab3)
form_frame.pack(pady=20, anchor="w", padx=50)


# Fila 1: Id_Empleado
tk.Label(form_frame, text="Id_Empleado:", font=("Book Antiqua", 16,'bold')).grid(row=1, column=0, sticky="w", padx=(0, 10), pady=10)
Id_Empleado = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Id_Empleado.grid(row=1, column=1, sticky="w", pady=10)


# Fila 2: Dni
tk.Label(form_frame, text="Dni:", font=("Book Antiqua", 16,'bold')).grid(row=2, column=0, sticky="w", padx=(0, 10), pady=10)
Dni = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Dni.grid(row=2, column=1, sticky="w", pady=10)


# Fila 3: Nombres
tk.Label(form_frame, text="Nombres:", font=("Book Antiqua", 16,'bold')).grid(row=3, column=0, sticky="w", padx=(0, 10), pady=10)
Nombres = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Nombres.grid(row=3, column=1, sticky="w", pady=10)


# Fila 4: Apellidos
tk.Label(form_frame, text="Apellidos:", font=("Book Antiqua", 16,'bold')).grid(row=4, column=0, sticky="w", padx=(0, 10), pady=10)
Apellidos = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Apellidos.grid(row=4, column=1, sticky="w", pady=10)


# Fila 5: Cargo
tk.Label(form_frame, text="Cargo:", font=("Book Antiqua", 16,'bold')).grid(row=5, column=0, sticky="w", padx=(0, 10), pady=10)
Cargo = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Cargo.grid(row=5, column=1, sticky="w", pady=10)


# Fila 6: Teléfono
tk.Label(form_frame, text="Teléfono:", font=("Book Antiqua", 16,'bold')).grid(row=6, column=0, sticky="w", padx=(0, 10), pady=10)
Teléfono = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Teléfono.grid(row=6, column=1, sticky="w", pady=10)


# Fila 7: Correo
tk.Label(form_frame, text="Correo:", font=("Book Antiqua", 16,'bold')).grid(row=7, column=0, sticky="w", padx=(0, 10), pady=10)
Correo = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Correo.grid(row=7, column=1, sticky="w", pady=10)


# Fila 8: Id_Hotel
tk.Label(form_frame, text=" Id_Hotel:", font=("Book Antiqua", 16,'bold')).grid(row=8, column=0, sticky="w", padx=(0, 10), pady=10)
Id_Hotel = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Id_Hotel.grid(row=8, column=1, sticky="w", pady=10)



# Frame para botones
button_frame = tk.Frame(tab3)
button_frame.pack(pady=20)

# Botones de acción
btn_save = tk.Button(button_frame, text="Guardar", font=("Arial", 12), bg="#4CAF50", fg="white", width=10)
btn_save.pack(side=tk.LEFT, padx=5)

btn_update = tk.Button(button_frame, text="Actualizar", font=("Arial", 12), bg="#2196F3", fg="white", width=10)
btn_update.pack(side=tk.LEFT, padx=5)

btn_delete = tk.Button(button_frame, text="Eliminar", font=("Arial", 12), bg="#f44336", fg="white", width=10)
btn_delete.pack(side=tk.LEFT, padx=5)

btn_clear = tk.Button(button_frame, text="Limpiar", font=("Arial", 12), bg="#FF9800", fg="white", width=10)
btn_clear.pack(side=tk.LEFT, padx=5)



# CONTENIDO DE LA PESTAÑA 4 (TEMPORADAS)
titulo2 = tk.Label(tab4, text="GESTIÓN DE TEMPORADAS", font=("Book Antiqua", 18, "bold"), fg="black")
titulo2.pack(pady=20)

form_frame = tk.Frame(tab4)
form_frame.pack(pady=20, anchor="w", padx=50)


# Fila 1: Id_Temporada
tk.Label(form_frame, text="Id_Temporada:", font=("Book Antiqua", 16,'bold')).grid(row=1, column=0, sticky="w", padx=(0, 10), pady=10)
Id_Temporada = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Id_Temporada.grid(row=1, column=1, sticky="w", pady=10)


# Fila 2: Nombre_Temporada
tk.Label(form_frame, text="Nombre_Temporada:", font=("Book Antiqua", 16,'bold')).grid(row=2, column=0, sticky="w", padx=(0, 10), pady=10)
Nombre_Temporada = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Nombre_Temporada.grid(row=2, column=1, sticky="w", pady=10)


# Fila 3: Fecha_Inicio
tk.Label(form_frame, text="Fecha_Inicio:", font=("Book Antiqua", 16,'bold')).grid(row=3, column=0, sticky="w", padx=(0, 10), pady=10)
Fecha_Inicio = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Fecha_Inicio.grid(row=3, column=1, sticky="w", pady=10)


# Fila 4: Fecha_Fin
tk.Label(form_frame, text="Fecha_Fin:", font=("Book Antiqua", 16,'bold')).grid(row=4, column=0, sticky="w", padx=(0, 10), pady=10)
Fecha_Fin = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Fecha_Fin.grid(row=4, column=1, sticky="w", pady=10)


# Fila 5: Factor_Multiplicador_Tarifa
tk.Label(form_frame, text="Factor_Multiplicador_Tarifa:", font=("Book Antiqua", 16,'bold')).grid(row=5, column=0, sticky="w", padx=(0, 10), pady=10)
Factor_Multiplicador_Tarifa = tk.Entry(form_frame, width=25, font=("Arial", 12), relief="solid", bd=1)
Factor_Multiplicador_Tarifa.grid(row=5, column=1, sticky="w", pady=10)



# Frame para botones
button_frame = tk.Frame(tab4)
button_frame.pack(pady=20)

# Botones de acción
btn_save = tk.Button(button_frame, text="Guardar", font=("Arial", 12), bg="#4CAF50", fg="white", width=10)
btn_save.pack(side=tk.LEFT, padx=5)

btn_update = tk.Button(button_frame, text="Actualizar", font=("Arial", 12), bg="#2196F3", fg="white", width=10)
btn_update.pack(side=tk.LEFT, padx=5)

btn_delete = tk.Button(button_frame, text="Eliminar", font=("Arial", 12), bg="#f44336", fg="white", width=10)
btn_delete.pack(side=tk.LEFT, padx=5)

btn_clear = tk.Button(button_frame, text="Limpiar", font=("Arial", 12), bg="#FF9800", fg="white", width=10)
btn_clear.pack(side=tk.LEFT, padx=5)









root.mainloop()