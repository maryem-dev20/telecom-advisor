# Telecom AI Advisor
    pip install -r requirements.txt
    # Gemini : créer un fichier .env contenant GOOGLE_API_KEY=votre_clé
    # ou Ollama (sans clé) : ollama pull llama3.2
    streamlit run app.py
Après modification des PDF ou de offres.csv, supprimer le dossier chroma_db.

Architecture : PDF → PyMuPDF → nettoyage → chunks (900/150) + métadonnées → embeddings HuggingFace → ChromaDB → recherche par opérateur → LLM → réponse et sources.

## Limites (à mentionner dans le rapport)
- offres.csv est une sélection saisie à la main (les tableaux PDF s'extraient mal). Vérifier les prix avec les PDF. Pass, roaming et une partie des services n'y figurent pas.
- Le catalogue Inwi fourni vise surtout les particuliers : aucune offre entreprise n'y a été relevée.
- Les prix Maroc Telecom du tableau sont ceux avec engagement 24 mois quand plusieurs durées existent.
- Le budget filtre le tableau ; les extraits de texte peuvent citer des offres plus chères.

## Captures à joindre
Lancer les trois scénarios (profil « entreprise » pour les 2 et 3) et capturer réponse et sources.
