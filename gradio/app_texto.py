import gradio as gr

def reverter_texto(texto):
    texto_revertido = texto[::-1]
    return texto_revertido, len(texto_revertido)

#print(reverter_texto("Olá Mundo!!"))
iface = gr.Interface(
    fn=reverter_texto,
    inputs="text",
    outputs=["text","number"],
    title="Reversor de textos",
    description="Insira um texto para revertê-lo e contar os caracteres do mesmo"
)

iface.launch()
