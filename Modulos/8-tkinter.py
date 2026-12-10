import tkinter as tk

# 1. Criando a Janela
window = tk.Tk()
window.geometry("300x150")
window.title("Gerencia Frases")

# 2. Adiciona um frame
frame = tk.Frame(window)
frame.pack(padx=10, pady=10, fill="x", expand=True)

# 3. Adicionando um label
label = tk.Label(frame, text="Olá Mundo !")
label.pack(fill='x', expand=True)

# 4. Adicionando o input text pra alterar o label
frase_lab = tk.Label(frame, text="Frases")
frase_lab.pack(fill='x', expand=True)

frase_inp = tk.Entry(frame)
frase_inp.pack(fill="x", expand=True)

# 5. Adicionar o botão
# 6. Função para alterar o texto Alterar o texto do label
def click():
    label.config(text=frase_inp.get())
                 
# Executar o clique e chamar a função
button = tk.Button(frame, text="Enviar", command=click)
button.pack()

window.mainloop()
