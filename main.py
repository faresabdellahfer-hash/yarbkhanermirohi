import os
import sys
from datetime import date

from models import Tache, Publication, Reunion, Chapitre, These
from storage import (
    charger_taches, sauvegarder_taches, get_next_id,
    charger_these, sauvegarder_these
)


def clear():
    os.system("cls" if os.name == "nt" else "clear")

def pause():
    input("\n  Appuyez sur Entrée pour continuer...")

def titre_banner():
    print("""
╔══════════════════════════════════════════════════════════╗
║      🎓  GESTIONNAIRE DE TÂCHES — DOCTORANT  🎓          ║
╚══════════════════════════════════════════════════════════╝""")

def saisir_date(prompt="Date limite (YYYY-MM-DD) : "):
    while True:
        d = input(f"  {prompt}").strip()
        try:
            date.fromisoformat(d)
            return d
        except ValueError:
            print("  ❌ Format invalide. Utilisez YYYY-MM-DD (ex: 2025-06-30).")

def saisir_choix(options, prompt="Votre choix : "):
    opts = [o.lower() for o in options]
    print(f"  Options : {' | '.join(options)}")
    while True:
        c = input(f"  {prompt}").strip().lower()
        if c in opts:
            return c
        print(f"  ❌ Choix invalide. Options : {', '.join(options)}")

def saisir_entier(prompt, min_val=0, max_val=9999):
    while True:
        try:
            v = int(input(f"  {prompt}"))
            if min_val <= v <= max_val:
                return v
            print(f"  ❌ Entrez un nombre entre {min_val} et {max_val}.")
        except ValueError:
            print("  ❌ Entrez un nombre entier.")


def ajouter_tache(taches):
    clear()
    print("\n  ── AJOUTER UNE TÂCHE ──\n")
    print("  Type de tâche :")
    print("  [1] Tâche générale")
    print("  [2] Publication")
    print("  [3] Réunion")
    print("  [4] Chapitre de thèse")
    choix = saisir_entier("Votre choix (1-4) : ", 1, 4)

    titre = input("  Titre : ").strip()
    if not titre:
        print("  ❌ Le titre ne peut pas être vide.")
        return

    description = input("  Description : ").strip()
    date_limite = saisir_date()
    priorite = saisir_choix(["haute", "moyenne", "basse"], "Priorité : ")
    categorie = saisir_choix(
        ["lecture", "rédaction", "analyse", "réunion", "soumission", "autre"],
        "Catégorie : "
    )

    nid = get_next_id(taches)

    if choix == 1:
        tache = Tache(nid, titre, description, date_limite, priorite, categorie)

    elif choix == 2:
        type_pub = saisir_choix(["article", "communication", "poster", "rapport", "autre"], "Type de publication : ")
        journal = input("  Journal / Conférence : ").strip()
        auteurs = input("  Auteurs (séparés par virgule) : ").strip()
        tache = Publication(nid, titre, description, date_limite, priorite, categorie,
                            type_pub, journal, auteurs)

    elif choix == 3:
        type_r = saisir_choix(["directeur", "comité de suivi", "séminaire", "autre"], "Type de réunion : ")
        lieu = input("  Lieu : ").strip()
        participants = input("  Participants : ").strip()
        tache = Reunion(nid, titre, description, date_limite, priorite, categorie,
                        type_r, lieu, participants)

    elif choix == 4:
        num = saisir_entier("Numéro du chapitre : ", 1, 99)
        these_titre = input("  Titre de la thèse : ").strip() or "Ma Thèse"
        pages_cible = saisir_entier("Nombre de pages cible : ", 1, 500)
        pages_act = saisir_entier("Pages rédigées actuellement : ", 0, pages_cible)
        tache = Chapitre(nid, titre, description, date_limite, priorite, categorie,
                         num, pages_cible, pages_act, these_titre)

    taches.append(tache)
    sauvegarder_taches(taches)
    print(f"\n  ✅ Tâche [{nid}] '{titre}' ajoutée avec succès!")
    pause()


def supprimer_tache(taches):
    clear()
    print("\n  ── SUPPRIMER UNE TÂCHE ──\n")
    if not taches:
        print("  Aucune tâche à supprimer.")
        pause()
        return
    afficher_liste_courte(taches)
    nid = saisir_entier("ID de la tâche à supprimer (0 = annuler) : ", 0)
    if nid == 0:
        return
    for i, t in enumerate(taches):
        if t.id == nid:
            confirm = input(f"  Supprimer '{t.titre}' ? (o/n) : ").strip().lower()
            if confirm == "o":
                taches.pop(i)
                sauvegarder_taches(taches)
                print("  ✅ Tâche supprimée.")
            return
    print("  ❌ ID introuvable.")
    pause()


def afficher_toutes(taches):
    clear()
    print("\n  ── TOUTES LES TÂCHES ──\n")
    if not taches:
        print("  Aucune tâche enregistrée.")
    else:
        for t in taches:
            t.afficher()
    pause()

