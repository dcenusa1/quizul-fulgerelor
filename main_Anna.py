print("=====================")
print("QUIZ-UL MUZICII")
print("=====================")

intrebari = {
    "nume": "TEORIA MUZICALA",
    "intrebari": [
        ("Ce instrument are clape albe și negre?", "Pianul."),
        ("Cine este considerat Regele muzicii Pop?", "Michael Jackson."),
        ("Câte note muzicale există în gama de bază (Do, Re, Mi...)?", "7 note."),
        ("Ce instrument are 6 corzi si se canta cu pana?", "Chitara."),
        ("Ce notă urmeaza după Do?", "Re."),
        ("Ce instrument lovești cu bețele?", "Toba."),
        ("La ce instrument cu arcus se cântă pe umar?", "Vioara."),
        ("in ce instrument sufli ca să danseze serpii?", "Flautul."),
        ("Cine scrie cântecele?", "Compozitorul."),
        ("Cine dirijează orchestra?", "Dirijorul."),
        ("Cum se numește omul care cântă singur?", "Solist."),
        ("Câte corzi are vioara?", "4 corzi."),
        ("Ce notă vine după Mi?", "Fa."),
        ("Ce instrument strălucitor se cântă în fanfară?", "Trompeta."),
        ("Cum se numește cântecul de adormit copiii?", "Cantec de leagan.")
    ]
}

scor = 0
for intrebare, corect in intrebari["intrebari"]:
    raspuns = input(intrebare + " ")
    if raspuns.lower().strip(" .!") == corect.lower().strip(" .!"):
        print("Corect!")
        scor += 1
    else:
        print(f"Gresit! Raspunsul era: {corect}")

print(f"Ai {scor} din {len(intrebari['intrebari'])} corecte!")