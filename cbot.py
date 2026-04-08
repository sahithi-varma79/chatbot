from google import genai
import requests

# 1. SETUP - Notice the quotes around the API Key
API_KEY = "AIzaSyCUtlPpPze1LcCFE82irMMtDflmoEq0BCM"
client = genai.Client(api_key=API_KEY)

class SmartChatbot:
    def __init__(self):
        self.bot_name = "AssistantBot"

    def get_weather(self, city):
        """Fetches live weather from wttr.in"""
        try:
            response = requests.get(f"https://wttr.in/{city}?format=3")
            return response.text.strip() if response.status_code == 200 else "Weather unavailable."
        except:
            return "Could not connect to weather service."

    def get_joke(self):
        """Fetches a random joke from Official Joke API"""
        try:
            resp = requests.get("https://official-joke-api.appspot.com/random_joke")
            data = resp.json()
            return f"{data['setup']} ... {data['punchline']}"
        except:
            return "I'm out of jokes!"

    def get_ai_response(self, user_input):
        """Uses Gemini AI to generate a response"""
        try:
            # Using the Gemini 2.0 Flash model
            response = client.models.generate_content(
                model="gemini-2.0-flash", 
                contents=user_input
            )
            return response.text
        except Exception as e:
            return f"AI Error: {str(e)}"

    def process_logic(self, user_input):
        """Routes input to either an API or the AI"""
        clean_input = user_input.lower()

        if "weather" in clean_input:
            city = clean_input.split("in")[-1].strip() if "in" in clean_input else "London"
            return self.get_weather(city)

        elif "joke" in clean_input:
            return self.get_joke()

        else:
            # If it's not a joke or weather, ask the AI
            return self.get_ai_response(user_input)

# --- Main Program Loop ---
if __name__ == "__main__":
    bot = SmartChatbot()
    print(f"--- {bot.bot_name} Online ---")
    print("Commands: 'weather in [city]', 'tell me a joke', or just talk to the AI.")
    
    while True:
        try:
            user_msg = input("You: ")
            if user_msg.lower() in ["exit", "quit", "bye"]:
                print(f"{bot.bot_name}: Goodbye!")
                break
            
            answer = bot.process_logic(user_msg)
            print(f"{bot.bot_name}: {answer}")
        except KeyboardInterrupt:
            break
