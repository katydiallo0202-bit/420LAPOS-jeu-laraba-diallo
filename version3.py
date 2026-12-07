
import tkinter as tk
import random


def lancer_jeu(fenetre):

    # Les questions de cybersecurite
    questions = [
        {
            "question": "1. Comment reconnaitre un mot de passe securise ?",
            "choix": [
                "123456",
                "Un mot de passe difficile a deviner",
                "Mon prenom"
            ],
            "reponse": 1,
            "explication": "Un mot de passe securise contient des lettres, des chiffres et des symboles."
        },
        {
            "question": "2. Un inconnu te demande ton mot de passe. Que faire ?",
            "choix": [
                "Le lui donner",
                "Le publier sur Internet",
                "Ne jamais le communiquer"
            ],
            "reponse": 2,
            "explication": "Un mot de passe est personnel. Il ne faut jamais le partager."
        },
        {
            "question": "3. Tu recois un lien suspect. Que faire ?",
            "choix": [
                "Ne pas cliquer",
                "Cliquer rapidement",
                "Le partager"
            ],
            "reponse": 0,
            "explication": "Un lien suspect peut cacher une tentative de phishing."
        },
        {
            "question": "4. Quel est le role d'un antivirus ?",
            "choix": [
                "Jouer aux jeux",
                "Proteger l'ordinateur",
                "Creer des photos"
            ],
            "reponse": 1,
            "explication": "Un antivirus aide a detecter et bloquer les logiciels malveillants."
        },
        {
            "question": "5. Un inconnu t'envoie un fichier. Que faire ?",
            "choix": [
                "L'ouvrir directement",
                "Le telecharger",
                "Ne pas l'ouvrir et demander conseil"
            ],
            "reponse": 2,
            "explication": "Un fichier inconnu peut contenir un virus. Il faut rester prudent."
        }
    ]

    # Variables du jeu
    numero_question = 0
    erreurs = 0
    score = 0
    partie_terminee = False
    questions_melangees = []

    # Couleur de fond
    fenetre.configure(bg="#EAF2F8")

    # Titre
    titre = tk.Label(
        fenetre,
        text="LE PENDU - DEFI CYBERSECURITE",
        font=("Arial", 22, "bold"),
        bg="#F8EAED",
        fg="#234E70"
    )
    titre.pack(pady=15)

    # Dessin du pendu
    dessin = tk.Canvas(
        fenetre,
        width=250,
        height=200,
        bg="white"
    )
    dessin.pack(pady=10)

    # Question
    affichage_question = tk.Label(
        fenetre,
        text="",
        font=("Arial", 15, "bold"),
        bg="#EAF2F8",
        fg="#234E70",
        wraplength=680
    )
    affichage_question.pack(pady=15)

    # Zone des reponses
    zone_reponses = tk.Frame(
        fenetre,
        bg="#EAF2F8"
    )
    zone_reponses.pack(pady=10)

    # Explication
    explication = tk.Label(
        fenetre,
        text="",
        font=("Arial", 11),
        bg="#EAF2F8",
        fg="#234E70",
        wraplength=680
    )
    explication.pack(pady=8)

    # Message
    message = tk.Label(
        fenetre,
        text="Choisis la bonne reponse !",
        font=("Arial", 13, "bold"),
        bg="#EAF2F8"
    )
    message.pack(pady=5)

    # Compteur erreurs
    compteur_erreurs = tk.Label(
        fenetre,
        text="Erreurs : 0 / 6",
        font=("Arial", 12, "bold"),
        bg="#EAF2F8"
    )
    compteur_erreurs.pack(pady=5)

    # Compteur score
    compteur_score = tk.Label(
        fenetre,
        text="Bonnes reponses : 0 / 5",
        font=("Arial", 13, "bold"),
        bg="#EAF2F8",
        fg="green"
    )
    compteur_score.pack(pady=5)

    # Dessiner le pendu
    def dessiner_pendu():

        dessin.delete("all")

        # Support
        dessin.create_line(30, 180, 180, 180, width=4)
        dessin.create_line(70, 180, 70, 20, width=4)
        dessin.create_line(70, 20, 160, 20, width=4)
        dessin.create_line(160, 20, 160, 40, width=4)

        # Tete
        if erreurs >= 1:
            dessin.create_oval(140, 40, 180, 80, width=3)

        # Corps
        if erreurs >= 2:
            dessin.create_line(160, 80, 160, 125, width=3)

        # Bras gauche
        if erreurs >= 3:
            dessin.create_line(160, 90, 135, 110, width=3)

        # Bras droit
        if erreurs >= 4:
            dessin.create_line(160, 90, 185, 110, width=3)

        # Jambe gauche
        if erreurs >= 5:
            dessin.create_line(160, 125, 135, 155, width=3)

        # Jambe droite
        if erreurs >= 6:
            dessin.create_line(160, 125, 185, 155, width=3)

    # Supprimer les anciens boutons
    def supprimer_boutons():

        for widget in zone_reponses.winfo_children():
            widget.destroy()

    # Afficher une question
    def afficher_question():

        if partie_terminee:
            return

        if numero_question >= 5:
            terminer_partie()
            return

        q = questions_melangees[numero_question]

        affichage_question.config(
            text=q["question"]
        )

        explication.config(text="")

        supprimer_boutons()

        # Creer les boutons de reponse
        for i, choix in enumerate(q["choix"]):

            bouton = tk.Button(
                zone_reponses,
                text=choix,
                font=("Arial", 12, "bold"),
                width=48,
                bg="#D6EAF8",
                fg="#234E70",
                activebackground="#AED6F1",
                command=lambda choix=i: verifier_reponse(choix)
            )

            bouton.pack(pady=6)

    # Verifier la reponse
    def verifier_reponse(choix):

        nonlocal erreurs, score, numero_question
        nonlocal partie_terminee

        if partie_terminee:
            return

        q = questions_melangees[numero_question]

        if choix == q["reponse"]:

            score += 20
            numero_question += 1

            message.config(
                text="Bravo ! Bonne reponse !",
                fg="green"
            )

            compteur_score.config(
                text=f"Bonnes reponses : {numero_question} / 5"
            )

            explication.config(
                text=q["explication"]
            )

            # Desactiver les boutons
            for widget in zone_reponses.winfo_children():
                widget.config(state="disabled")

            # Passer a la question suivante
            fenetre.after(2200, afficher_question)

        else:

            erreurs += 1

            message.config(
                text="Mauvaise reponse ! Une partie du pendu apparait.",
                fg="red"
            )

            compteur_erreurs.config(
                text=f"Erreurs : {erreurs} / 6"
            )

            dessiner_pendu()

            if erreurs >= 6:

                partie_terminee = True

                affichage_question.config(
                    text="PERDU ! Le pendu est complet."
                )

                explication.config(
                    text=f"Ton score final est de {score} / 100."
                )

                supprimer_boutons()

                message.config(
                    text="La cybersecurite demande de la vigilance !",
                    fg="red"
                )

    # Fin de partie : victoire
    def terminer_partie():

        nonlocal partie_terminee

        partie_terminee = True

        affichage_question.config(
            text="FELICITATIONS ! Tu as reussi les 5 questions !"
        )

        supprimer_boutons()

        explication.config(
            text="Tu connais maintenant les bonnes pratiques de cybersecurite !"
        )

        message.config(
            text=f"BRAVO ! Ton score est de {score} / 100",
            fg="green"
        )

    # Recommencer une partie
    def recommencer():

        nonlocal numero_question, erreurs, score
        nonlocal partie_terminee, questions_melangees

        numero_question = 0
        erreurs = 0
        score = 0
        partie_terminee = False

        questions_melangees = questions.copy()
        random.shuffle(questions_melangees)

        compteur_erreurs.config(
            text="Erreurs : 0 / 6"
        )

        compteur_score.config(
            text="Bonnes reponses : 0 / 5"
        )

        message.config(
            text="Choisis la bonne reponse !",
            fg="black"
        )

        explication.config(text="")

        dessiner_pendu()
        afficher_question()

    # Bouton nouvelle partie
    bouton_rejouer = tk.Button(
        fenetre,
        text="NOUVELLE PARTIE",
        font=("Arial", 12, "bold"),
        bg="#234E70",
        fg="white",
        command=recommencer
    )

    bouton_rejouer.pack(pady=15)

    # Lancer le jeu
    recommencer()
