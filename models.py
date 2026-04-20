from datetime import date, datetime
import json


class Tache:

    PRIORITIES = ["haute", "moyenne", "basse"]
    CATEGORIES = ["lecture", "rédaction", "analyse", "réunion", "soumission", "autre"]

    def __init__(self, id, titre, description, date_limite, priorite, categorie):
        self.id = id
        self.titre = titre
        self.description = description
        self.date_limite = date_limite 
        self.priorite = priorite.lower()
        self.categorie = categorie.lower()
        self.terminee = False
        self.date_creation = date.today().isoformat()
        self.type = "tache"

    def marquer_terminee(self):
        self.terminee = True
        print(f"✅ Tâche '{self.titre}' marquée comme terminée.")

    def est_aujourdhui(self):
        return self.date_limite == date.today().isoformat()

    def est_en_retard(self):
        try:
            dl = datetime.strptime(self.date_limite, "%Y-%m-%d").date()
            return dl < date.today() and not self.terminee
        except ValueError:
            return False

    def afficher(self):
        statut = "✅ Terminée" if self.terminee else ("⚠️  En retard" if self.est_en_retard() else "🔲 En cours")
        print(f"""
  ┌─────────────────────────────────────────────────
  │ [{self.id}] {self.titre.upper()}  ({self.type.capitalize()})
  │ Description : {self.description}
  │ Date limite : {self.date_limite}
  │ Priorité    : {self.priorite.capitalize()}
  │ Catégorie   : {self.categorie.capitalize()}
  │ Statut      : {statut}
  └─────────────────────────────────────────────────""")

    def to_dict(self):
        return {
            "id": self.id,
            "type": self.type,
            "titre": self.titre,
            "description": self.description,
            "date_limite": self.date_limite,
            "priorite": self.priorite,
            "categorie": self.categorie,
            "terminee": self.terminee,
            "date_creation": self.date_creation,
        }

    @classmethod
    def from_dict(cls, data):
        obj = cls(
            id=data["id"],
            titre=data["titre"],
            description=data["description"],
            date_limite=data["date_limite"],
            priorite=data["priorite"],
            categorie=data["categorie"],
        )
        obj.terminee = data.get("terminee", False)
        obj.date_creation = data.get("date_creation", date.today().isoformat())
        return obj


class Publication(Tache):

    TYPES_PUB = ["article", "communication", "poster", "rapport", "autre"]

    def __init__(self, id, titre, description, date_limite, priorite, categorie,
                 type_publication="article", journal="", auteurs="", soumis=False):
        super().__init__(id, titre, description, date_limite, priorite, categorie)
        self.type_publication = type_publication
        self.journal = journal
        self.auteurs = auteurs
        self.soumis = soumis
        self.type = "publication"

    def soumettre(self):
        self.soumis = True
        self.marquer_terminee()
        print(f"📄 Publication '{self.titre}' soumise à '{self.journal}'.")

    def calculer_avancement(self):
        return 100 if self.soumis else (50 if self.terminee else 0)

    def afficher(self):
        super().afficher()
        print(f"  │ Type pub    : {self.type_publication.capitalize()}")
        print(f"  │ Journal/Conf: {self.journal or 'Non défini'}")
        print(f"  │ Auteurs     : {self.auteurs or 'Non définis'}")
        print(f"  │ Soumis      : {'Oui' if self.soumis else 'Non'}")
        print(f"  │ Avancement  : {self.calculer_avancement()}%")
        print("  └─────────────────────────────────────────────────")

    def to_dict(self):
        d = super().to_dict()
        d.update({
            "type_publication": self.type_publication,
            "journal": self.journal,
            "auteurs": self.auteurs,
            "soumis": self.soumis,
        })
        return d

    @classmethod
    def from_dict(cls, data):
        obj = cls(
            id=data["id"],
            titre=data["titre"],
            description=data["description"],
            date_limite=data["date_limite"],
            priorite=data["priorite"],
            categorie=data["categorie"],
            type_publication=data.get("type_publication", "article"),
            journal=data.get("journal", ""),
            auteurs=data.get("auteurs", ""),
            soumis=data.get("soumis", False),
        )
        obj.terminee = data.get("terminee", False)
        obj.date_creation = data.get("date_creation", date.today().isoformat())
        return obj


class Reunion(Tache):

    TYPES_REUNION = ["directeur", "comité de suivi", "séminaire", "autre"]

    def __init__(self, id, titre, description, date_limite, priorite, categorie,
                 type_reunion="directeur", lieu="", participants="", compte_rendu=""):
        super().__init__(id, titre, description, date_limite, priorite, categorie)
        self.type_reunion = type_reunion
        self.lieu = lieu
        self.participants = participants
        self.compte_rendu = compte_rendu
        self.type = "réunion"

    def ajouter_compte_rendu(self, texte):
        self.compte_rendu = texte
        print(f"📝 Compte-rendu ajouté pour '{self.titre}'.")

    def calculer_avancement(self):
        return 100 if self.terminee else 0

    def afficher(self):
        super().afficher()
        print(f"  │ Type réunion: {self.type_reunion.capitalize()}")
        print(f"  │ Lieu        : {self.lieu or 'Non défini'}")
        print(f"  │ Participants: {self.participants or 'Non définis'}")
        if self.compte_rendu:
            print(f"  │ Compte-rendu: {self.compte_rendu[:60]}...")
        print("  └─────────────────────────────────────────────────")

    def to_dict(self):
        d = super().to_dict()
        d.update({
            "type_reunion": self.type_reunion,
            "lieu": self.lieu,
            "participants": self.participants,
            "compte_rendu": self.compte_rendu,
        })
        return d

    @classmethod
    def from_dict(cls, data):
        obj = cls(
            id=data["id"],
            titre=data["titre"],
            description=data["description"],
            date_limite=data["date_limite"],
            priorite=data["priorite"],
            categorie=data["categorie"],
            type_reunion=data.get("type_reunion", "directeur"),
            lieu=data.get("lieu", ""),
            participants=data.get("participants", ""),
            compte_rendu=data.get("compte_rendu", ""),
        )
        obj.terminee = data.get("terminee", False)
        obj.date_creation = data.get("date_creation", date.today().isoformat())
        return obj


