def quiz_app():
    questions = [
        {
            "question": "1. What is the capital of India?",
            "options": ["a) Mumbai", "b) New Delhi", "c) Kolkata", "d) Chennai"],
            "answer": "b"
        },
        {
            "question": "2. Who invented Python?",
            "options": ["a) Dennis Ritchie", "b) James Gosling", "c) Guido van Rossum", "d) Mark Zuckerberg"],
            "answer": "c"
        },
        {
            "question": "3. What is the largest planet in our Solar System?",
            "options": ["a) Earth", "b) Mars", "c) Jupiter", "d) Saturn"],
            "answer": "c"
        },
        {
            "question": "4. Which data structure uses LIFO?",
            "options": ["a) Queue", "b) Stack", "c) List", "d) Set"],
            "answer": "b"
        },
        {
            "question": "5. HTML stands for?",
                       "options": ["a) Hyper Trainer Marking Language", "b) HyperText Markup Language", 
                       "c) HighText Marking Language", "d) None"],
            "answer": "b"
        }
    ]

    score = 0
    print("\n==== Welcome to the Quiz ====\n")

    for q in questions:
        print(q["question"])
        for opt in q["options"]:
            print(opt)

        user_answer = input("Your answer (a/b/c/d): ").lower()

        if user_answer == q["answer"]:
            print("✔ Correct!\n")
            score += 1
        else:
            print(f"✘ Wrong! Correct answer is: {q['answer']}\n")

    print("==== Quiz Completed! ====")
    print(f"Your final score is {score}/{len(questions)}")

    percentage = (score / len(questions)) * 100
    print(f"Percentage: {percentage:.2f}%")

    if percentage == 100:
        print("🌟 Excellent! Perfect score!")
    elif percentage >= 60:
        print("👍 Good job!")
    else:
        print("Keep practicing! 🙂")


if __name__ == "__main__":
    quiz_app()
