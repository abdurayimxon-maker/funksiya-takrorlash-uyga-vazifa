def ortacha_ball(students):
    natija = {}

    for ism, fanlar in students.items():
        baholar = fanlar.values()
        ortacha = sum(baholar) / len(baholar)
        natija[ism] = ortacha

    return natija


students = {
    "Ali": {"math": 90, "en": 80},
    "Vali": {"math": 70, "en": 85}
}

res = ortacha_ball(students)

print(f"Natija: Ali: {res['Ali']}, Vali: {res['Vali']}")
