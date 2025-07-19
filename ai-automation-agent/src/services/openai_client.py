"""
Módulo para interactuar con la API de OpenAI.

Este módulo proporciona funciones para comunicarse con OpenAI GPT
y obtener respuestas a prompts de texto.
"""

import openai
from openai import OpenAI
from utils.config import validate_api_key


def ask_gpt(prompt):
    """
    Envía un prompt a GPT y retorna la respuesta.

    Args:
        prompt (str): El texto del prompt a enviar a GPT

    Returns:
        str: La respuesta de GPT, o None si hay un error
    """
    try:
        api_key = validate_api_key()
        client = OpenAI(api_key=api_key)

        response = client.chat.completions.create(
            model="gpt-3.5-turbo", messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content
    except ValueError as e:
        print(f"Error de configuración: {e}")
        return None
    except (openai.APIError, openai.APIConnectionError, openai.RateLimitError) as e:
        print(f"Error al comunicarse con OpenAI: {e}")
        return None
