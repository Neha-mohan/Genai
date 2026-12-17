import pymysql
from langchain_google_genai import ChatGoogleGenerativeAI
import os

connection_obj = pymysql.connect(
    user = 'root',
    password = 'root',
    host= 'localhost',
    port = 3306,
    database = 'gemini_chat'
)
print(connection_obj)

cursor_obj = connection_obj.cursor()
print(cursor_obj)

# cursor_obj.execute("create database gemini_chat")
# print("Database created")


# cursor_obj.execute("create table chat_history (id INT AUTO_INCREMENT PRIMARY KEY,prompt TEXT,response LONGTEXT)")
# print("Table created")

model = ChatGoogleGenerativeAI(
    api_key=os.environ["GEMINI_API_KEY"],
    model="gemini-3.5-flash-lite",
)

while True:
    prompt = input("\nEnter your prompt: ")
    if prompt.lower() == "exit":
        break
    response = model.invoke(prompt)
    answer = response.content[0]['text']

    print("\n Gemini Response :")
    print(answer)


    query = """INSERT INTO chat_history (prompt, response) VALUES (%s, %s)"""
    cursor_obj.execute(query, (prompt, answer))

    connection_obj.commit()
    print("\nData stored successfully!")


cursor_obj.close()
connection_obj.close()

print("MySQL connection closed!")