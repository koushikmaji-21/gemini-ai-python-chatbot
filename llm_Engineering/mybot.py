from google import genai


client = genai.Client()

print("🤖 Welcome to  Koushik's Chatbot!")
print("Type 'exit' to stop the chatbot.")

while True:

     
    question = input("\nYou: ")

    if question.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    
    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=question
    )

    
    print("\nKoushik's Chatbot:", interaction.output_text)