import gradio as gr
import string
from collections import Counter

def converter_temperatura(temperatura, escala):
    if escala == "Celsius":
        return (temperatura * 9/5) + 32
    else:
        return (temperatura - 32) * 5/9

def analisar_texto(texto):
    texto_limpo = texto.translate(str.maketrans("","", string.punctuation))
    palavras = texto_limpo.split()
    num_palavras = len(palavras)
    num_caracteres = len(texto)

    frequencia = Counter(palavras)
    frequencia_html = "<br>".join([f"{palavra}: {contagem}" for palavra, contagem in frequencia.items()])

    return num_palavras, num_caracteres, frequencia_html

def criar_relatorio(temperatura, escala, condicao, texto):
    temperatura_convertida = converter_temperatura(temperatura, escala)
    num_palavras, num_caracteres, frequencia = analisar_texto(texto)

    relatorio = (
        f"**Relatório de Clíma**\n\n"
        f"Temperatura : {temperatura_convertida:.2f}{'F' if escala=='Celcius' else 'C'}\n"
        f"Condição: {condicao}\n"
        f"Descrição: {texto}\n\n"
        f"Numero de Palavras: {num_palavras}\n"
        f"Numero de Caracteres: {num_caracteres}\n"
        f"Frequencia de Palavras: {frequencia}\n"
         


    )
    return relatorio

iface = gr.Interface(
    fn=criar_relatorio,
    inputs=[
        gr.Number(label="Temperatura", precision=2),
        gr.Radio(choices=["Celcius", "Fahrenheit"], label="Converter de"),
        gr.Dropdown(
            choices=["Ensolarado","Nublado", "Chuvoso", "Frio", "Quente"],
            label="Condição do Clima"
        ),
        gr.Textbox(label="Descrição do dia", lines=4, placeholder="Descreva o dia")
    ],
    outputs=gr.Markdown(label="Relatório do clima"),
    title="Relatório de clima",
    description="Crie um relatório de clima com temperatura"
)

iface.launch()
