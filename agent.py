from tools import company_chatbot, poster_generator


def run_agent(user_input):
    user_input_lower = user_input.lower()

    print("User Input:", user_input)

    # 🔥 RULE-BASED DECISION (VERY RELIABLE)
    if any(word in user_input_lower for word in [
        "poster", "offer", "discount", "sale", "campaign", "festival"
    ]):
        print("Using Poster Tool ✅")
        result, image = poster_generator(user_input)
        return result, image

    else:
        print("Using Chatbot Tool ✅")
        result = company_chatbot(user_input)
        return result, None