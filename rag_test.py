import pyttsx3

engine = pyttsx3.init()

voices = engine.getProperty('voices')

engine.setProperty('voice', voices[1].id)

engine.setProperty('rate', 170)

def talk(text):

    print("Nova:", text)

    engine.say(text)
    engine.runAndWait()

def search_knowledge(query):

    try:

        with open("knowledge.txt", "r") as file:

            data = file.readlines()

        for line in data:

            if query.lower() in line.lower():

                return line

        return "No relevant information found."

    except:

        return "Knowledge base not available."

talk("RAG assistant started")

while True:

    question = input("Ask: ")

    result = search_knowledge(question)

    talk(result)