def afficher_liste_courte(taches):
    print(f"\n  {'ID':<4} {'Type':<12} {'Titre':<30} {'Date limite':<12} {'Priorité':<9} {'Statut'}")
    print("  " + "─" * 80)
    for t in taches:
        statut = "✅" if t.terminee else ("⚠️" if t.est_en_retard() else "🔲")
        print(f"  {t.id:<4} {t.type:<12} {t.titre[:29]:<30} {t.date_limite:<12} {t.priorite:<9} {statut}")
    print()


def afficher_par_priorite(taches):
    clear()
    print("\n  ── TÂCHES PAR PRIORITÉ ──\n")
    ordre = ["haute", "moyenne", "basse"]
    for p in ordre:
        groupe = [t for t in taches if t.priorite == p]
        if groupe:
            print(f"\n  🔴 Priorité {p.upper()} ({len(groupe)} tâche(s))")
            for t in groupe:
                t.afficher()
    if not taches:
        print("  Aucune tâche.")
    pause()


def afficher_par_categorie(taches):
    clear()
    print("\n  ── TÂCHES PAR CATÉGORIE ──\n")
    categories = sorted(set(t.categorie for t in taches))
    if not categories:
        print("  Aucune tâche.")
        pause()
        return
    for cat in categories:
        groupe = [t for t in taches if t.categorie == cat]
        print(f"\n  📂 {cat.upper()} ({len(groupe)} tâche(s))")
        for t in groupe:
            t.afficher()
    pause()


def afficher_aujourdhui(taches):
    clear()
    print(f"\n  ── TÂCHES DU JOUR ({date.today().isoformat()}) ──\n")
    aujourd = [t for t in taches if t.est_aujourdhui()]
    if not aujourd:
        print("  Aucune tâche à faire aujourd'hui. 🎉")
    else:
        for t in aujourd:
            t.afficher()
    pause()


def rechercher_tache(taches):
    clear()
    print("\n  ── RECHERCHER UNE TÂCHE ──\n")
    mot = input("  Mot-clé (titre ou description) : ").strip().lower()
    if not mot:
        return
    resultats = [t for t in taches if mot in t.titre.lower() or mot in t.description.lower()]
    if not resultats:
        print(f"  Aucune tâche trouvée pour '{mot}'.")
    else:
        print(f"\n  {len(resultats)} résultat(s) trouvé(s) :")
        for t in resultats:
            t.afficher()
    pause()


def marquer_terminee(taches):
    clear()
    print("\n  ── MARQUER UNE TÂCHE COMME TERMINÉE ──\n")
    en_cours = [t for t in taches if not t.terminee]
    if not en_cours:
        print("  Toutes les tâches sont déjà terminées! 🎉")
        pause()
        return
    afficher_liste_courte(en_cours)
    nid = saisir_entier("ID de la tâche (0 = annuler) : ", 0)
    if nid == 0:
        return
    for t in taches:
        if t.id == nid:
            t.marquer_terminee()
            if hasattr(t, "soumettre"):
                soumettre = input("  Marquer aussi comme soumise ? (o/n) : ").strip().lower()
                if soumettre == "o":
                    t.soumettre()
            if hasattr(t, "mettre_a_jour_pages") and t.nombre_pages_cible > 0:
                t.mettre_a_jour_pages(t.nombre_pages_cible)
            sauvegarder_taches(taches)
            pause()
            return
    print("  ❌ ID introuvable.")
    pause()


