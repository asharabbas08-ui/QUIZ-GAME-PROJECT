# Quiz Game Project
# Author_1: Mohd Ashar  Abbas #ROLL_N0 : 30
# Author_2: Mohammad hasnain  #ROLL_N0 : 27
# Author_3: Manthan prajapati #ROLL_NO : 18
# Author_4: Piyush Vishwakarma #ROLL_N0 : 65
# Author_5:Nitish Kumar Singh  #ROLL_NO :56

# Description: A simple console-based quiz game with four subjects.

def quiz_game():
    print("🎯 Welcome to the Ultimate Quiz Game!")
    print("Choose a subject to begin:\n1. English\n2. Science\n3. Sports\n4. Geography")

    subjects = {
        "1": "English",
        "2": "Science",
        "3": "Sports",
        "4": "Geography"
    }

    choice = input("Enter your choice (1-4): ")

    if choice not in subjects:
        print("Invalid choice! Please restart the game.")
        return

    subject = subjects[choice]
    print(f"\nYou chose {subject}! Let's begin!\n")

    questions = {
        "English": [
            ("What is the synonym of 'Happy'?", "joyful"),
            ("What is the antonym of 'Brave'?", "coward"),
            ("Which part of speech is 'Quickly'?", "adverb"),
            ("What is the plural of 'Child'?", "children"),
            ("Which word is a noun: run, apple, or quickly?", "apple")
        ],
        "Science": [
            ("What planet is known as the Red Planet?", "mars"),
            ("What is H2O commonly known as?", "water"),
            ("What gas do humans need to breathe?", "oxygen"),
            ("What part of the plant conducts photosynthesis?", "leaf"),
            ("Which organ pumps blood through the body?", "heart")
        ],
        "Sports": [
            ("How many players are there in a football (soccer) team?", "11"),
            ("Which sport uses a bat and a ball and has wickets?", "cricket"),
            ("Who has won the most Olympic gold medals?", "michael phelps"),
            ("In tennis, what is the term for zero score?", "love"),
            ("Which country invented basketball?", "usa")
        ],
        "Geography": [
            ("What is the largest continent?", "asia"),
            ("Which is the longest river in the world?", "nile"),
            ("What is the capital of Japan?", "tokyo"),
            ("Which ocean is the largest?", "pacific"),
            ("Mount Everest is located in which mountain range?", "himalayas")
        ]
    }

    score = 0
    for i, (question, answer) in enumerate(questions[subject], start=1):
        print(f"Q{i}: {question}")
        user_answer = input("Your answer: ").strip().lower()
        if user_answer == answer.lower():
            print("✅ Correct!\n")
            score += 1
        else:
            print(f"❌ Wrong! The correct answer was '{answer}'.\n")

    print("🎉 Quiz Completed!")
    print(f"Your score in {subject}: {score}/5")

    if score == 5:
        print("🏆 Excellent! You got all answers correct!")
    elif score >= 3:
        print("👍 Good job! You know your stuff!")
    else:
        print("😅 Keep practicing! You'll do better next time.")

if __name__ == "__main__":
    quiz_game()
