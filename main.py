class Question:
    def __init__(self, text, answer):
        self.text = text
        self.answer = answer

    def check_answer(self, user_answer):
        return self.answer.lower() == user_answer.lower()


class Test:
    def __init__(self):
        self.questions = []
        self.score = 0

    def add_question(self, question):
        self.questions.append(question)

    def start(self):
        for q in self.questions:
            print(q.text)
            user = input("Javob: ")

            if q.check_answer(user):
                print("To'g'ri!")
                self.score += 1
            else:
                print("Noto'g'ri!")

        print("Natija:", self.score)


def run_test():
    test = Test()

    q1 = Question("Python qachon yaratilgan?", "1991")
    q2 = Question("5 + 5 =", "10")

    test.add_question(q1)
    test.add_question(q2)

    test.start()


run_test()
