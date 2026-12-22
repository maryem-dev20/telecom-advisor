# Questions théoriques

## 1. IA générative ; LLM et Machine Learning classique
L'IA générative désigne les modèles capables de produire un contenu nouveau (texte, image, son, code) à partir des régularités apprises.
Un modèle de ML classique est généralement entraîné pour une tâche précise (classer, prédire une valeur), souvent sur des données structurées et de taille modérée. Un LLM est un réseau de neurones très grand, pré-entraîné sur d'immenses corpus de texte, qui réalise de nombreuses tâches à partir d'une simple instruction. Il demande beaucoup plus de calcul et ses réponses sont moins prévisibles.

## 2. Qu'est-ce qu'un LLM ?
Un Large Language Model est un modèle, le plus souvent de type Transformer, qui découpe le texte en tokens et prédit le token suivant en tenant compte du contexte. Exemples : GPT, Gemini, Claude, Llama, Mistral, Qwen.

## 3. Qu'est-ce que le RAG ?
Le RAG associe une recherche documentaire à un LLM : les passages pertinents sont retrouvés puis fournis au modèle avec la question. Il répond au fait que le LLM ignore les documents privés ou récents et peut inventer (hallucination). Il réduit ce risque sans le supprimer et permet de citer les sources.

## 4. Étapes d'une architecture RAG
1. Chargement et nettoyage des documents.
2. Découpage en chunks avec métadonnées.
3. Calcul des embeddings.
4. Stockage dans une base vectorielle.
5. Vectorisation de la question et recherche des chunks les plus proches.
6. Construction du prompt (instructions, contexte, question).
7. Génération de la réponse et affichage des sources.
