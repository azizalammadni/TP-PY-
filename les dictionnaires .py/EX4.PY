patients = {
    "P001": {
        "nom": "Ahmed",
        "age": 25,
        "temperature": 37.1
    },
    "P002": {
        "nom": "Sara",
        "age": 30,
        "temperature": 36.8
    },
    "P003": {
        "nom": "Youssef",
        "age": 40,
        "temperature": 37.5
    }
}
for id, info in patients.items():
    print(id, info)
print(patients["P002"]["nom"])
print(patients["P003"]["temperature"])
patients["P004"] = {
    "nom": "Ali",
    "age": 22,
    "temperature": 37.0
}
patients["P001"]["age"] = 26
total = 0
for info in patients.values():
    total += info["temperature"]
moyenne = total / len(patients)
print(moyenne)
for id, info in patients.items():
    if info["temperature"] > 37.0:
        print(id, info["nom"])
print(len(patients))