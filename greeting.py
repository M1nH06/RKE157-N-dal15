import tkinter as tk

root = tk.Tk() #akna loomine
root.title("Greeting") #paneb akna päisele kirja
root.geometry("500x300") #fikseerib avaneva akna suurust
root.grid_columnconfigure(0, weight=1) #paneb antud teksti akna ülaserva keskele

def say_hello():
    greeting_label.config(text="Hello, world!")

def greet_user():
    name = name_input.get()
    greeting_label.config(text=f"Hello, {name}!")

greeting_label = tk.Label(root, text="Nothing to see yet here") #kuvatav tekst aknal
greeting_label.grid(row=0, column=0) #kuvab teksti aknale

hello_button = tk.Button(root, text="Click me", command=say_hello) #lisab nupukese teksti alla, command annab käsu et kui nuppu vajutatakse, siis aken kuvab esialgse teksti asemel "Hello, world!"
hello_button.grid(row=1, column=0)

name_input = tk.Entry(root, width=30) #kasutaja sisestuse kasti loomine
name_input.grid(row=2, column=0, pady=10) #lisab sisestuse kasti nupu alla

greet_button = tk.Button(root, text="Greet me", command=greet_user)
greet_button.grid(row=3, column=0, pady=10)

root.mainloop()
