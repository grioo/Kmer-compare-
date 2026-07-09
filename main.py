import os
from typing import List, Optional
from pydantic import BaseModel
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from auth import verify_admin_token

app = FastAPI(title="KmerCompare API", version="1.0.0")

app.mount("/static", StaticFiles(directory="."), name="static")
# --- 1. CONFIGURATION DE LA SÉCURITÉ (CORS) ---
# En production sur Render, l'API n'acceptera que les requêtes venant de ton site
ALLOWED_HOSTS = os.getenv("ALLOWED_HOSTS", "*").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_HOSTS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- 2. MODÈLES DE DONNÉES SIMULÉS (POUR LE CODE) ---
class OfferSchema(BaseModel):
    vendor_id: int
    vendor_name: str
    price: int
    warranty: Optional[str] = None

class ProductSchema(BaseModel):
    id: int
    title: str
    brand: str
    image_url: str
    offers: List[OfferSchema]

# Données de test (Ce qui simule ta base de données PostgreSQL)
DB_PRODUCTS = {
    105: ProductSchema(
        id=105,
        title="Samsung Galaxy S24 Ultra 256GB",
        brand="Samsung",
        image_url="https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?w=400",
        offers=[
            OfferSchema(vendor_id=1, vendor_name="Glotelho", price=650000, warranty="12 mois"),
            OfferSchema(vendor_id=2, vendor_name="Boutique Le Sommet (Akwa)", price=645000, warranty="6 mois")
        ]
    )
}

# --- 3. ROUTES PUBLIQUES (POUR LES UTILISATEURS DU SITE) ---

@app.get("/")
def home():
    return {"status": "Le moteur de KmerCompare tourne parfaitement !"}

# Récupérer les détails d'un produit et ses prix comparés
@app.get("/api/products/{product_id}", response_model=ProductSchema)
def get_product(product_id: int):
    if product_id not in DB_PRODUCTS:
        raise HTTPException(status_code=404, detail="Désolé, ce produit n'est pas disponible au Cameroun.")
    return DB_PRODUCTS[product_id]

# Route de redirection (Quand un utilisateur clique sur "Acheter")
@app.get("/redirect/{vendor_id}/{product_id}")
def redirect_to_vendor(vendor_id: int, product_id: int):
    # C'est ici que l'API enregistre le clic et retire 50 FCFA au portefeuille du marchand
    print(f"TRACKING : Clic enregistré pour le marchand #{vendor_id} sur le produit #{product_id}")
    
    # Simulation de la redirection vers le WhatsApp ou le site du marchand
    return {
        "message": "Redirection en cours...",
        "target_url": f"https://wa.me/237600000000?text=Bonjour, je souhaite acheter le produit {product_id}"
    }

# --- 4. ROUTES ADMINISTRATIVES SÉCURISÉES (RESERVÉES À TOI) ---
# Ces routes demandent le jeton de sécurité. Si tu n'es pas connecté, l'accès est bloqué.

@app.get("/api/admin/dashboard-stats")
def get_dashboard_stats(admin: dict = Depends(verify_admin_token)):
    return {
        "total_revenue_today": 12500,  # 250 clics x 50 F
        "total_clicks_today": 250,
        "active_vendors": 4
    }

@app.post("/api/admin/matching/approve")
def approve_product_matching(conflict_id: str, admin: dict = Depends(verify_admin_token)):
    print(f"ADMIN : Conflit {conflict_id} résolu. Les produits sont fusionnés.")
    return {"status": "success", "message": "Les offres ont été fusionnées avec succès."}

@app.post("/api/admin/matching/reject")
def reject_product_matching(conflict_id: str, admin: dict = Depends(verify_admin_token)):
    print(f"ADMIN : Conflit {conflict_id} rejeté. Un nouveau produit va être créé.")
    return {"status": "success", "message": "Les produits ont été séparés."}
