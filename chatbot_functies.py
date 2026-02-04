import cohere

API_key = "Hr9lzCF8KOCbKbQuWQOwwq6mluFul8Bb03pN58Kj"

co = cohere.Client(API_key)

def chatbot_response(prompt):
    '''deze functie neemt een prompt als input en stuurt de prompt naar de cohere API en geeft de LLM response terug'''
    response = co.chat(message=prompt)
    return response.text
