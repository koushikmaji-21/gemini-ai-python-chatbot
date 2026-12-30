from google import genai

# Initialize Gemini client
client = genai.Client()

print("🤖 Welcome to Gemini AI Chatbot!")
print("Type 'exit' to stop the chatbot.")

while True:

    # Take question from user
    question = input("\nYou: ")

    if question.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    # Get response from Gemini
    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=question
    )

    # Display AI response
    print("\nGemini:", interaction.output_text)