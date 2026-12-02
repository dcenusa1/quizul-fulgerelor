print("=====================")
print("QUIZ-UL MUZICII")
print("=====================")

intrebari = {
    "nume": "TEORIA MUZICALA",
    "intrebari": [
        ("Ce instrument are clape albe și negre?", "Pianul",["Pianul","basul"]),
        ("Cine este considerat Regele muzicii Pop?", "Michael Jackson",["Freddie Mercury","Michael Jackson"]),
        ("Câte note muzicale există în gama de bază (Do, Re, Mi...)?", "7 note",["8 not","7 note"]),
        ("Ce instrument are 6 corzi si se canta cu pana?", "Chitara.",["Chitara","Viola da gamba"]),
        ("Ce notă urmeaza după Do?", "Re",["Re","Si"]),
        ("Ce instrument lovești cu bețele?", "Toba",["Cahon","Toba"]),
        ("La ce instrument cu arcus se cântă pe umar?", "Vioara",["Vioara","Violonclul"]),
        ("in ce instrument sufli ca să danseze serpii?", "in Flaut",["in Nai","in Flaut"]),
        ("Cine scrie cântecele?", "Compozitorul",["Compozitorul","Dirijorul"]),
        ("Cine dirijează orchestra?", "Dirijorul",["Solistul","Dirijorul"]),
        ("Cum se numește omul care cântă singur?", "Solist",["Solist","Compozitor"]),
        ("Câte corzi are vioara?", "4 corzi",["5 corzi","4 corzi"]),
        ("Ce notă vine după Mi?", "Fa",["Fa","La"]),
        ("Ce instrument strălucitor se cântă în fanfară?", "Trompeta",["Chitara bas","trompeta"]),
        ("Cum se numește cântecul de adormit copiii?", "Cantec de leagan",["Cantec Roc/Metalica","Cantec de leagan"])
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