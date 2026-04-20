from models import Tache, Publication, Reunion, Chapitre, These
from storage import sauvegarder_taches, sauvegarder_these
from datetime import date, timedelta

today = date.today().isoformat()
tomorrow = (date.today() + timedelta(days=1)).isoformat()
next_week = (date.today() + timedelta(days=7)).isoformat()
next_month = (date.today() + timedelta(days=30)).isoformat()
yesterday = (date.today() - timedelta(days=1)).isoformat()

taches = [
    Tache(1, "Lire l'article de Smith 2023",
          "Article sur les méthodes d'apprentissage automatique appliquées à la bioinformatique",
          next_week, "haute", "lecture"),

    Publication(2, "Rédiger article IEEE",
                "Soumettre l'article sur notre nouveau modèle de classification",
                next_month, "haute", "soumission",
                type_publication="article",
                journal="IEEE Transactions on Neural Networks",
                auteurs="Dupont A., Martin B., Kaci C."),

    Reunion(3, "Entretien avec directeur",
            "Point mensuel sur l'avancement de la thèse",
            tomorrow, "haute", "réunion",
            type_reunion="directeur",
            lieu="Bureau B204",
            participants="Prof. Hamdi, Moi"),

    Chapitre(4, "Rédiger Chapitre 2 - État de l'art",
             "Revue de la littérature sur les réseaux de neurones convolutifs",
             next_month, "haute", "rédaction",
             numero_chapitre=2,
             nombre_pages_cible=40,
             nombre_pages_actuelles=15,
             these_titre="Apprentissage Profond pour la Détection d'Anomalies"),

    Tache(5, "Analyser les résultats expérimentaux",
          "Analyser les données de l'expérience du mois dernier et préparer les graphiques",
          today, "moyenne", "analyse"),

    Chapitre(6, "Rédiger Introduction",
             "Introduction générale de la thèse",
             next_month, "moyenne", "rédaction",
             numero_chapitre=1,
             nombre_pages_cible=15,
             nombre_pages_actuelles=8,
             these_titre="Apprentissage Profond pour la Détection d'Anomalies"),

    Reunion(7, "Comité de suivi annuel",
            "Présentation de l'avancement devant le comité de suivi individuel",
            next_week, "haute", "réunion",
            type_reunion="comité de suivi",
            lieu="Salle de conférence A",
            participants="Prof. Hamdi, Prof. Benali, Dr. Saadaoui"),

    Tache(8, "Préparer présentation séminaire",
          "Préparer les slides pour le séminaire du laboratoire",
          yesterday, "basse", "autre"),
]

taches[0].marquer_terminee()

these = These(
    titre="Apprentissage Profond pour la Détection d'Anomalies dans les Systèmes Industriels",
    doctorant="Rania Belkacem",
    directeur="Prof. Kamel Hamdi",
    date_debut="2023-09-01",
    date_soutenance_prevue="2026-06-30",
)

sauvegarder_taches(taches)
sauvegarder_these(these)
print("✅ Données de démonstration créées avec succès!")
print(f"   {len(taches)} tâches ajoutées.")
