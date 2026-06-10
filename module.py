"""Pop Star Vibe Quiz"""

artist_score = {
    "Taylor Swift": 0,
    "Olivia Rodrigo": 0,
    "Billie Eilish": 0,
    "Charli XCX": 0,
    "Beyonce": 0,
    "Harry Styles": 0
}
artists = [
    "Taylor Swift",
    "Olivia Rodrigo",
    "Billie Eilish",
    "Charli XCX",
    "Beyonce",
    "Harry Styles"
]

questions = [
    {
        "question": "What is your favorite color?",
        "options": [
            "Purple",
            "Red",
            "Blue",
            "Pink",
            "Green",
            "Yellow"
        ]
    },
    {
        "question": "Which of these is your dream vacation destination?",
        "options": [
            "London",
            "Paris",
            "Ibiza",
            "French Polynesia",
            "Hawaii",
            "Montenegro"
        ]
    },
    {
        "question": "What is your ideal Saturday night?",
        "options": [
            "Staying in and organizing",
            "Pizza and a glass of wine in bed",
            "Dressing up and girls night out",
            "Staying in and playing card games with friends",
            "Building Legos",
            "Takeout and family time"
        ]
    },
    {
        "question": "Which of these foods would you pick?",
        "options": [
            "Tacos",
            "In-N-Out Burger",
            "Chicken Tenders",
            "Fried Chicken Sandwich",
            "Sushi",
            "Ramen"
        ]
    },
    {
        "question": "Which Disney princess is your favorite?",
        "options": [
            "Rapunzel",
            "Belle",
            "Merida",
            "Jasmine",
            "Aurora",
            "Snow White"
        ]
    },
    {
        "question": "Which occupation would you do?",
        "options": [
            "Therapist",
            "Journalist",
            "Actress",
            "Bakery Worker",
            "Trader Joe's Employee",
            "Art Teacher"
        ]
    },
    {
        "question": "What would you do if you won the lottery?",
        "options": [
            "Travel the world",
            "Buy a dream house",
            "Invest it",
            "Donate to charity",
            "Start a business",
            "Spoil friends and family"
        ]
    },
    {
        "question": "What is your favorite movie?",
        "options": [
            "The Bling Ring",
            "Love Actually",
            "Lady Bird",
            "The Notebook",
            "West Side Story",
            "Avatar"
        ]
    },
    {
        "question": "Lastly, what is your favorite holiday?",
        "options": [
            "Fourth of July",
            "Christmas",
            "Your Birthday",
            "Thanksgiving",
            "Halloween",
            "Valentine's Day"
        ]
    }
]


def ask_question(question):
    """Ask a question and return the user's answer."""

    print()
    print(question["question"])

    number = 1

    for option in question["options"]:
        print(str(number) + ". " + option)
        number += 1

    
    while True:
        try:
            answer = int(input("Choose a number from 1-6: "))

            if 1 <= answer <= 6:
                return answer
            else:
                print("INVALID! Please enter a number from 1-6.")

        except ValueError:
            print("INVALID! Please enter a NUMBER from 1-6.")


def increment_artist_score(answer):
    """Increase the score of the selected artist."""

    artist = artists[answer - 1]

    artist_score[artist] += 1


def find_winner():
    """Return the artist with the highest score."""

    highest_score = 0
    winner = ""

    for artist in artist_score:

        if artist_score[artist] > highest_score:
            highest_score = artist_score[artist]
            winner = artist

    return winner

def calculate_percentages():
    percentages = {}
    total = sum(artist_score.values())

    for artist in artist_score:
        percentages[artist] = round((artist_score[artist] / total) * 100, 1)

    return percentages
    
def display_percentages():
    """Display match percentages for each artist."""

    print() 
    print("MATCH PERCENTAGES!")

    percentages = calculate_percentages()

    if not percentages:
        print("No results to display yet.")
        return

    for artist in percentages:
        print(artist + ": " + str(percentages[artist]) + "%")

def display_result(winner):
    """Display the final result."""

    print()
    print("YOUR RESULT")

    if winner == "Taylor Swift":
        print("You got Taylor Swift! ✨ 🌸 📖 📝 💌 🏡 ")
        print("You are ambitious, organized, and love a good story. You act as a motherly figures for your friends and are always ready to give advice to others. You are always trying new things and reinventing yourself!")

    elif winner == "Olivia Rodrigo":
        print("You got Olivia Rodrigo! 💜 🎸 💔 📓 🌧️ ")
        print("You are creative, emotional, and authentic. You favor the candid and raw moments in life; you don't sugar coat! You embrace the angsty teenage years and even romanticize elements of them!")

    elif winner == "Billie Eilish":
        print("You got Billie Eilish! 🖤 🌫️ 🧿 🕷️ 🎧 🌌 ")
        print("You are independent, unique, and confident. You stand up for the causes you believe in and you embrace the melancholy in life as an emotional outlet.")

    elif winner == "Charli XCX":
        print("You got Charli XCX! 💚 💿 ⚡ 🎉 🪩 🔥 ")
        print("You are energetic, fun, and trend-setting. You lean into your flaws and embrace the chaos. You are the life of the party!")

    elif winner == "Beyonce":
        print("You got Beyonce! ✨👑 💅🏽 🔥 🌟 🎤 ")
        print("You are confident, hardworking, and a leader. You are deeply focused and people around you refer to you as a perfectionist. You are ambitious and independent!")
        
    else:
        print("You got Harry Styles! 🌈 🎸 🕺 💐 ☀️ 💖 ")
        print("You are kind, charismatic, and easygoing. You live a life of balance, but are not afraid to challenge societal norms. You are fiercely authentic and caring!")


def run_quiz():
    """Run the entire quiz."""

    print("Welcome to the Pop Star Vibe Quiz!")

    for question in questions:

        answer = ask_question(question)

        increment_artist_score(answer)

    winner = find_winner()

    display_percentages()

    display_result(winner)

run_quiz()