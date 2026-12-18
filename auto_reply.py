import requests
import pyjokes
import wikipedia

def get_weather(city):
    api_key = " https://openweathermap.org/price.  https://openweathermap.org/faq"  # OpenWeatherMap se free API key lo
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    data = response.json()

    if data["cod"] != "404":
        main = data["main"]
        temp = main["temp"]
        weather = data["weather"][0]["description"]
        return f"🌤 The temperature in {city} is {temp}°C with {weather}."
    else:
        return "City not found!"

def chatbot_reply(user_input):
    user_input = user_input.lower()

    if "hello" in user_input:
        return "Hello! How can I help you today?"
    elif "how are you" in user_input:
        return "I am doing great! Thanks for asking. 😊"
    elif "joke" in user_input:
        return pyjokes.get_joke()
    elif "weather" in user_input:
        city = user_input.replace("weather", "").strip()
        if city == "":
            return "Please tell me the city name. (Example: weather Mumbai)"
        return get_weather(city)
    elif "who is" in user_input:
        try:
            person = user_input.replace("who is", "").strip()
            summary = wikipedia.summary(person, sentences=2)
            return summary
        except:
            return "Sorry, I couldn't find information on that."
    elif "bye" in user_input:
        return "Goodbye! Take care! 👋"
    else:
        return "Hmm... I am still learning. Can you try asking something else?"

# Chatbot loop
print("🤖 Advanced Auto Reply Chatbot (type 'bye' to exit)\n")

while True:
    user = input("You: ")
    reply = chatbot_reply(user)
    print("Bot:", reply)

    if "bye" in user.lower():
        break