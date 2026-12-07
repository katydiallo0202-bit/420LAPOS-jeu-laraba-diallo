
import tkinter as tk
from tkinter import messagebox

from accueil import creer_accueil
from version3 import lancer_jeu


# Creation de la fenetre principale
fenetre = tk.Tk()

fenetre.title("Cybersecurity Challenge")
fenetre.geometry("750x650")
fenetre.resizable(False, False)


# Action du bouton commencer
def commencer():

    # Supprimer le contenu de l'accueil
    for widget in fenetre.winfo_children():
        widget.destroy()

    # Lancer le jeu
    lancer_jeu(fenetre)


# Action du bouton informations
def informations():

    messagebox.showinfo(
        "Comment jouer ?",
        "Reponds aux 5 questions de cybersecurite.\n"
        "Chaque bonne reponse rapporte 20 points.\n"
        "Chaque mauvaise reponse fait apparaitre "
        "une partie du pendu.\n"
        "Apres 6 erreurs, la partie est terminee.\n"
        "Protege le reseau !"
    )


# Afficher l'accueil
creer_accueil(
    fenetre,
    commencer,
    informations
)


# Lancer le programme
fenetre.mainloop()
