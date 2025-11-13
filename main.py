from fastapi import FastAPI, Depends
from typing import List, Optional
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

# Beispiel-Daten: Rezeptdatenbank
recipes = [
    {
        "name": "Vegane Quinoa-Salat",
        "ingredients": ["Quinoa", "Tomaten", "Gurke", "Avocado"],
        "dietary_restrictions": ["vegan"],
        "rating": 4.5,
    },
    # Weitere Rezepte...
]

# Beispiel-Daten: Produktverfügbarkeit
product_availability = {
    "Quinoa": True,
    "Tomaten": True,
    "Gurke": True,
    "Avocado": True,
    "Fleisch": False,
}


# Funktion zur Prüfung der Verfügbarkeit
def check_availability(ingredients: List[str], product_availability: dict) -> bool:
    return all(ingredient in product_availability for ingredient in ingredients)


# Funktion zur Personalisierung des Menüs
def personalize_menu(
    customer_preferences: dict, product_availability: dict
) -> List[dict]:
    available_recipes = [
        recipe
        for recipe in recipes
        if check_availability(recipe["ingredients"], product_availability)
        and any(
            preference in recipe["ingredients"]
            for preference in customer_preferences["preferences"]
        )
    ]
    available_recipes.sort(key=lambda x: x["rating"], reverse=True)
    return available_recipes[:3]  # Top 3 Rezepte


# API-Endpunkt zur Personalisierung
@app.get("/personalize")
def personalize_menu_view(dietary: str, preferences: str):
    customer_preferences = {
        "dietary_restrictions": dietary,
        "preferences": [preferences.split(",")],
    }
    available_recipes = personalize_menu(customer_preferences, product_availability)
    return {"message": "Ihr personalisiertes Menü:", "recipes": available_recipes}
