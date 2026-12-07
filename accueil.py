
import tkinter as tk


def creer_accueil(fenetre, commencer, informations):

    # Couleur de fond
    fenetre.configure(bg="#0B1F33")

    # Titre du jeu
    titre = tk.Label(
        fenetre,
        text="CYBERSECURITY CHALLENGE",
        font=("Arial", 25, "bold"),
        bg="#0B1F33",
        fg="#00D9FF"
    )
    titre.pack(pady=50)

    # Sous-titre
    sous_titre = tk.Label(
        fenetre,
        text="Teste tes connaissances et protege le reseau !",
        font=("Arial", 13),
        bg="#0B1F33",
        fg="white"
    )
    sous_titre.pack(pady=10)

    # Bouton commencer
    bouton_commencer = tk.Button(
        fenetre,
        text="COMMENCER",
        font=("Arial", 14, "bold"),
        width=25,
        bg="#00A6C8",
        fg="white",
        command=commencer
    )
    bouton_commencer.pack(pady=15)

    # Bouton informations
    bouton_infos = tk.Button(
        fenetre,
        text="COMMENT JOUER ?",
        font=("Arial", 14, "bold"),
        width=25,
        command=informations
    )
    bouton_infos.pack(pady=10)

    # Bouton quitter
    bouton_quitter = tk.Button(
        fenetre,
        text="QUITTER",
        font=("Arial", 14, "bold"),
        width=25,
        bg="#C0392B",
        fg="white",
        command=fenetre.destroy
    )
    bouton_quitter.pack(pady=10)
