from dotenv import load_dotenv

load_dotenv()  # take environment variables from .env.

import os
import pathlib
import textwrap

import google.generativeai as genai

from IPython.display import display
from IPython.display import Markdown


def to_markdown(text):
    text = text.replace('•', '  *')
    return Markdown(textwrap.indent(text, '> ', predicate=lambda _: True))

os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

## Function to load OpenAI model and get response

def get_gemini_response(question):
    model = genai.GenerativeModel('gemini-pro')
    response = model.generate_content(question)
    return response.text

# This would be the part where user inputs a question and gets a response
if __name__ == "__main__":
    input_question = input("Enter your question: ")
    response = get_gemini_response(input_question)
    print("The Response is:")
    print(response)
