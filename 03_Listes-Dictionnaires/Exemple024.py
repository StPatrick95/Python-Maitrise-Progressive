etudiants = {
    "etudiant1":{
        "nom":"Alice",
        "age":20,
        "notes": [15, 18, 14, 16]
    },
    "etudiant2": {
        "nom":"bob",
        "age":22,
        "notes":[12, 13, 15, 11]
    }
}

for etudiant_id, info in etudiants.items():
    nom = info["nom"]
    notes = info["notes"]

    moyenne = sum(notes) / len(notes) if notes else 0
    print(f"Etudiant : {nom}, Moyenne : {moyenne:.2f}")