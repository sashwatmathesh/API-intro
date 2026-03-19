import requests
import json

def get_random_joke():
    """Fetch random joke from the official Joke API"""
    url = "https://official-joke-api.appspot.com/random_joke"
    responce = requests.get(url)

    if responce.status_code == 200:
        # One line print the JSON response:
        print(f"Full JSON Rsponse: {responce.json()}")

        joke_data = responce.json()
        return joke_data
    else:
        return "Falied to retrive joke"
    
def main():
    print("Welcome to th Ramdom Joke Generator!")

    while True:
        user_input = input("Press Enter to get a new joke, or type 'q'/'exit' to quit:").strip().lower()

        if user_input in ("q", "exit"):
            print("Goodbye!")
            break

        joke = get_random_joke()

        print(joke.get("setup", "No setup found."))
        print(joke.get("punchline", "No punchLine found"))

if __name__ == "__main__":
    main()