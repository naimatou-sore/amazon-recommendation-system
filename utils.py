
import pandas as pd
import os

# chemin vers les images
IMAGES_PATH = "assets/images/"

# association categorie -> image
def get_image(categorie):
    images = {
        "Laptops": "laptops.jpg",
        "Phones": "phones.jpg",
        "Cameras": "cameras.jpg",
        "Headphones": "headphones.jpg",
        "TV & Display": "tv.jpg",
        "Storage": "storage.jpg",
        "Speakers": "speakers.jpg",
        "Networking": "networking.jpg",
        "Gaming": "gaming.jpg",
        "Wearables": "wearables.jpg",
        "Chargers & Cables": "chargers.jpg",
        "Power & Batteries": "batteries.jpg",
        "Printers & Scanners": "printers.jpg",
        "Smart Home": "smarthome.jpg",
        "Other Electronics": "electronics.jpg",
    }
    nom = images.get(categorie, "electronics.jpg")
    chemin = os.path.join(IMAGES_PATH, nom)
    return chemin

# calculer le pourcentage de reduction
def calcul_remise(prix_original, prix_remise):
    if prix_original > prix_remise and prix_original > 0:
        return round((1 - prix_remise / prix_original) * 100)
    return 0

# badge selon le score SVD
def get_badge(score):
    if score >= 4.5:
        return "🏆 Hautement recommandé"
    elif score >= 4.0:
        return "✅ Recommandé"
    else:
        return "👍 Suggéré"

# couleur du badge
def get_badge_color(score):
    if score >= 4.5:
        return "#FF9900"
    elif score >= 4.0:
        return "#00A650"
    else:
        return "#007EB9"

# icone par categorie
def get_icone(categorie):
    icones = {
        "Laptops": "💻",
        "Phones": "📱",
        "Cameras": "📷",
        "Headphones": "🎧",
        "TV & Display": "📺",
        "Storage": "💾",
        "Speakers": "🔊",
        "Networking": "📡",
        "Gaming": "🎮",
        "Wearables": "⌚",
        "Chargers & Cables": "🔌",
        "Power & Batteries": "🔋",
        "Printers & Scanners": "🖨️",
        "Smart Home": "🏠",
        "Other Electronics": "🔧",
    }
    return icones.get(categorie, "📦")