class Chapitre(Tache):
    def __init__(self, id, titre, description, date_limite, priorite, categorie,
                 numero_chapitre=1, nombre_pages_cible=0, nombre_pages_actuelles=0,
                 these_titre="Ma Thèse"):
        super().__init__(id, titre, description, date_limite, priorite, categorie)
        self.numero_chapitre = numero_chapitre
        self.nombre_pages_cible = nombre_pages_cible
        self.nombre_pages_actuelles = nombre_pages_actuelles
        self.these_titre = these_titre
        self.type = "chapitre"

    def mettre_a_jour_pages(self, pages):
        self.nombre_pages_actuelles = pages
        print(f"📖 Chapitre {self.numero_chapitre} mis à jour : {pages}/{self.nombre_pages_cible} pages.")

    def calculer_avancement(self):
        if self.terminee:
            return 100
        if self.nombre_pages_cible == 0:
            return 0
        return min(100, int((self.nombre_pages_actuelles / self.nombre_pages_cible) * 100))

    def afficher(self):
        super().afficher()
        pct = self.calculer_avancement()
        barre = "█" * (pct // 10) + "░" * (10 - pct // 10)
        print(f"  │ Chapitre N° : {self.numero_chapitre}")
        print(f"  │ Thèse       : {self.these_titre}")
        print(f"  │ Pages       : {self.nombre_pages_actuelles}/{self.nombre_pages_cible}")
        print(f"  │ Avancement  : [{barre}] {pct}%")
        print("  └─────────────────────────────────────────────────")

    def to_dict(self):
        d = super().to_dict()
        d.update({
            "numero_chapitre": self.numero_chapitre,
            "nombre_pages_cible": self.nombre_pages_cible,
            "nombre_pages_actuelles": self.nombre_pages_actuelles,
            "these_titre": self.these_titre,
        })
        return d

    @classmethod
    def from_dict(cls, data):
        obj = cls(
            id=data["id"],
            titre=data["titre"],
            description=data["description"],
            date_limite=data["date_limite"],
            priorite=data["priorite"],
            categorie=data["categorie"],
            numero_chapitre=data.get("numero_chapitre", 1),
            nombre_pages_cible=data.get("nombre_pages_cible", 0),
            nombre_pages_actuelles=data.get("nombre_pages_actuelles", 0),
            these_titre=data.get("these_titre", "Ma Thèse"),
        )
        obj.terminee = data.get("terminee", False)
        obj.date_creation = data.get("date_creation", date.today().isoformat())
        return obj


class These:

    def __init__(self, titre, doctorant, directeur, date_debut, date_soutenance_prevue):
        self.titre = titre
        self.doctorant = doctorant
        self.directeur = directeur
        self.date_debut = date_debut
        self.date_soutenance_prevue = date_soutenance_prevue
        self.chapitres = []  
        self.publications = [] 
        self.reunions = []    

    def ajouter_chapitre(self, chapitre):
        self.chapitres.append(chapitre)

    def ajouter_publication(self, pub):
        self.publications.append(pub)

    def ajouter_reunion(self, reunion):
        self.reunions.append(reunion)

    def calculer_avancement(self):
       
        if not self.chapitres:
            return 0
        total = sum(c.calculer_avancement() for c in self.chapitres)
        return int(total / len(self.chapitres))

    def afficher_resume(self):
        pct = self.calculer_avancement()
        barre = "█" * (pct // 5) + "░" * (20 - pct // 5)
        print(f"""
╔══════════════════════════════════════════════════════╗
║            RÉSUMÉ DE LA THÈSE                        ║
╠══════════════════════════════════════════════════════╣
║  Titre      : {self.titre[:36]:<36} ║
║  Doctorant  : {self.doctorant[:36]:<36} ║
║  Directeur  : {self.directeur[:36]:<36} ║
║  Début      : {self.date_debut:<36} ║
║  Soutenance : {self.date_soutenance_prevue:<36} ║
╠══════════════════════════════════════════════════════╣
║  Chapitres  : {len(self.chapitres):<3} | Publications: {len(self.publications):<3} | Réunions: {len(self.reunions):<3} ║
║  Avancement global : [{barre}] {pct}%  ║
╚══════════════════════════════════════════════════════╝""")

    def to_dict(self):
        return {
            "titre": self.titre,
            "doctorant": self.doctorant,
            "directeur": self.directeur,
            "date_debut": self.date_debut,
            "date_soutenance_prevue": self.date_soutenance_prevue,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            titre=data["titre"],
            doctorant=data["doctorant"],
            directeur=data["directeur"],
            date_debut=data["date_debut"],
            date_soutenance_prevue=data["date_soutenance_prevue"],
        )
