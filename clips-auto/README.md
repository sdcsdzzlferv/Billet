# Clips automatiques Content Rewards → YouTube Shorts, TikTok, Instagram Reels

Tu ne fais qu'une chose : appuyer sur **✅ Valider** ou **❌ Refuser** sur Telegram.

## Comment ça marche : 4 agents

| Agent | Rôle | Coût IA |
|---|---|---|
| 1. Chercheur | Récupère les campagnes Content Rewards et les classe : CPM, budget restant (écarte toute campagne dont plus de la moitié du budget est déjà payée, et les campagnes UGC), jours de budget restants, thème qui fait des vues, plateformes acceptées | 0 (simple calcul) |
| 2. Monteur | Télécharge les vidéos sources, les transcrit sur ton PC (Whisper), **choisit les meilleurs moments avec Claude**, puis rend chaque clip en vertical avec sous-titres et titre d'accroche | 1 appel IA par vidéo, environ 1 à 3 centimes |
| 3. Validateur | T'envoie chaque clip sur Telegram avec les boutons Valider et Refuser | 0 |
| 4. Publieur | Publie le clip validé sur les 3 plateformes via leurs API officielles, puis te renvoie les liens à soumettre sur Content Rewards | 0 |

Pour 30 clips par semaine, compte **moins de 0,50 € de tokens par semaine**. Tout le reste (transcription, montage) tourne gratuitement sur ton PC.

> Content Rewards n'a pas d'API pour soumettre les liens : le bot te les envoie prêts à copier-coller, avec le lien de la campagne. Ça prend environ 30 secondes par clip.

## Installation (une seule fois, environ 1 h, surtout pour créer les comptes)

### 1. Logiciels
- [Python 3.11+](https://www.python.org/downloads/) : coche « Add to PATH » pendant l'installation.
- ffmpeg : sur Windows, `winget install ffmpeg` ; sur Mac, `brew install ffmpeg`.
- Dans ce dossier :
  ```
  pip install -r requirements.txt
  copy config.example.yaml config.yaml      (Mac : cp)
  copy .env.example .env
  ```

### 2. Clés à mettre dans `.env`
| Clé | Où l'obtenir |
|---|---|
| `ANTHROPIC_API_KEY` | console.anthropic.com → API Keys (ajoute 5 € de crédit, ça dure des mois) |
| `APIFY_TOKEN` | apify.com → Settings → Integrations. C'est ce qui lit les campagnes Content Rewards (offre gratuite suffisante pour un passage par jour) |
| `TELEGRAM_BOT_TOKEN` | Sur Telegram, écris à **@BotFather** → `/newbot` |
| `TELEGRAM_CHAT_ID` | Envoie `/start` à ton bot, puis lance `python -m clipper telegram-id` |

### 3. Comptes de publication
- **YouTube** : sur console.cloud.google.com, crée un projet, active « YouTube Data API v3 », puis va dans Identifiants → ID client OAuth de type « Application de bureau ». Télécharge le JSON sous le nom `client_secret.json` dans ce dossier, puis lance `python -m clipper auth youtube`.
- **Instagram** : passe ton compte en **compte professionnel ou créateur** (Paramètres → Type de compte). Sur developers.facebook.com, crée une app de type « Business », ajoute le produit « Instagram » (API avec connexion Instagram), puis génère un jeton pour ton compte. Mets l'identifiant du compte et le jeton dans `.env`. Le jeton est renouvelé automatiquement.
- **TikTok** : sur developers.tiktok.com, crée une app, ajoute « Login Kit » et « Content Posting API » (avec Direct Post), puis renseigne l'adresse de redirection de `.env`. Lance `python -m clipper auth tiktok`.
  ⚠️ Tant que TikTok n'a pas validé ton app (demande d'« audit » dans le portail développeur), tes vidéos sont publiées **en privé**. Une fois l'audit accepté, mets `privacy_level: PUBLIC_TO_EVERYONE` dans `config.yaml`.

## Utilisation au quotidien
```
python -m clipper campagnes    # voir le classement des campagnes, sans rien produire
python -m clipper produire     # fabriquer les clips du jour et les recevoir sur Telegram
python -m clipper bot          # laisser tourner : publie dès que tu valides
```

**Pour que tout tourne seul (Windows)** : ouvre le Planificateur de tâches et crée 2 tâches :
1. `python -m clipper produire`, tous les jours à 9 h (dossier de démarrage : ce dossier) ;
2. `python -m clipper bot`, à l'ouverture de session.

Sur Mac, utilise `crontab -e` avec `0 9 * * * cd /chemin/clips-auto && python3 -m clipper produire`.

## Réglages utiles (`config.yaml`)
- `clips_per_run: 6` : un passage par jour donne environ 40 clips par semaine, et tu en refuses quelques-uns.
- `min_budget_left_ratio` (0.5), `min_cpm` (1 $), `min_days_left` (5) : tes critères pour juger qu'une campagne vaut le coup.
- `category_weights` : favorise les thèmes qui marchent pour toi.
- `layout: crop` : recadrage plein écran, idéal pour les podcasts filmés de face. `blur` garde l'image entière sur un fond flou.
- `campaigns.source: file` : remplis `campaigns.yaml` à la main si tu ne veux pas utiliser Apify.

## Si une campagne n'a pas de lien de contenu
Certaines campagnes donnent leurs vidéos via un dossier Google Drive ou Discord. Ajoute alors les liens (chaîne YouTube, Twitch, Kick, fichier Drive…) dans `sources.yaml` (modèle : `sources.example.yaml`).

## Ce qui fait des vues (intégré dans le système)
- **Les 2 premières secondes décident de tout** : l'IA démarre chaque clip sur la phrase la plus forte, et un titre d'accroche s'affiche 3 s.
- **Durée de 20 à 45 s** : c'est la zone qui marche le mieux d'après plusieurs études. Trop court, il faut 100 % de rétention ; trop long, les gens décrochent.
- **Sous-titres animés** : la plupart des vidéos sont regardées sans le son.
- **Des descriptions qui font commenter** : une question et des hashtags précis, pas de #fyp ni de « Saviez-vous que… ».
- **Le bon choix de campagne** : au moins 50 % du budget restant, au moins 1 $ pour 1000 vues, et assez de jours de budget. Un clip continue de faire des vues pendant des semaines, mais il n'est payé que tant qu'il reste du budget.
- **Le volume** : 3 à 5 clips par jour. Un seul clip à 300 000 vues rapporte plus que 50 clips à 2 000 vues, donc il faut multiplier les tentatives.
- **Ne jamais acheter de vues** : clips refusés et compte banni.

## Bon à savoir
- **Lis les règles de chaque campagne** : elles sont transmises à l'IA pour les descriptions, mais certaines marques interdisent la publication automatique, la musique, ou exigent une mention précise.
- Les plateformes peuvent limiter la portée des comptes qui publient beaucoup de contenus similaires : commence avec 3 à 5 clips par jour.
