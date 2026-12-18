class Quiz:
    def __init__(self):
        self.ques = []
        self.scores = []
        self.password = "helloworld"

        self.load_ques()
        self.load_scores()

    def load_ques(self):
        try:
            with open("questions.txt","r") as f:
                for line in f:
                    data = line.strip().split("|")
                    if len(data) == 7:
                        ans = data[5].upper()

                        if ans in ["A", "B", "C", "D"]:
                            q = {
                                "ques": data[0],
                                "A": data[1],
                                "B": data[2],  
                                "C": data[3],
                                "D": data[4],
                                "ans": ans,
                                "category": data[6]
                            }
                            self.ques.append(q)

                        else:
                            print("Invalid answer")

                    else:
                        print("Invalid question record")

            f.close()

        except FileNotFoundError:
            print("Questions file not found.ADD questions using admin.")

    def load_scores(self):
        try:
            with open("scores.txt","r") as f:
                for line in f:
                    data = line.strip().split("|")

                    if len(data) == 6:
                        try:
                            s ={
                                "name": data[0],
                                "category": data[1],
                                "correct": int(data[2]),
                                "wrong": int(data[3]),
                                "skipped": int(data[4]),
                                "score": int(data[5])
                            }

                            self.scores.append(s)

                        except ValueError:
                            print("Invalid score record")
            f.close()

        except FileNotFoundError:
            print("Scores file not found.")

    def save_ques(self):
        with open("questions.txt","w") as f:
            for q in self.ques:
                line = f"{q['ques']}|{q['A']}|{q['B']}|{q['C']}|{q['D']}|{q['ans']}|{q['category']}\n"
                f.write(line)
        f.close()

    def add_ques(self):
        print("Add question")
        ques = input("Enter question: ").strip()

        while ques == "" or "|"in ques:
            print("Invaild question.")
            ques = input("Enter question: ").strip()

        a = input("Enter option A: ").strip()

        while a == "" or "|" in a:
            print("Invalid option.")
            a = input("Enter option A: ").strip()

        b = input("Enter option B: ").strip()

        while b == "" or "|" in b:
            print("Invalid option.")
            b = input("Enter option B: ").strip()

        c = input("Enter option C: ").strip()

        while c == "" or "|" in c:
            print("Invalid option.")
            c = input("Enter option C: ").strip()

        d = input("Enter option D: ").strip()

        while d == "" or "|" in d:
            print("Invalid option.")
            d = input("Enter option D: ").strip()

        ans = input("Enter correct answer (A/B/C/D): ").strip().upper()

        while ans not in ["A", "B", "C", "D"]:
            print("Invalid answer.")
            ans = input("Enter correct answer (A/B/C/D): ").strip().upper()

        category = input("Enter category: ").strip()

        while category == "":
            print("Invalid category.")
            category = input("Enter category: ").strip()

        q = {
            "ques": ques,
            "A": a,
            "B": b,
            "C": c,
            "D": d,
            "ans": ans,
            "category": category
        }

        self.ques.append(q)
        self.save_ques()

        print("Added successfully!")

    def view_ques(self):
        print("Question list")

        if len(self.ques) == 0:
            print("No questions found.")
            return

        for i in range(len(self.ques)):
            q = self.ques[i]
            print(f"{i+1}. {q['ques']} (A: {q['A']}, B: {q['B']}, C: {q['C']}, D: {q['D']}, Answer: {q['ans']}, Category: {q['category']})")

    def edit_ques(self):
        self.view_ques()

        if len(self.ques) == 0:
            return

        try:
            n = int(input("Enter question number to edit: "))
            if n<1 or n>len(self.ques):
                print("Invalid question number.")
                return

            q = self.ques[n-1]
            print("Press enter to keep current value.")

            ques = input("Enter question: ").strip()
            if ques !="" and "|" not in ques:
                q["ques"]= ques

            a = input("Enter option A: ").strip()
            if a !="" and "|" not in a:
                q["A"]= a

            b = input("Enter option B: ").strip()
            if b !="" and "|" not in b:
                q["B"]= b

            c = input("Enter option C: ").strip()
            if c !="" and "|" not in c:
                q["C"]= c

            d = input("Enter option D: ").strip()
            if d !="" and "|" not in d:
                q["D"]= d

            ans = input("Enter correct answer (A/B/C/D): ").strip().upper()
            if ans in ["A", "B", "C", "D"]:
                q["ans"]= ans

            category = input("Enter category: ").strip()
            if category !="":
                q["category"]= category

            self.save_ques()
            print("Question edited successfully!")

        except ValueError:
            print("Invalid question number.")

    def del_ques(self):
        self.view_ques()
        if len(self.ques) == 0:
            return

        try:
            n = int(input("Enter question number to delete: "))

            if n>=1 and n<=(len(self.ques)):
                self.ques.pop(n-1)
                self.save_ques()
                print("Deleted successfully!")

            else:
                print("Invalid question number.")

        except ValueError:
            print("Invalid question number.")

    def admin_menu(self):
        password = input("Enter admin password: ").strip()

        if password !=self.password:
            print("Incorrect admin password.")
            return

        while True:
            print("\nAdmin Menu")
            print(f"1. Add question\n2. View questions\n3. Edit question\n4. Delete question\n5. Back to main menu")

            c = int(input("Enter choice: "))

            if c==1:
                self.add_ques()
            elif c==2:
                self.view_ques()
            elif c==3:
                self.edit_ques()
            elif c==4:
                self.del_ques()
            elif c==5:
                break
            else:
                print("Invalid choice.")

    def get_categories(self):
        categories = []

        for q in self.ques:
            if q["category"] not in categories:
                categories.append(q["category"])

        return categories

    def play_quiz(self):
        if len(self.ques) == 0:
            print("No questions found.")
            return

        name = input("Enter your name: ").strip()
        while name == "" or "|" in name:
            print("Invalid name.")
            name = input("Enter your name: ").strip()

        categories = self.get_categories()
        print("Available categories:")
        for i in range(len(categories)):
            print(f"{i+1}. {categories[i]}")

        try:
            n = int(input("Enter category number: "))
            if n<1 or n>len(categories):
                print("Invalid category number.")
                return

        except ValueError:
            print("Invalid category number.")
            return

        category = categories[n-1]   
        selected = []

        for q in self.ques:
            if q["category"].lower() == category.lower():
                selected.append(q)

        try:
            total = int(input("Enter number of questions: "))
            if total<1 or total>len(selected):
                print("Invalid number of questions.")
                return

        except ValueError:
            print("Invalid number of questions.")
            return

        correct = 0
        wrong = 0
        skipped = 0

        for i in range(total):
            q = selected[i]
            print(f"\n------------\n{i+1}. {q['ques']}\nA. {q['A']}\nB. {q['B']}\nC. {q['C']}\nD. {q['D']}")

            ans = input("Enter answer (A/B/C/D) or 0 to skip: ").strip().upper()
            while ans not in ["A", "B", "C", "D", "0"]:
                print("Invalid answer.")
                ans = input("Enter answer (A/B/C/D) or 0 to skip: ").strip().upper()

            if ans == "0":
                skipped +=1
                print("Skipped.")

            elif ans == q["ans"]:
                correct +=1
                print("Correct!")

            else:
                wrong +=1
                print(f"Wrong! Correct answer is {q['ans']}.")

            print(f"Correct answer: {q['ans']} - {q[q['ans']]}")

        score = correct*4 - wrong
        max = total*4

        print(f"\nQuiz Result\nName: {name}\nCategory: {category}\nCorrect: {correct}\nWrong: {wrong}\nSkipped: {skipped}\nScore: {score}/{max}")

        with open("scores.txt","a") as f:
            line = f"{name}|{category}|{str(correct)}|{str(wrong)}|{str(skipped)}|{str(score)}\n"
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
        print("Saved successfully!")

    def leaderboard(self):
        if len(self.scores) == 0:
            print("No scores found.")
            return

        scores = []

        for s in self.scores:
            scores.append(s)

        for i in range(len(scores)):
            for j in range(len(scores)-i-1):
                if scores[j]["score"] < scores[j+1]["score"]:
                    scores[j], scores[j+1] = scores[j+1], scores[j]

                elif scores[j]["score"] == scores[j+1]["score"]:
                    if scores[j]["wrong"] > scores[j+1]["wrong"]:
                        scores[j], scores[j+1] = scores[j+1], scores[j]

        print("Leaderboard - TOP 10")
        print(f"{'Rank':<5}{'Name':<20}{'Category':<15}{'Score':>10}")
        limit = len(scores)

        if limit>10:
            limit = 10

        for i in range(limit):
            s = scores[i]

            print(f"{i+1:<5}{s['name']:<20}{s['category']:<15}{s['score']:>10}")


    def player_his(self):
        name = input("Enter your name: ").strip()
        while name == "" or "|" in name:
            print("Invalid name.")
            name = input("Enter your name: ").strip()

        c=0
        best = None
        print("Your History")

        for s in self.scores:
            if s["name"].lower() == name.lower():
                c+=1
                print(f"{c}. Category: {s['category']}, Correct: {s['correct']}, Wrong: {s['wrong']}, Skipped: {s['skipped']}, Score: {s['score']}")

                if best is None or s["score"] > best:
                    best = s["score"]

        if c ==0:
            print("No history found.")
        else:
            print(f"\nTotal Attempts: {c}\nBest Score: {best}")

    def main_menu(self):
        while True:
            print("\n---Menu---")
            print("1. Play Quiz\n2. Leaderboard\n3. Player History\n4. Admin Menu\n5. Exit")

            c = input("Enter choice: ").strip()

            if c == "1":
                self.play_quiz()
            elif c == "2":
                self.leaderboard()
            elif c == "3":
                self.player_his()
            elif c == "4":
                self.admin_menu()
            elif c == "5":
                print("Thank you for playing!")
                break
            else:
                print("Invalid choice.")

game = Quiz()
game.main_menu()