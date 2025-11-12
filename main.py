from openai import AzureOpenAI
from dotenv import load_dotenv
import os, time

load_dotenv()

MAX_RETRIES = 3

wema_policy = AzureOpenAI(
    api_key=os.getenv("API_KEY"),
    api_version="2024-12-01-preview",
    azure_endpoint=os.getenv("AZURE_ENDPOINT")
)

if __name__=="__main__":

    with open("bank_policies.txt", "r") as file:
        document_text = file.read()

    user_input = input("Ask Your Question, Our AI Mandem Dey For You: ")
    prompt = f"""
    {user_input}
    <context>
    {document_text}
    </context>
    """
    for trial in range(MAX_RETRIES):
        try:
            print("Analyzing...")
            print("Thinking....")
            response = wema_policy.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system", 
                        "content": """
                        You are banking assistant.
                        Answer strictly based on <context>
                        Never use your knowledge, just check the document and respond based on it.
                        """
                    },
                    {"role": "user", "content": prompt}    
                ],
                temperature=0
            )
            
            print(response.choices[0].message.content)
            break
        except Exception as e:
            print(e)
            time.sleep(2)
            print("Retrying...")