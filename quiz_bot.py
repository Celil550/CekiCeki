questions = {
    "Какой океан самый большой на Земле?": "тихий",
    "Кто написал роман «Война и мир»?": "толстой",
    "Какой газ преобладает в атмосфере Земли?": "азот",
    "В какой стране находится город Киото?": "япония",
    "Сколько струн у классической гитары?": "6",
}


def is_correct(answer, right):
    return right.strip().lower() in answer.strip().lower()


score = 0
for q, r in questions.items():
    ans = input(f"{q} ")
    if is_correct(ans, r):
        score += 1
        print(f"Верно! Очков: {score}")
    else:
        print(f"Неверно. Правильный ответ: {r}")

print(f"Итог: {score} из {len(questions)}")
if score == len(questions):
    print("Оценка: отлично!")
elif score >= len(questions) / 2:
    print("Оценка: хорошо!")
else:
    print("Оценка: нужно повторить.")