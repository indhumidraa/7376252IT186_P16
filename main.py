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
                self.ques.pop(n--1)
                self.save_ques()
                print("Deleted successfully!")

            else:
                print("Invalid question number.")

        except ValueError:
            print("Invalid question number.")

    def admin_menu(self):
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

        