import numpy as np
import pandas as pd
from scipy.spatial.distance import pdist, squareform

class MoteurRecommandation:
    def __init__(self, donnees_utilisateurs):
        # Le constructeur initialise le moteur avec la base de données
        self.donnees = donnees_utilisateurs
        self.matrice_vecteurs = None
        self.matrice_similarite = None
        self.catalogue_contenu = {
            "technologie": "📖 Article : L'impact de l'IA générative",
            "musique": "🎵 Playlist : Les hits Afrobeat du moment",
            "fitness": "💪 Vidéo : Entraînement cardio en 15 min",
            "cuisine": "🍽️ Recette : Le secret d'un bon plat local"
        }

    def _vectoriser_profils(self):
        # Méthode privée (encapsulation) pour transformer les intérêts en nombres (0 ou 1)
        # Ex: [Tech, Musique, Cuisine] -> Si j'aime la tech et la cuisine = [1, 0, 1]
        pass 

    def entrainer_modele(self):
        # Application de SciPy (scipy.spatial.distance)
        self._vectoriser_profils()
        
        # pdist calcule la distance cosinus entre tous les vecteurs
        distances = pdist(self.matrice_vecteurs, metric='cosine')
        
        # On convertit la distance en similarité (1 - distance)
        self.matrice_similarite = 1 - squareform(distances)

    def recommander_pour(self, profil_cible):
        # 1. Logique conditionnelle (Basé sur le contenu)
        recos_directes = []
        for interet in profil_cible.interets:
            if interet in self.catalogue_contenu:
                recos_directes.append(self.catalogue_contenu[interet])

        # 2. Application de SciPy (Basé sur les comportements passés d'utilisateurs similaires)
        jumeau = self._trouver_utilisateur_similaire(profil_cible)
        recos_collaboratives = jumeau.historique_activites
        
        return recos_directes, recos_collaboratives