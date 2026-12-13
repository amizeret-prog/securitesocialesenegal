# Générateur de securitesocialesenegal.com

Le site est du HTML statique généré par `build.py` (Python 3, aucune dépendance) :

    cd _outils && python3 build.py      # régénère toutes les pages
    python3 images.py                   # régénère icônes et images de partage (Pillow)

- `articles.json` : les 326 articles de la loi n° 2026-19, extraits du Journal officiel n° 7932 (PDF vie-publique.sn, SHA-256 089cb374…0e0f).
- `fiches_*.py` : contenu des fiches. `outils_quiz.py` : calculateurs et quiz. `assets/app.js` : calculs.
- Règles de rédaction : pas de tiret cadratin, aucune phrase commençant par « Et » ou « Mais », chaque règle reliée à son article.
