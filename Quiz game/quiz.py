def load_question(filename):
    questions = []
    with open(filename, "r") as file:
        content = file.read().strip().split("\n\n")

        for block in content:
            lines = block.strip().split("\n")

            question = lines[0][3:].strip()

            options = [line.strip() for line in lines[1:5]]

            answer = lines[5].split(":")[1].strip()

            questions.append({
                "question": question,
                "options": options,
                "answer": answer
            })
    return questions


def quiz_game(filename):
    print("\n")
    print("-----------------------")
    print("| WELCOME TO THE GAME |")
    print("-----------------------")

    player_name = input("Enter your name: ").strip()

    score = 0

    questions = load_question(filename)

    i = 1
    for q in questions:
        print("\nQ", i, ".", q['question'])
        for opt in q['options']:
            print(opt)

        valid = ["A", "B", "C", "D"]
        while True:
            answer = input("Your answer (A/B/C/D): ").strip().upper()
            if answer in valid:
                break
            print("Please enter valid answer (A/B/C/D)")

        if answer == q['answer']:
            print("-------------")
            print("| Correct ✅|")
            print("-------------")
            score += 1
        else:
            print("-----------")
            print("| WRONG ❌|")
            print("-----------")
                  
            print("Correct answer is", q['answer'])


    print("\nFINISHED")
    print("--------")
    print("Your score:", score, "/", len(questions))


if __name__ == "__main__":
    quiz_game("questions.txt")