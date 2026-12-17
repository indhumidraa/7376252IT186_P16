
class Quiz:

    def __init__(self):
        self.questions = []
        self.scores = []
        self.password = "admin123"

        self.load_questions()
        self.load_scores()

    def load_questions(self):
        try:
            f = open("questions.txt", "r")

            for line in f:
                data = line.strip().split("|")

                if len(data) == 7:
                    answer = data[5].upper()

                    if answer in ["A", "B", "C", "D"]:
                        q = {
                            "question": data[0],
                            "A": data[1],
                            "B": data[2],
                            "C": data[3],
                            "D": data[4],
                            "answer": answer,
                            "category": data[6]
                        }

                        self.questions.append(q)

                    else:
                        print("Invalid answer in question file.")

                else:
                    print("Invalid question record found.")

            f.close()

        except FileNotFoundError:
            print("Questions file not found. Add questions using Admin.")

    def load_scores(self):
        try:
            f = open("scores.txt", "r")

            for line in f:
                data = line.strip().split("|")

                if len(data) == 6:
                    try:
                        s = {
                            "name": data[0],
                            "category": data[1],
                            "correct": int(data[2]),
                            "wrong": int(data[3]),
                            "skipped": int(data[4]),
                            "score": int(data[5])
                        }

                        self.scores.append(s)

                    except ValueError:
                        print("Invalid score record found.")

                else:
                    print("Invalid score record found.")

            f.close()

        except FileNotFoundError:
            print("Scores file not found. It will be created when a quiz is completed.")

    def save_questions(self):
        f = open("questions.txt", "w")

        for q in self.questions:
            line = (
                q["question"] + "|" +
                q["A"] + "|" +
                q["B"] + "|" +
                q["C"] + "|" +
                q["D"] + "|" +
                q["answer"] + "|" +
                q["category"] + "\n"
            )

            f.write(line)

        f.close()

    def add_question(self):
        print("\n--- ADD QUESTION ---")

        question = input("Enter question: ").strip()

        while question == "" or "|" in question:
            print("Question cannot be empty or contain |.")
            question = input("Enter question: ").strip()

        a = input("Enter option A: ").strip()

        while a == "" or "|" in a:
            print("Enter a valid option.")
            a = input("Enter option A again: ").strip()

        b = input("Enter option B: ").strip()

        while b == "" or "|" in b:
            print("Enter a valid option.")
            b = input("Enter option B again: ").strip()

        c = input("Enter option C: ").strip()

        while c == "" or "|" in c:
            print("Enter a valid option.")
            c = input("Enter option C again: ").strip()

        d = input("Enter option D: ").strip()

        while d == "" or "|" in d:
            print("Enter a valid option.")
            d = input("Enter option D again: ").strip()

        answer = input("Enter correct answer (A/B/C/D): ").strip().upper()

        while answer not in ["A", "B", "C", "D"]:
            print("Enter A, B, C or D.")
            answer = input("Enter correct answer: ").strip().upper()

        category = input("Enter category: ").strip()

        while category == "" or "|" in category:
            print("Enter a valid category.")
            category = input("Enter category: ").strip()

        q = {
            "question": question,
            "A": a,
            "B": b,
            "C": c,
            "D": d,
            "answer": answer,
            "category": category
        }

        self.questions.append(q)
        self.save_questions()

        print("Question added successfully.")

    def display_questions(self):
        print("\n--- QUESTION LIST ---")

        if len(self.questions) == 0:
            print("No questions available.")
            return

        for i in range(len(self.questions)):
            q = self.questions[i]

            print("\n", i + 1, ".", q["question"])
            print("A.", q["A"])
            print("B.", q["B"])
            print("C.", q["C"])
            print("D.", q["D"])
            print("Answer:", q["answer"])
            print("Category:", q["category"])

    def edit_question(self):
        self.display_questions()

        if len(self.questions) == 0:
            return

        try:
            num = int(input("\nEnter question number to edit: "))

            if num < 1 or num > len(self.questions):
                print("Invalid question number.")
                return

            q = self.questions[num - 1]

            print("Press Enter to keep the old value.")

            question = input("Enter new question: ").strip()

            if question != "" and "|" not in question:
                q["question"] = question

            a = input("Enter new option A: ").strip()
            if a != "" and "|" not in a:
                q["A"] = a

            b = input("Enter new option B: ").strip()
            if b != "" and "|" not in b:
                q["B"] = b

            c = input("Enter new option C: ").strip()
            if c != "" and "|" not in c:
                q["C"] = c

            d = input("Enter new option D: ").strip()
            if d != "" and "|" not in d:
                q["D"] = d

            answer = input("Enter new answer (A/B/C/D): ").strip().upper()

            if answer in ["A", "B", "C", "D"]:
                q["answer"] = answer

            category = input("Enter new category: ").strip()

            if category != "" and "|" not in category:
                q["category"] = category

            self.save_questions()
            print("Question updated successfully.")

        except ValueError:
            print("Enter a valid question number.")

    def delete_question(self):
        self.display_questions()

        if len(self.questions) == 0:
            return

        try:
            num = int(input("\nEnter question number to delete: "))

            if num >= 1 and num <= len(self.questions):
                self.questions.pop(num - 1)
                self.save_questions()
                print("Question deleted successfully.")

            else:
                print("Invalid question number.")

        except ValueError:
            print("Enter a valid question number.")

    def admin_menu(self):
        password = input("\nEnter admin password: ")

        if password != self.password:
            print("Incorrect password.")
            return

        while True:
            print("\n--- ADMIN MENU ---")
            print("1. Add question")
            print("2. View questions")
            print("3. Edit question")
            print("4. Delete question")
            print("5. Back to main menu")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_question()

            elif choice == "2":
                self.display_questions()

            elif choice == "3":
                self.edit_question()

            elif choice == "4":
                self.delete_question()

            elif choice == "5":
                break

            else:
                print("Invalid choice.")

    def get_categories(self):
        categories = []

        for q in self.questions:
            if q["category"] not in categories:
                categories.append(q["category"])

        return categories

    def play_quiz(self):
        if len(self.questions) == 0:
            print("No questions available.")
            return

        name = input("\nEnter your name: ").strip()

        while name == "" or "|" in name:
            print("Enter a valid name.")
            name = input("Enter your name: ").strip()

        categories = self.get_categories()

        print("\n--- AVAILABLE CATEGORIES ---")

        for i in range(len(categories)):
            print(i + 1, ".", categories[i])

        try:
            num = int(input("Choose category number: "))

            if num < 1 or num > len(categories):
                print("Invalid category.")
                return

        except ValueError:
            print("Enter a valid number.")
            return

        category = categories[num - 1]

        selected = []

        for q in self.questions:
            if q["category"].lower() == category.lower():
                selected.append(q)

        try:
            total = int(input("How many questions do you want? "))

            if total < 1 or total > len(selected):
                print("Choose a number between 1 and", len(selected))
                return

        except ValueError:
            print("Enter a valid number.")
            return

        correct = 0
        wrong = 0
        skipped = 0

        for i in range(total):
            q = selected[i]

            print("\n----------------------")
            print("Question", i + 1, "of", total)
            print(q["question"])

            print("A.", q["A"])
            print("B.", q["B"])
            print("C.", q["C"])
            print("D.", q["D"])

            ans = input("Enter answer (A/B/C/D) or 0 to skip: ").strip().upper()

            while ans not in ["A", "B", "C", "D", "0"]:
                print("Enter A, B, C, D or 0.")
                ans = input("Enter your answer: ").strip().upper()

            if ans == "0":
                skipped += 1
                print("Question skipped.")

            elif ans == q["answer"]:
                correct += 1
                print("Correct answer!")

            else:
                wrong += 1
                print("Wrong answer!")

            print("Correct answer:", q["answer"], "-", q[q["answer"]])

        score = (correct * 4) - wrong
        maximum = total * 4

        print("\n--- QUIZ RESULT ---")
        print("Name:", name)
        print("Category:", category)
        print("Correct:", correct)
        print("Wrong:", wrong)
        print("Skipped:", skipped)
        print("Score:", score, "/", maximum)

        f = open("scores.txt", "a")

        line = (
            name + "|" +
            category + "|" +
            str(correct) + "|" +
            str(wrong) + "|" +
            str(skipped) + "|" +
            str(score) + "\n"
        )

        f.write(line)
        f.close()

        s = {
            "name": name,
            "category": category,
            "correct": correct,
            "wrong": wrong,
            "skipped": skipped,
            "score": score
        }

        self.scores.append(s)

        print("Result saved successfully.")

    def leaderboard(self):
        if len(self.scores) == 0:
            print("No scores available.")
            return

        scores = []

        for s in self.scores:
            scores.append(s)

        for i in range(len(scores)):
            for j in range(len(scores) - i - 1):

                if scores[j]["score"] < scores[j + 1]["score"]:
                    scores[j], scores[j + 1] = scores[j + 1], scores[j]

                elif scores[j]["score"] == scores[j + 1]["score"]:

                    if scores[j]["wrong"] > scores[j + 1]["wrong"]:
                        scores[j], scores[j + 1] = scores[j + 1], scores[j]

        print("\n--- TOP 10 LEADERBOARD ---")
        print("Rank   Name   Category   Score")

        limit = len(scores)

        if limit > 10:
            limit = 10

        for i in range(limit):
            s = scores[i]

            print(i + 1, s["name"], s["category"], s["score"])

    def player_history(self):
        name = input("\nEnter your name: ").strip()

        count = 0
        best = None

        print("\n--- PAST ATTEMPTS ---")

        for s in self.scores:
            if s["name"].lower() == name.lower():
                count += 1

                print("\nCategory:", s["category"])
                print("Correct:", s["correct"])
                print("Wrong:", s["wrong"])
                print("Skipped:", s["skipped"])
                print("Score:", s["score"])

                if best is None or s["score"] > best:
                    best = s["score"]

        if count == 0:
            print("No previous attempts found.")

        else:
            print("\nTotal attempts:", count)
            print("Best score:", best)

    def menu(self):
        while True:
            print("\n===== QUIZ GAME =====")
            print("1. Play quiz")
            print("2. Leaderboard")
            print("3. My past attempts")
            print("4. Admin")
            print("5. Exit")

            choice = input("\nEnter your choice: ")

            if choice == "1":
                self.play_quiz()

            elif choice == "2":
                self.leaderboard()

            elif choice == "3":
                self.player_history()

            elif choice == "4":
                self.admin_menu()

            elif choice == "5":
                print("Thank you for playing!")
                break

            else:
                print("Invalid choice.")


game = Quiz()
game.menu()
