import tkinter as chopper

ventana = chopper.Tk()
ventana.title("Practica 02 - PA")
lbNombre = chopper.Label(text= "Nombre: ")
lbNombre.place(x=50, y=70)
txtNombre = chopper.Entry()
txtNombre.place(x=110, y=70)
btnAceptar = chopper.Button(ventana, text = "Aceptar")
btnAceptar.place(x=50, y=110)
btnCancelar = chopper.Button(ventana, text = "Cancelar")
btnCancelar.place(x=150, y=110)
ventana.geometry("350x350")
ventana.mainloop()
