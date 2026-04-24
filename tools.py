from generator import generate_image


# 🔹 Tool 1: RAG Chatbot (simple version)
def company_chatbot(query):
    return f"📊 Company Info: {query} -> This company provides AI-based solutions and services."


# 🔹 Tool 2: Poster Generator
def poster_generator(query):
    text = f"🔥 Special Offer 🔥\n{query}"
    image = generate_image(text)

    return f"Poster Created!", image