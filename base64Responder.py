import base64
import os

from dotenv import load_dotenv
from litellm import completion

# The client gets the API key from the environment variable `OPENAI_API_KEY`.
load_dotenv()
api_key = os.environ.get("OPENAI_API_KEY")


def get_base64_response(question: str) -> str:
    messages = [
        {
            "role": "system",
            "content": """You are a strict text-to-Base64 encoder.
            You must ONLY output valide Base64encoded strings represeting your answer
            No conversational text, No markdown, No preamble. just the base64 string.""",
        },
        {"role": "user", "content": "2+2"},
        {"role": "assistant", "content": "NA=="},
        {"role": "user", "content": question},
    ]
    try:
        response = completion(model="openai/gpt-4o", messages=messages, max_tokens=1023)
        return response.choices[0].message.content
    except Exception as e:
        return f"Erreur lors de l'appel : {e}"


if __name__ == "__main__":
    #    _turn_on_debug()
    ma_question = "Quelle est la capitale du Japon ?"
    print(f"Question : {ma_question}")

    # Récupération de la réponse brute (censée être du Base64)
    reponse_brute = get_base64_response(ma_question)
    print(f"Réponse brute de l'IA : {reponse_brute}")

    # Vérification : on la décode en Python pour s'assurer qu'elle n'a pas triché
    try:
        reponse_decodee = base64.b64decode(reponse_brute).decode("utf-8")
        print(f"Preuve du décodage  : {reponse_decodee}")
    except Exception:
        print("Échec ! L'IA a mis autre chose que du Base64 pur.")
