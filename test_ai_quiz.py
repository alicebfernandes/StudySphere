from app import generate_ai_quiz

try:

    questions = generate_ai_quiz(
        topic="Python Programming",
        difficulty="Easy",
        question_count=5
    )

    print("\nAI QUIZ GENERATED SUCCESSFULLY!")
    print("=" * 50)

    for question in questions:

        print(f"\n{question['id']}. {question['question']}")

        for index, option in enumerate(question["options"]):
            print(f"   {chr(65 + index)}. {option}")

        correct_answer = question["options"][question["answer"]]

        print(f"\nCorrect answer: {correct_answer}")
        print(f"Explanation: {question['explanation']}")

    print(f"\nTotal questions: {len(questions)}")

except Exception as error:

    print(f"\nQuiz generation failed: {error}")