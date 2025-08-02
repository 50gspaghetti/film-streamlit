import streamlit as st
from API_film_finder import chercher_un_film, propose_un_film
import random

st.title("Votre conseiller de films 🍿")
nom_film = st.text_input("Entrez le titre (anglais) d'un film")

if nom_film == "non":
    st.stop()  # stop le programme streamlit

if nom_film:
    film = chercher_un_film(nom_film)
    date_sortie = film.get("release_date", "") if film else ""

    if film:
        annee_sortie = int(date_sortie.split("-")[0]) if date_sortie else None
        st.write(f"✅ Film trouvé : {film['title']} ({annee_sortie})")

    else:
        st.error("Film non trouvé.")

    if film and annee_sortie:
        id_film = film["id"]
        film_annee = propose_un_film(annee_sortie, id_film)
        film_sans_loriginal = [f for f in film_annee if f["id"] != id_film]
        st.subheader(
            f"Voici quelques excellents films de l'année {annee_sortie} :")

        if len(film_sans_loriginal) >= 3:
            suggestions = random.sample(film_sans_loriginal, k=3)

        else:
            suggestions = film_sans_loriginal

        for f in suggestions:
            st.write(f"""
                     🎬 {f['title']}""")

    elif film:
        st.warning("Aucune date de sortie trouvée pour ce film.")
