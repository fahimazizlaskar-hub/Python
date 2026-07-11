from google import genai
from duckduckgo_search import DDGS

# ==========================
# Replace with your NEW API key
# ==========================
API_KEY = "PASTE_YOUR_NEW_API_KEY_HERE"

client = genai.Client(api_key=API_KEY)

print("=" * 60)
print("🤖 AI WEB CHATBOT")
print("Type 'bye' to exit.")
print("=" * 60)

while True:

    question = input("\nYou: ")

    if question.lower() == "bye":
        print("\nBot: Goodbye!")
        break

    try:
        print("\n🔍 Searching the web...")

        results = []

        with DDGS() as ddgs:
            for r in ddgs.text(question, max_results=5):
                results.append(r)

        if not results:
            prompt = question

        else:

            web_data = ""

            for item in results:

                web_data += f"""
Title: {item['title']}
Link: {item['href']}
Summary: {item['body']}

"""

            prompt = f"""
You are an AI assistant.

Answer the user's question using the web search results below.

Question:
{question}

Web Search Results:
{web_data}

Give a clear, short, and accurate answer.
"""

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        print("\n🤖 Bot:\n")
        print(response.text)

    except Exception as e:
        print("\nError:", e)