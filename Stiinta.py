print("==============================")
print("QUIZ-UL JOCURILOR")
print("==============================")
intrebari = {
    "nume": "Stiinta",
    "intrebari": [
        {
            "intrebare": "Care este formula chimică a apei?",
            "raspuns_corect": "H2O"
        },
        {
            "intrebare": "Ce planetă este cunoscută ca Planeta Roșie?",
            "raspuns_corect": "marte"
        },
        {
            "intrebare": "Care este unitatea de măsură pentru electricitate?",
            "raspuns_corect": "ampere"
        },
        {
            "intrebare": "Ce gaz respirăm pentru a supraviețui?",
            "raspuns_corect": "oxigen"
        },
        {
            "intrebare": "Care este cel mai mare organ al corpului uman?",
            "raspuns_corect": "pielea"
        },
        {
            "intrebare": "Ce planetă este cea mai apropiată de Soare?",
            "raspuns_corect": "mercur"
        },
        {
            "intrebare": "Care este simbolul chimic pentru aur?",
            "raspuns_corect": "au"
        },
        {
            "intrebare": "Ce organ produce insulina în corpul uman?",
            "raspuns_corect": "pancreasul"
        },
        {
            "intrebare": "Care este cel mai mare mamifer terestru?",
            "raspuns_corect": "elefantul"
        },
        {
            "intrebare": "Ce gaz este esențial pentru fotosinteză?",
            "raspuns_corect": "dioxid de carbon"
        },
        {
            "intrebare": "Care este cel mai rapid animal terestru?",
            "raspuns_corect": "ghepardul"
        },
        {
            "intrebare": "Ce planetă are inele vizibile?",
            "raspuns_corect": "saturn"
        },
        {
            "intrebare": "Care este cel mai mare ocean de pe Pământ?",
            "raspuns_corect": "oceanul pacific"
        },
        {
            "intrebare": "Ce organ este responsabil pentru pomparea sângelui în corp?",
            "raspuns_corect": "inima"
        },
        {
            "intrebare": "Care este cel mai mic os din corpul uman?",
            "raspuns_corect": "stapezul"
        },
        {
            "intrebare": "Ce gaz este principalul component al atmosferei Pământului?",
            "raspuns_corect": "azot"
        },
        {
            "intrebare": "Care este cel mai mare mamifer marin?",
            "raspuns_corect": "balena albastră"
        },
        {
            "intrebare": "Ce organ produce bilă în corpul uman?",
            "raspuns_corect": "ficatul"
        },
        {
            "intrebare": "Care este cel mai rapid pasăre din lume?",
            "raspuns_corect": "șoimul călător"
        },
        {
            "intrebare": "Ce planetă este cunoscută pentru culoarea sa albastră?",
            "raspuns_corect": "neptun"
        }
    ]
}
while True:
    print("Ai ales quiz-ul de știință. Răspunde la următoarele întrebări:")
    scor = 0
    for item in intrebari["intrebari"]:
        print(item["intrebare"])
        raspuns = input("Răspuns: ").lower()
        raspuns_corect = item["raspuns_corect"]

        if raspuns == raspuns_corect:
            print("Răspuns corect!")
            scor += 1
        else:
            print(f"Răspuns greșit. Răspunsul corect este {item['raspuns_corect']}.")
    print("Felicitări! Ai terminat quiz-ul de știință.")
    print(f"Scorul tău final este: {scor}")
    print("Vrei să încerci din nou? (da/nu)")
    retry = input().lower()
    if retry != "da":
        print("Mulțumim că ai jucat quiz-ul de știință!")
        break
    