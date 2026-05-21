import os
import json
from dotenv import load_dotenv
from google import genai
from google_tasks_handler import create_task

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)
MODEL_ID = "gemini-2.5-flash"

def process_text_to_task(text):
    prompt = f"""
    Converta o seguinte texto em um objeto JSON com os campos 'title' (título curto da tarefa) e 'notes' (descrição detalhada).
    Responda apenas com o JSON, sem formatação adicional, sem marcação de código.
    Texto: {text}
    """

    try:
        response = client.models.generate_content(
            model=MODEL_ID,
            contents=prompt,
            config={'response_mime_type': 'application/json'}
        )
        data = json.loads(response.text)
        return data
    except Exception as e:
        print(f"Erro Gemini: {e}")
        return None

def run_test():
    texto_de_teste = "Preciso marcar uma reunião com o coordenador do curso amanhã às 14h para falar sobre o estágio."

    print("Analisando com Gemini...")
    dados_tarefa = process_text_to_task(texto_de_teste)

    if dados_tarefa:
        print(f"Tarefa: {dados_tarefa['title']}")
        print("Enviando para o Google Tasks...")

        try:
            create_task(
                title=dados_tarefa['title'],
                notes=dados_tarefa['notes']
            )
            print("Sucesso: https://tasks.google.com/")
        except Exception as e:
            print(f"Erro Tasks: {e}")

if __name__ == "__main__":
    if not GEMINI_API_KEY:
        print("Erro: GEMINI_API_KEY nao encontrada")
    else:
        run_test()