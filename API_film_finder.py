import requests
import random


Cle_API = "fa673c33dd6f3d3c093ec65ba06241ca"
API_URL = "https://api.themoviedb.org/3"


def chercher_un_film(titre):
    url = f"{API_URL}/search/movie"
    paramètres = {
        "api_key": Cle_API,
        "query": titre,
        "language": "en-US", }

    response = requests.get(url, params=paramètres)
    data = response.json()
    if data["results"]:
        return data["results"][0]  # Retourne le premier film trouvé
    else:
        return None


def propose_un_film(annee_sortie, id_film):
    url = f"{API_URL}/discover/movie"
    paramètres = {
        "api_key": Cle_API,
        "language": "en-US",
        "primary_release_year": annee_sortie,
        "sort_by": "vote_average.desc",
        "vote_count.gte": 50,
        "with_runtime.gte": 60,
        "page": 1}

    response = requests.get(url, params=paramètres)
    # Retourne les 5 meilleurs films de l'année
    return response.json()["results"][:10]


while False:
    titre_film = input("""
    Choisissez un film : """)
    film = chercher_un_film(titre_film)
    date_sortie = film.get("release_date", "") if film else ""

    if titre_film == "non":
        print("Fin du programme.")
        break

    if film:
        annee_sortie = int(date_sortie.split("-")[0]) if date_sortie else None
        print(
            f"Film trouvé : {film['title']} ({annee_sortie})"
        )
    else:
        print("Film non trouvé.")

    if film:
        id_film = film["id"]
        date_sortie = film.get("release_date", "")
        annee_sortie = int(date_sortie.split("-")[0]) if date_sortie else None
        if annee_sortie:
            film_annee = propose_un_film(annee_sortie)
            film_sans_loriginal = [f for f in film_annee if f["id"] != id_film]
            print(f"Voici 3 excellents films de l'année {annee_sortie} : ")
            # affiche les 3 meilleurs films sans l'original
            for f in random.sample(film_sans_loriginal, k=3):
                print(f"""
                   {f['title']}""")
        else:
            print("Aucune date de sortie disponible pour ce film.")
    else:
        print("Aucun film trouvé pour le titre donné.")
