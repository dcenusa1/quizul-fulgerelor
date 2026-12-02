print("=====================")
print("QUIZ-UL MUZICII")
print("=====================")

intrebari = {
    "nume": "TEORIA MUZICALA",
    "intrebari": [
        ("Ce instrument are clape albe și negre?", "Pianul",["Pianul","Orga"]),
        ("Cine este considerat Regele muzicii Pop?", "Michael Jackson.",["Pianul","Orga"]),
        ("Câte note muzicale există în gama de bază (Do, Re, Mi...)?", "7 note.",["Pianul","Orga"]),
        ("Ce instrument are 6 corzi si se canta cu pana?", "Chitara.",["Pianul","Orga"]),
        ("Ce notă urmeaza după Do?", "Re.",["Pianul","Orga"]),
        ("Ce instrument lovești cu bețele?", "Toba.",["Pianul","Orga"]),
        ("La ce instrument cu arcus se cântă pe umar?", "Vioara.",["Pianul","Orga"]),
        ("in ce instrument sufli ca să danseze serpii?", "Flautul.",["Pianul","Orga"]),
        ("Cine scrie cântecele?", "Compozitorul.",["Pianul","Orga"]),
        ("Cine dirijează orchestra?", "Dirijorul.",["Pianul","Orga"]),
        ("Cum se numește omul care cântă singur?", "Solist.",["Pianul","Orga"]),
        ("Câte corzi are vioara?", "4 corzi."),
        ("Ce notă vine după Mi?", "Fa.",["Pianul","Orga"]),
        ("Ce instrument strălucitor se cântă în fanfară?", "Trompeta.",["Pianul","Orga"]),
        ("Cum se numește cântecul de adormit copiii?", "Cantec de leagan.",["Pianul","Orga"])
    ]
}

scor = 0
for intrebare, corect, raspunsuri in intrebari["intrebari"]:
    print(intrebare)
    print(f"\nRaspunsuri: {raspunsuri}")
    raspuns = input("introdu raspunsul tau: ")
    if raspuns.lower().strip(" .!") == corect.lower().strip(" .!"):
        print("Corect!")
        scor += 1
    else:
        print(f"Gresit! Raspunsul era: {corect}")

print(f"Ai {scor} din {len(intrebari['intrebari'])} corecte!")