import sys

def cv_gen(name):
    filename = f"{name}_cv.txt"
    with open(filename, "w", encoding="utf-8") as file:
        name = input("Podaj swoje imię i nazwisko: ")
        age = input("Podaj swój wiek: ")
        profession = input("Podaj swój zawód: ")

        file.write(f"Curriculum Vitae\n")
        file.write(f"Imię i nazwisko: {name}\n")
        file.write(f"Wiek: {age}\n")
        file.write(f"Zawód: {profession}\n")


cv_gen(sys.argv[1])        
        