def afficher_stats(taches):
    clear()
    print("\n  ── STATISTIQUES ──\n")
    total = len(taches)
    terminees = sum(1 for t in taches if t.terminee)
    restantes = total - terminees
    en_retard = sum(1 for t in taches if t.est_en_retard())
    aujourd = sum(1 for t in taches if t.est_aujourdhui() and not t.terminee)

    print(f"  📊 Total des tâches     : {total}")
    print(f"  ✅ Tâches terminées     : {terminees}")
    print(f"  🔲 Tâches restantes     : {restantes}")
    print(f"  ⚠️  Tâches en retard     : {en_retard}")
    print(f"  📅 À faire aujourd'hui  : {aujourd}")

    if total > 0:
        pct = int((terminees / total) * 100)
        barre = "█" * (pct // 5) + "░" * (20 - pct // 5)
        print(f"\n  Progression globale : [{barre}] {pct}%\n")

    types = {}
    for t in taches:
        types[t.type] = types.get(t.type, 0) + 1
    if types:
        print("  Répartition par type :")
        for tp, cnt in sorted(types.items()):
            print(f"    • {tp.capitalize():<15} : {cnt}")
    pause()


def modifier_tache(taches):
    clear()
    print("\n  ── MODIFIER UNE TÂCHE ──\n")
    if not taches:
        print("  Aucune tâche à modifier.")
        pause()
        return
    afficher_liste_courte(taches)
    nid = saisir_entier("ID de la tâche à modifier (0 = annuler) : ", 0)
    if nid == 0:
        return

    tache = next((t for t in taches if t.id == nid), None)
    if not tache:
        print("  ❌ ID introuvable.")
        pause()
        return

    print(f"\n  Modification de : [{tache.id}] {tache.titre}")
    print("  (Laissez vide pour conserver la valeur actuelle)\n")

    nouveau_titre = input(f"  Titre [{tache.titre}] : ").strip()
    if nouveau_titre:
        tache.titre = nouveau_titre

    nouvelle_desc = input(f"  Description [{tache.description}] : ").strip()
    if nouvelle_desc:
        tache.description = nouvelle_desc

    print(f"  Date limite actuelle : {tache.date_limite}")
    changer_date = input("  Changer la date ? (o/n) : ").strip().lower()
    if changer_date == "o":
        tache.date_limite = saisir_date()

    print(f"  Priorité actuelle : {tache.priorite}")
    changer_prio = input("  Changer la priorité ? (o/n) : ").strip().lower()
    if changer_prio == "o":
        tache.priorite = saisir_choix(["haute", "moyenne", "basse"], "Nouvelle priorité : ")

    print(f"  Catégorie actuelle : {tache.categorie}")
    changer_cat = input("  Changer la catégorie ? (o/n) : ").strip().lower()
    if changer_cat == "o":
        tache.categorie = saisir_choix(
            ["lecture", "rédaction", "analyse", "réunion", "soumission", "autre"],
            "Nouvelle catégorie : "
        )

    if isinstance(tache, Chapitre):
        changer_pages = input("  Mettre à jour le nombre de pages actuelles ? (o/n) : ").strip().lower()
        if changer_pages == "o":
            tache.nombre_pages_actuelles = saisir_entier("  Pages actuelles : ", 0, tache.nombre_pages_cible or 9999)

    if isinstance(tache, Publication):
        nouveau_journal = input(f"  Journal/Conférence [{tache.journal}] : ").strip()
        if nouveau_journal:
            tache.journal = nouveau_journal

    if isinstance(tache, Reunion):
        nouveau_lieu = input(f"  Lieu [{tache.lieu}] : ").strip()
        if nouveau_lieu:
            tache.lieu = nouveau_lieu
        cr = input("  Ajouter/modifier un compte-rendu ? (o/n) : ").strip().lower()
        if cr == "o":
            texte = input("  Compte-rendu : ").strip()
            tache.compte_rendu = texte

    sauvegarder_taches(taches)
    print("\n  ✅ Tâche modifiée avec succès!")
    pause()


def afficher_these(taches):
    clear()
    these = charger_these()
    if not these:
        print("\n  Aucune thèse configurée. Voulez-vous en créer une ?")
        rep = input("  (o/n) : ").strip().lower()
        if rep != "o":
            return
        titre = input("  Titre de la thèse : ").strip()
        doctorant = input("  Nom du doctorant : ").strip()
        directeur = input("  Directeur de thèse : ").strip()
        date_debut = saisir_date("Date de début (YYYY-MM-DD) : ")
        date_sout = saisir_date("Date de soutenance prévue (YYYY-MM-DD) : ")
        these = These(titre, doctorant, directeur, date_debut, date_sout)
        sauvegarder_these(these)

    for t in taches:
        if isinstance(t, Chapitre):
            these.ajouter_chapitre(t)
        elif isinstance(t, Publication):
            these.ajouter_publication(t)
        elif isinstance(t, Reunion):
            these.ajouter_reunion(t)

    these.afficher_resume()
    pause()


MENU = """
  ╔════════════════════════════════════╗
  ║           MENU PRINCIPAL           ║
  ╠════════════════════════════════════╣
  ║  [1]  Ajouter une tâche            ║
  ║  [2]  Supprimer une tâche          ║
  ║  [3]  Afficher toutes les tâches   ║
  ║  [4]  Afficher par priorité        ║
  ║  [5]  Afficher par catégorie       ║
  ║  [6]  Tâches du jour               ║
  ║  [7]  Rechercher une tâche         ║
  ║  [8]  Marquer comme terminée       ║
  ║  [9]  Statistiques / Tâches restant║
  ║  [10] Modifier une tâche           ║
  ║  [11] Résumé de la thèse           ║
  ║  [0]  Quitter                      ║
  ╚════════════════════════════════════╝
"""

def main():
    taches = charger_taches()

    while True:
        clear()
        titre_banner()
        print(f"  📅 {date.today().isoformat()}  |  "
              f"Tâches restantes : {sum(1 for t in taches if not t.terminee)}")
        print(MENU)

        choix = input("  Votre choix : ").strip()

        if choix == "1":
            ajouter_tache(taches)
        elif choix == "2":
            supprimer_tache(taches)
        elif choix == "3":
            afficher_toutes(taches)
        elif choix == "4":
            afficher_par_priorite(taches)
        elif choix == "5":
            afficher_par_categorie(taches)
        elif choix == "6":
            afficher_aujourdhui(taches)
        elif choix == "7":
            rechercher_tache(taches)
        elif choix == "8":
            marquer_terminee(taches)
        elif choix == "9":
            afficher_stats(taches)
        elif choix == "10":
            modifier_tache(taches)
        elif choix == "11":
            afficher_these(taches)
        elif choix == "0":
            print("\n  👋 Au revoir et bon courage pour votre thèse!\n")
            sys.exit(0)
        else:
            print("  ❌ Choix invalide.")
            pause()


if __name__ == "__main__":
    main()
