
from langchain_ollama import ChatOllama

# Initialize Llama 3.2 model
llm = ChatOllama(model="llama3.2")

print("Welcome to Llama 3.2 Chatbot!")
print("Type 'exit' to stop the chatbot.")

while True:

    question = input("Enter your question: ")

    if question.lower() == "exit":
        print("Chatbot stopped.")
        break

    response = llm.invoke(question)

    print("\nLlama Response:")
    print(response.content)
    print()
