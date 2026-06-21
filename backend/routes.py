from . import app
import os
import json
from flask import jsonify, request, make_response, abort, url_for  # noqa; F401

SITE_ROOT = os.path.realpath(os.path.dirname(__file__))
json_url = os.path.join(SITE_ROOT, "data", "pictures.json")
data: list = json.load(open(json_url))

######################################################################
# RETURN HEALTH OF THE APP
######################################################################
@app.route("/health")
def health():
    return jsonify(dict(status="OK")), 200

######################################################################
# COUNT THE NUMBER OF PICTURES
######################################################################
@app.route("/count")
def count():
    """return length of data"""
    if data:
        return jsonify(length=len(data)), 200

    return {"message": "Internal server error"}, 500

######################################################################
# GET ALL PICTURES
######################################################################
@app.route("/picture", methods=["GET"])
def get_pictures():
    """Retourne la liste complète des images au format JSON"""
    return jsonify(data), 200

######################################################################
# GET A PICTURE
######################################################################
@app.route("/picture/<int:id>", methods=["GET"])
def get_picture_by_id(id):
    """Recherche et retourne une image spécifique par son ID"""
    for picture in data:
        if picture.get("id") == id:
            return jsonify(picture), 200
            
    # Si l'ID n'existe pas dans la liste, on renvoie une erreur 404
    return jsonify({"message": "Picture not found"}), 404

######################################################################
# CREATE A PICTURE
######################################################################
@app.route("/picture", methods=["POST"])
def create_picture():
    """Crée une nouvelle entrée d'image si l'ID n'existe pas déjà"""
    new_picture = request.get_json()
    
    # Vérifier si une image avec le même ID existe déjà
    for picture in data:
        if picture.get("id") == new_picture.get("id"):
            # Formatage strict requis par la suite de tests automatisée
            return jsonify({"Message": f"picture with id {new_picture.get('id')} already present"}), 302

    # Ajouter la nouvelle image à la liste en mémoire
    data.append(new_picture)
    return jsonify(new_picture), 201

######################################################################
# UPDATE A PICTURE
######################################################################
@app.route("/picture/<int:id>", methods=["PUT"])
def update_picture(id):
    """Met à jour une image existante par son ID"""
    updated_picture = request.get_json()
    
    for i, picture in enumerate(data):
        if picture.get("id") == id:
            data[i] = updated_picture
            return jsonify(updated_picture), 200
            
    return jsonify({"message": "Picture not found"}), 404

######################################################################
# DELETE A PICTURE
######################################################################
@app.route("/picture/<int:id>", methods=["DELETE"])
def delete_picture(id):
    """Supprime une image par son ID"""
    for i, picture in enumerate(data):
        if picture.get("id") == id:
            data.pop(i)
            # Le protocole HTTP attend un retour vide (204 No Content) pour une suppression réussie
            return "", 204
            
    return jsonify({"message": "Picture not found"}), 404