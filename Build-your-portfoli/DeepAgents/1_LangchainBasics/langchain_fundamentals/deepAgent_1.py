from langchain_google_genai import ChatGoogleGenerativeAI   


Krishnachaya=ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite", 
                                    )
output = Krishnachaya.invoke("Who is Telangana's chief minister? and little about him in 100 words.")
print(output)



