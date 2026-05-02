import google.generativeai as genai
import os

# Configura tu API KEY (consíguela en Google AI Studio)
genai.configure(api_key="")

# Selecciona el modelo (Gemini 1.5 Flash es el más rápido)
model = genai.GenerativeModel('gemini-1.5-flash')

# ¡Hazme una pregunta!
response = model.generate_content("")

print(response.text)


        
        