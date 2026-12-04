# Mails aux prestataires Nextcloud : installation et maintenance

## Avant d'envoyer

- **À compléter dans chaque mail** : tout ce qui est entre crochets `[...]`. Le même paragraphe de contexte figure dans tous les mails : remplissez-le une fois, puis recopiez-le.
- **Les quatre questions essentielles** (siège et équipe, délais garantis, accès au serveur, sauvegardes) figurent dans **tous** les mails, dans un encadré « Points essentiels » placé en tête. Ainsi, même un prestataire qui répond vite y répondra.
- **Trois familles de mails** :
  - **A. Prestataires locaux près de Rodez** : l'accent est mis sur le matériel, l'intervention sur site et leurs compétences Nextcloud et Linux (aucune référence trouvée).
  - **B. Spécialistes Nextcloud** : l'accent est mis sur la maintenance à distance, la sécurité des accès et la coopération avec un prestataire local.
  - **C. Hébergeurs en Nextcloud infogéré** : l'accent est mis sur l'offre, les tarifs, la localisation des données et la réversibilité.
- Chaque mail comporte aussi des **questions propres à l'entreprise**, qui portent sur ce qui reste à vérifier (siège, activité serveur, taille, etc.).
- Pour faciliter la comparaison, chaque mail demande une réponse **sous forme de devis détaillé**, poste par poste.

### Paragraphe de contexte commun (à compléter une fois)

> Nous sommes [Nom de l'entreprise], une PME de [N] personnes basée à [ville], près de Rodez (Aveyron). Nous souhaitons mettre en place Nextcloud pour [le partage et la synchronisation de fichiers / les agendas et contacts / l'édition collaborative de documents / la visioconférence — à adapter]. Le volume de données à reprendre est d'environ [X] Go/To, actuellement stocké sur [serveur de fichiers / NAS / Google Drive / OneDrive…]. Nous disposons déjà d'un VPN [et d'un annuaire Active Directory / LDAP — à adapter]. Nous n'avons pas encore arrêté le mode d'hébergement : serveur dans nos locaux ou serveur loué chez un hébergeur français.

---

# A. Prestataires locaux près de Rodez

## 1. XEFI, agence de Rodez (Sébazac-Concourès)

**Objet :** Demande d'informations et de devis : installation et maintenance d'un serveur Nextcloud

Bonjour,

[Paragraphe de contexte commun]

Votre agence de Sébazac-Concourès nous a été signalée comme interlocuteur unique pour l'informatique des entreprises. Avant de vous demander un devis, nous aimerions mieux comprendre votre manière de travailler sur un projet de ce type.

**Points essentiels**
1. Votre agence de Rodez dispose-t-elle de ses propres techniciens ? Combien sont-ils, et l'équipe qui interviendrait sur un serveur Linux et Nextcloud est-elle locale ou basée dans une autre agence XEFI ?
2. Quels délais d'intervention garantissez-vous par contrat (SLA), à distance et sur site ? Selon quelles plages horaires ?
3. Comment accéderiez-vous à notre serveur (VPN, bastion, outil de prise en main à distance) ? Les comptes sont-ils nominatifs et protégés par une double authentification ? Les connexions sont-elles journalisées, et pouvons-nous consulter ces journaux ?
4. Qui réalise les sauvegardes, où sont-elles stockées (sur site, hors site, dans quel pays), sont-elles chiffrées, et qui peut lancer une restauration ?

**Compétences et références**
5. Avez-vous déjà installé et maintenu Nextcloud, ou à défaut des serveurs Linux, chez des clients ? Pouvez-vous nous indiquer une ou deux références comparables ?
6. Ce type de projet serait-il traité par l'agence de Rodez, par un pôle spécialisé du réseau XEFI ou par un sous-traitant ?

**Installation**
7. Commencez-vous par un audit de l'existant (réseau, postes, données, sécurité) ? Est-il facturé ?
8. Pouvez-vous fournir le serveur ? Dans ce cas, quelle configuration recommanderiez-vous (disques en RAID, onduleur, garantie constructeur et durée) ?
9. Que comprendrait l'installation : système, Nextcloud, base de données, certificat HTTPS, intégration à notre annuaire, migration des données, configuration des postes et des mobiles ?
10. Proposez-vous une formation des utilisateurs et de la personne référente en interne ?
11. Quelle documentation nous remettriez-vous à la fin (schéma, mots de passe sous séquestre, procédures) ?
12. Quel délai prévoir entre la commande et la mise en service ?

**Maintenance**
13. Que comprend votre contrat de maintenance : mises à jour du système et de Nextcloud (à quelle fréquence, et sont-elles testées avant d'être appliquées ?), supervision, vérification des sauvegardes, support aux utilisateurs ?
14. En cas de panne matérielle (un disque par exemple), qui la détecte, qui commande la pièce et dans quel délai le serveur est-il réparé ?
15. Comment le contrat est-il facturé : forfait mensuel, banque d'heures, à l'intervention ? Les déplacements sont-ils facturés en plus ?
16. Quelle est la durée d'engagement, et quelles sont les conditions de résiliation ?
17. Si nous arrêtons la collaboration, comment se passe la réversibilité (remise des accès, de la documentation, des sauvegardes) ?

**Sécurité et cadre juridique**
18. Signez-vous un accord de sous-traitance au sens du RGPD (article 28) ? Disposez-vous d'une assurance responsabilité civile professionnelle couvrant ce type de prestation ?

**Organisation mixte**
19. Si la partie logicielle Nextcloud était confiée à un prestataire spécialisé à distance, accepteriez-vous d'assurer uniquement la partie matérielle et les interventions sur site ? Comment organiseriez-vous la coordination ?

Pourriez-vous nous adresser vos réponses accompagnées d'un devis détaillé, poste par poste (installation d'un côté, maintenance annuelle de l'autre) ? Nous sommes également disponibles pour un rendez-vous dans nos locaux.

Bien cordialement,
[Votre nom]
[Fonction] – [Nom de l'entreprise]
[Téléphone]

---

## 2. NowTeam, Rodez

**Objet :** Infogérance d'un serveur Nextcloud : installation et maintenance

Bonjour,

[Paragraphe de contexte commun]

Nous avons vu que vous proposez des contrats d'infogérance et de maintenance dans l'Aveyron. Nous aimerions savoir si vous pouvez prendre en charge un projet Nextcloud, et comment.

**Points essentiels**
1. Votre agence de Rodez dispose-t-elle de techniciens sur place ? Combien sont-ils, et l'expertise Linux et Nextcloud se trouve-t-elle à Rodez ou dans une autre agence du groupe ?
2. Quels délais d'intervention garantissez-vous par contrat (SLA), à distance et sur site ? Selon quelles plages horaires ? Proposez-vous une astreinte ?
3. Comment accéderiez-vous à notre serveur ? Les comptes sont-ils nominatifs, avec double authentification ? Les accès sont-ils tracés, et pouvons-nous consulter ces traces ?
4. Qui réalise les sauvegardes, où sont-elles stockées, sont-elles chiffrées, et qui peut restaurer des données ?

**Compétences**
5. Avez-vous déjà déployé Nextcloud (ou une solution équivalente sous Linux) chez un client ? Pouvez-vous nous donner une référence ?
6. Une partie du travail serait-elle sous-traitée ?

**Installation**
7. Comment se déroule votre audit initial, et est-il facturé ?
8. Fournissez-vous le serveur et l'onduleur ? Quelle configuration et quelle garantie matérielle proposeriez-vous ?
9. Que comprend l'installation : Nextcloud, certificats, intégration à l'annuaire, migration des données, clients sur postes et mobiles, formation ?
10. Quelle documentation nous serait remise ?
11. Quel est le délai de mise en service ?

**Maintenance**
12. Que comprend votre contrat d'infogérance pour ce serveur : mises à jour (fréquence, tests préalables), supervision, alertes, contrôle des sauvegardes, support aux utilisateurs ?
13. Comment est gérée une panne matérielle (diagnostic, pièces, délai de remise en service) ?
14. Quel est votre mode de tarification (forfait par poste ou par serveur, banque d'heures) ? Les déplacements sont-ils inclus ?
15. Quelle durée d'engagement, quelles conditions de résiliation et quelles modalités de réversibilité ?
16. Signez-vous un accord de sous-traitance RGPD ? Êtes-vous assurés en responsabilité civile professionnelle ?

**Organisation mixte**
17. Accepteriez-vous de vous occuper uniquement du matériel et des interventions sur site, si un spécialiste Nextcloud gère le logiciel à distance ?

Merci de nous transmettre vos réponses et un devis distinguant installation et maintenance annuelle. Un rendez-vous sur place nous conviendrait aussi.

Bien cordialement,
[Votre nom]
[Fonction] – [Nom de l'entreprise]
[Téléphone]

---

## 3. Aveyron-net, Lassouts

**Objet :** Installation et maintenance d'un serveur Nextcloud pour notre entreprise

Bonjour,

[Paragraphe de contexte commun]

Nous avons vu que vous proposez aux entreprises l'installation de serveurs et des contrats de maintenance. Nous aimerions savoir si notre projet correspond à votre activité.

**Points essentiels**
1. Votre structure est-elle basée à Lassouts ? Combien de personnes compte-t-elle, et qui interviendrait concrètement chez nous ? Qui vous remplace en cas d'absence ou de congés ?
2. Quels délais d'intervention pouvez-vous garantir par écrit, à distance et sur site ?
3. Comment accéderiez-vous à notre serveur à distance ? Les accès seraient-ils nominatifs, protégés et tracés ?
4. Qui réaliserait les sauvegardes, où seraient-elles stockées, et qui pourrait restaurer les données ?

**Compétences**
5. Avez-vous déjà installé des serveurs Linux, et plus précisément Nextcloud ? Pouvez-vous citer une référence ?

**Installation**
6. Feriez-vous un audit de l'existant avant le devis ?
7. Pouvez-vous fournir le serveur et l'onduleur ? Avec quelle garantie ?
8. Que comprendrait l'installation : Nextcloud, sécurisation, HTTPS, migration des données, configuration des postes, formation ?
9. Quelle documentation nous remettriez-vous ?
10. Dans quel délai pourriez-vous intervenir ?

**Maintenance**
11. Que comprendrait votre contrat de maintenance (mises à jour, surveillance du serveur, contrôle des sauvegardes, assistance aux utilisateurs) ?
12. Comment est-il facturé (forfait, à l'heure, déplacements) ? Pour quelle durée d'engagement ?
13. En cas de panne d'un disque ou du serveur, comment procéderiez-vous et en combien de temps ?
14. Si le contrat s'arrête, nous remettriez-vous tous les accès et la documentation ?
15. Êtes-vous assuré en responsabilité civile professionnelle ? Pouvez-vous signer un engagement de confidentialité ou un accord RGPD ?

**Organisation mixte**
16. Seriez-vous d'accord pour travailler en complément d'un prestataire spécialisé Nextcloud, en vous chargeant du matériel et des interventions sur site ?

Merci de nous faire part de vos réponses et, si possible, d'un devis distinguant installation et maintenance.

Bien cordialement,
[Votre nom]
[Fonction] – [Nom de l'entreprise]
[Téléphone]

---

## 4. Sica informatique, Rodez

**Objet :** Projet de serveur Nextcloud : installation et maintenance

Bonjour,

[Paragraphe de contexte commun]

Nous recherchons un prestataire de proximité à Rodez, et votre activité de conseil et de maintenance nous intéresse.

**Points essentiels**
1. Où se trouvent vos locaux, et combien de techniciens comptez-vous ? Qui interviendrait chez nous, et qui prend le relais en cas d'absence ?
2. Quels délais d'intervention pouvez-vous garantir par contrat, à distance et sur site ?
3. Comment accéderiez-vous à notre serveur à distance ? Avec quels comptes, quelle protection et quelle traçabilité ?
4. Qui réaliserait les sauvegardes, où seraient-elles stockées, et qui pourrait restaurer les données ?

**Compétences**
5. Intervenez-vous sur des serveurs Linux ? Avez-vous déjà installé Nextcloud ou une solution comparable ? Une référence serait la bienvenue.

**Installation**
6. Proposez-vous un audit préalable, et à quel coût ?
7. Fournissez-vous le matériel (serveur, disques, onduleur) ? Avec quelle garantie ?
8. Quelles étapes comprendrait l'installation (Nextcloud, sécurisation, migration des données, configuration des postes, formation) ?
9. Quelle documentation nous serait remise, et dans quel délai pourriez-vous réaliser l'installation ?

**Maintenance**
10. Que comprendrait le contrat de maintenance : mises à jour, surveillance, contrôle des sauvegardes, assistance ?
11. Quels sont vos tarifs (forfait, taux horaire, déplacement) et la durée d'engagement ?
12. Comment gérez-vous une panne matérielle (pièces en stock, délai) ?
13. Comment se passe la fin d'un contrat (remise des accès et de la documentation) ?
14. Disposez-vous d'une assurance responsabilité civile professionnelle ? Pouvez-vous signer un accord de confidentialité ou de sous-traitance RGPD ?

**Organisation mixte**
15. Accepteriez-vous de prendre en charge uniquement le matériel et le dépannage sur site, en coordination avec un spécialiste Nextcloud à distance ?

Merci de nous transmettre vos réponses, avec si possible un devis séparant installation et maintenance.

Bien cordialement,
[Votre nom]
[Fonction] – [Nom de l'entreprise]
[Téléphone]

---

## 5. Inforsud, Bozouls

**Objet :** Question sur vos services : installation et maintenance d'un serveur Nextcloud

Bonjour,

[Paragraphe de contexte commun]

Nous recherchons un prestataire proche de Rodez. Nous n'avons pas trouvé d'informations précises sur votre activité serveur, d'où ce premier message.

**Question préalable**
1. Proposez-vous l'installation et la maintenance de serveurs pour les entreprises, en particulier de serveurs Linux ? Si ce n'est pas votre activité, pourriez-vous nous orienter vers l'un de vos partenaires ?

**Points essentiels**
2. Votre équipe technique est-elle basée à Bozouls ? Combien de personnes interviendraient sur un projet comme le nôtre ?
3. Quels délais d'intervention garantissez-vous par contrat, à distance et sur site ?
4. Comment accéderiez-vous à notre serveur à distance ? Les accès seraient-ils nominatifs, protégés et tracés ?
5. Qui réaliserait les sauvegardes, où seraient-elles stockées, et qui pourrait restaurer les données ?

**Si vous proposez ce service**
6. Avez-vous une expérience de Nextcloud ? Une référence ?
7. Fournissez-vous le matériel (serveur, onduleur), avec quelle garantie ?
8. Que comprendrait l'installation (audit, Nextcloud, migration des données, postes, formation, documentation) et dans quel délai ?
9. Que comprendrait la maintenance (mises à jour, supervision, sauvegardes, assistance) ? À quel tarif, pour quelle durée d'engagement ?
10. Comment traiteriez-vous une panne matérielle ?
11. Comment se passe la réversibilité en fin de contrat ?
12. Pouvez-vous signer un accord de sous-traitance RGPD ? Êtes-vous assurés en responsabilité civile professionnelle ?
13. Accepteriez-vous de travailler en complément d'un prestataire Nextcloud spécialisé, en vous chargeant du matériel et des interventions sur site ?

Merci d'avance pour votre retour.

Bien cordialement,
[Votre nom]
[Fonction] – [Nom de l'entreprise]
[Téléphone]

---

# B. Spécialistes Nextcloud

## 6. Leviia

**Objet :** Nextcloud pour une PME de [N] utilisateurs : votre offre convient-elle ?

Bonjour,

[Paragraphe de contexte commun]

Nous savons que vous êtes spécialisés dans les déploiements Nextcloud à grande échelle. Avant d'aller plus loin, nous voudrions savoir si vous accompagnez aussi des structures de notre taille.

**Question préalable**
1. Travaillez-vous avec des PME de [N] utilisateurs ? Avez-vous un minimum d'utilisateurs, de volume ou de budget ?

**Points essentiels**
2. Où se trouvent votre siège et votre équipe technique ? Le support est-il assuré en France, en français ?
3. Quels délais garantissez-vous par contrat (SLA) : délai de prise en charge, délai de résolution selon la gravité, disponibilité du service ? Pouvez-vous intervenir sur site, directement ou par un partenaire proche de Rodez ?
4. Qui, chez vous, a accès à nos données et à l'administration ? Comment ces accès sont-ils contrôlés et tracés ? Les données sont-elles chiffrées, et qui détient les clés ?
5. Comment fonctionnent les sauvegardes : fréquence, durée de conservation, répartition entre vos trois centres de données ? Pouvons-nous demander nous-mêmes une restauration (un fichier, un utilisateur, tout le service), et est-elle facturée ?

**Hébergement et installation**
6. Proposez-vous uniquement votre cloud, ou aussi une installation sur un serveur dans nos locaux ?
7. Notre instance serait-elle dédiée ou mutualisée ? Quelles certifications avez-vous (ISO 27001, HDS, SecNumCloud…) ?
8. Que comprend la mise en service : nom de domaine personnalisé, connexion à notre annuaire ou SSO, migration des données existantes, formation ?
9. Quelles applications sont disponibles (édition en ligne Collabora ou OnlyOffice, Talk, agendas…) ? Pouvons-nous en ajouter ?

**Maintenance**
10. Comment sont gérées les mises à jour majeures de Nextcloud ? Sommes-nous prévenus, et peuvent-elles être reportées ?
11. Quelle supervision assurez-vous, et selon quelles plages horaires ?
12. Quel accès administrateur aurons-nous ?

**Tarifs et contrat**
13. Quels sont vos tarifs (par utilisateur, par To, frais de mise en service) et la durée d'engagement ?
14. Signez-vous un accord de sous-traitance RGPD ?
15. En cas de départ, comment récupérons-nous nos données (format, délai, coût), et sous quel délai sont-elles supprimées chez vous ?

Merci de nous indiquer si notre projet vous intéresse et, le cas échéant, de nous transmettre une proposition détaillée.

Bien cordialement,
[Votre nom]
[Fonction] – [Nom de l'entreprise]
[Téléphone]

---

## 7. Evolix

**Objet :** Installation et infogérance Nextcloud : demande d'informations

Bonjour,

[Paragraphe de contexte commun]

Votre statut de partenaire Gold Nextcloud et votre infrastructure en France nous ont conduits vers vous. Nous envisageons une maintenance à distance par un spécialiste, et peut-être un prestataire local pour le matériel.

**Points essentiels**
1. Où se trouvent votre siège et vos équipes techniques ? Le support est-il assuré en interne ?
2. Quels délais garantissez-vous par contrat (SLA) : prise en charge, résolution, disponibilité ? Existe-t-il une astreinte en dehors des heures ouvrées ?
3. Pour un serveur installé chez nous, comment y accéderiez-vous (via notre VPN, un bastion, des clés SSH nominatives) ? Les connexions et les actions sont-elles tracées, et pouvons-nous consulter ces traces ? Qui chez vous aurait accès à nos données ?
4. Qui réalise les sauvegardes, où sont-elles stockées (chez nous, chez vous, ailleurs), sont-elles chiffrées, sont-elles testées, et qui peut lancer une restauration ?

**Mode d'hébergement**
5. Installez-vous et infogérez-vous Nextcloud sur un serveur situé dans nos locaux, ou seulement dans vos centres de données de Marseille et Paris ? Quelle option nous conseilleriez-vous, et pourquoi ?
6. Si l'instance est chez vous : est-elle dédiée ? Quelles certifications avez-vous ?

**Installation**
7. Comment se déroule le projet : audit, dimensionnement, installation, intégration à l'annuaire ou au SSO, migration des données, formation ?
8. Utilisez-vous la version Community ou une souscription Nextcloud Enterprise ? Qu'est-ce que cela change pour nous ?
9. Quelles applications installez-vous (Collabora ou OnlyOffice, Talk…) ?
10. Quelle documentation nous serait remise, et quel est le délai de mise en service ?

**Maintenance**
11. Que comprend votre infogérance : mises à jour (fréquence, tests préalables, fenêtres de maintenance), supervision 24/7 ou en heures ouvrées, gestion de la sécurité, support aux utilisateurs ou seulement à l'administrateur ?
12. Pour un serveur chez nous : en cas de panne matérielle, avez-vous un partenaire dans l'Aveyron ? Accepteriez-vous de travailler avec notre prestataire local ?

**Tarifs et contrat**
13. Quel est votre mode de tarification (mise en service, forfait mensuel, au temps passé) ? Quelle durée d'engagement ?
14. Signez-vous un accord de sous-traitance RGPD ?
15. Comment se passe la réversibilité si nous changeons de prestataire ?

Merci de nous transmettre vos réponses et une proposition chiffrée.

Bien cordialement,
[Votre nom]
[Fonction] – [Nom de l'entreprise]
[Téléphone]

---

## 8. Forget About IT

**Objet :** Déploiement et infogérance Nextcloud : demande de proposition

Bonjour,

[Paragraphe de contexte commun]

Nous avons vu que vous prenez en charge le déploiement et l'infogérance de Nextcloud, y compris l'intégration SSO ou LDAP, la migration des données et la formation. Cela correspond à nos besoins.

**Points essentiels**
1. Où se trouvent votre siège et votre équipe technique ? Combien de personnes compte-t-elle ? Le support est-il assuré par vos équipes en France ?
2. Quels délais garantissez-vous par contrat (SLA), à distance, et sur site si vous le proposez ? Selon quelles plages horaires ?
3. Comment accéderiez-vous à notre serveur (VPN existant, bastion, comptes nominatifs, double authentification) ? Les accès sont-ils tracés, et pouvons-nous consulter les journaux ?
4. Qui réalise les sauvegardes, où sont-elles stockées, sont-elles chiffrées et testées régulièrement, et qui peut restaurer ?

**Mode d'hébergement**
5. Intervenez-vous sur un serveur situé dans nos locaux, sur un serveur loué, ou les deux ? Que nous conseillez-vous pour notre taille ?
6. Si vous hébergez : chez quel hébergeur, dans quels centres de données ? L'instance est-elle dédiée ?

**Installation**
7. Comment se déroule le projet, étape par étape (audit, dimensionnement, installation, intégration à notre annuaire ou au SSO, migration, formation) ? Quels sont les délais ?
8. Comment se déroule la migration de nos données existantes ? Faut-il prévoir une interruption de service ?
9. Quelle formation proposez-vous : pour les utilisateurs, pour l'administrateur interne, sur site ou à distance ?
10. Quelle documentation nous remettez-vous ?

**Maintenance**
11. Que comprend l'infogérance : mises à jour (fréquence, tests, fenêtres de maintenance), supervision, correctifs de sécurité, support aux utilisateurs ?
12. Pour un serveur dans nos locaux, qui intervient en cas de panne matérielle ? Avez-vous un partenaire près de Rodez, ou travailleriez-vous avec notre prestataire local ?

**Tarifs et contrat**
13. Quels sont vos tarifs (installation, abonnement mensuel, prestations hors forfait) et la durée d'engagement ?
14. Signez-vous un accord de sous-traitance RGPD ? Êtes-vous assurés en responsabilité civile professionnelle ?
15. Comment se passe la réversibilité en fin de contrat ?
16. Pouvez-vous nous donner une ou deux références de PME clientes ?

Merci de nous transmettre une proposition détaillée.

Bien cordialement,
[Votre nom]
[Fonction] – [Nom de l'entreprise]
[Téléphone]

---

## 9. Axess

**Objet :** Intégration et maintenance Nextcloud : proposez-vous toujours ce service ?

Bonjour,

[Paragraphe de contexte commun]

Nous avons trouvé une page présentant votre activité d'intégrateur certifié Nextcloud, mais elle semble ancienne.

**Questions préalables**
1. Proposez-vous toujours l'intégration, l'hébergement et la maintenance de Nextcloud ? Votre certification ou partenariat Nextcloud est-il toujours en vigueur ?
2. Où se trouvent votre siège et votre équipe technique ?

**Points essentiels**
3. Quels délais garantissez-vous par contrat (SLA), à distance et éventuellement sur site ?
4. Comment accédez-vous aux serveurs de vos clients ? Les accès sont-ils nominatifs, protégés et tracés ?
5. Qui réalise les sauvegardes, où sont-elles stockées, et qui peut restaurer ?

**Si vous proposez toujours ce service**
6. Intervenez-vous sur un serveur dans nos locaux, ou uniquement sur votre hébergement ? Où se trouve-t-il ?
7. Comment se déroule l'installation (audit, intégration à l'annuaire, migration, formation, documentation) et dans quel délai ?
8. Que comprend la maintenance (mises à jour, supervision, support) ? Selon quelles plages horaires ?
9. En cas de panne matérielle chez nous, qui intervient ? Travailleriez-vous avec un prestataire local ?
10. Quels sont vos tarifs, la durée d'engagement et les conditions de sortie ?
11. Signez-vous un accord de sous-traitance RGPD ?

Merci d'avance pour votre retour.

Bien cordialement,
[Votre nom]
[Fonction] – [Nom de l'entreprise]
[Téléphone]

---

## 10. Mise Sur Orbite

**Objet :** Nextcloud infogéré : demande d'informations pour une PME

Bonjour,

[Paragraphe de contexte commun]

En tant que partenaire Gold Nextcloud proposant un hébergement infogéré en France, vous correspondez à ce que nous recherchons pour la maintenance à distance.

**Points essentiels**
1. Où se trouvent votre siège et votre équipe technique ? Le support est-il assuré en interne et en français ?
2. Quels délais garantissez-vous par contrat (SLA) : prise en charge, résolution, disponibilité du service ?
3. Qui chez vous a accès à nos données et à l'administration ? Comment ces accès sont-ils contrôlés et tracés ? Les données sont-elles chiffrées ?
4. Comment fonctionnent les sauvegardes : fréquence, durée de conservation, lieu de stockage (distinct du serveur principal ?), tests de restauration ? Qui peut demander une restauration, et est-elle facturée ?

**Hébergement**
5. Chez quel hébergeur se trouvent vos serveurs virtuels, et dans quelles villes ? Disposent-ils de certifications ?
6. Le serveur virtuel serait-il dédié à notre entreprise ? Comment évoluent les ressources si nos besoins augmentent ?
7. Intervenez-vous aussi sur des serveurs installés chez le client ?

**Installation**
8. Que comprend la mise en service : nom de domaine personnalisé, intégration à notre annuaire ou SSO, migration de nos données, applications (Collabora ou OnlyOffice, Talk…), formation ?
9. Quel est le délai de mise en service ?

**Maintenance**
10. Comment gérez-vous les mises à jour (mineures et majeures) ? Sommes-nous prévenus ?
11. Que couvre la supervision, et selon quels horaires ?
12. Le support s'adresse-t-il à tous nos utilisateurs, ou seulement à un référent ?
13. Quel niveau d'accès administrateur aurons-nous ?

**Tarifs et contrat**
14. Quels sont vos tarifs (mise en service, abonnement selon le nombre d'utilisateurs et le volume) et la durée d'engagement ?
15. Signez-vous un accord de sous-traitance RGPD ?
16. En cas de départ, comment récupérons-nous nos données (format, délai, coût) ?

Merci de nous adresser une proposition adaptée.

Bien cordialement,
[Votre nom]
[Fonction] – [Nom de l'entreprise]
[Téléphone]

---

# C. Hébergeurs en Nextcloud infogéré

## 11. Aukfood (Vendée)

**Objet :** Infogérance Nextcloud à distance : demande d'informations

Bonjour,

[Paragraphe de contexte commun]

Nous avons vu que vous êtes spécialisés dans l'infogérance de serveurs Linux et de Nextcloud. Nous envisageons de confier la maintenance à distance à un spécialiste. Comme nous sommes en Aveyron, nous voulons bien comprendre comment le matériel serait pris en charge.

**Points essentiels**
1. Votre équipe technique est-elle entièrement basée en Vendée ? Combien de personnes compte-t-elle, et qui assure la continuité en cas d'absence ?
2. Quels délais garantissez-vous par contrat (SLA) : prise en charge, résolution, disponibilité ? Existe-t-il une astreinte ?
3. Comment accédez-vous aux serveurs (VPN, bastion, clés nominatives) ? Les accès et les actions sont-ils tracés, et pouvons-nous consulter les journaux ? Qui chez vous peut voir nos données ?
4. Qui réalise les sauvegardes, où sont-elles stockées, sont-elles chiffrées et testées, et qui peut restaurer ?

**Lieu du serveur**
5. Infogérez-vous des serveurs situés chez vos clients, ou seulement des serveurs hébergés par vos soins ? Si vous hébergez, où se trouvent vos centres de données, et l'instance est-elle dédiée ?
6. Si le serveur est chez nous : en cas de panne matérielle, comment procédez-vous à distance ? Accepteriez-vous de vous coordonner avec un prestataire local près de Rodez pour les interventions physiques ?

**Installation**
7. Que comprend la mise en place : audit, installation, intégration à l'annuaire, migration des données, formation, documentation ? Quel délai ?

**Maintenance**
8. Que comprend l'infogérance : mises à jour (fréquence, tests), supervision (horaires), correctifs de sécurité, support à l'administrateur ou aux utilisateurs ?

**Tarifs et contrat**
9. Quels sont vos tarifs (mise en service, abonnement mensuel, hors forfait) et la durée d'engagement ?
10. Signez-vous un accord de sous-traitance RGPD ?
11. Comment se passe la réversibilité en fin de contrat ?

Merci de nous transmettre vos réponses et une proposition.

Bien cordialement,
[Votre nom]
[Fonction] – [Nom de l'entreprise]
[Téléphone]

---

## 12. DINAO

**Objet :** Offre Nextcloud hébergé : questions avant souscription

Bonjour,

[Paragraphe de contexte commun]

Nous avons consulté vos tarifs publics pour Nextcloud hébergé et infogéré. Avant de comparer, nous aimerions préciser quelques points.

**Points essentiels**
1. Où se trouvent votre siège, votre équipe technique et vos centres de données ?
2. Quels engagements prenez-vous par contrat (SLA) : disponibilité du service, délai de prise en charge et de résolution d'un incident ? Selon quelles plages horaires ?
3. Qui chez vous a accès à nos données ? Comment ces accès sont-ils contrôlés et tracés ? Les données sont-elles chiffrées au repos ?
4. Vos sauvegardes quotidiennes sont-elles conservées combien de temps, et où (sur un site distinct du serveur principal ?) ? Pouvons-nous demander une restauration (un fichier, un compte, tout le service), dans quel délai, et est-elle facturée ?

**Offre**
5. Quelle offre recommandez-vous pour [N] utilisateurs et [X] Go/To ? Que se passe-t-il si nous dépassons le volume prévu ?
6. Notre instance serait-elle dédiée ou mutualisée ?
7. Quelles applications sont incluses (édition en ligne, Talk, agendas) ? Pouvons-nous en ajouter ?
8. Pouvons-nous utiliser notre propre nom de domaine, et connecter notre annuaire (LDAP ou Active Directory, éventuellement à travers notre VPN) ou un SSO ?
9. Quels droits d'administration aurons-nous ?

**Mise en service et maintenance**
10. Prenez-vous en charge la migration de nos données existantes ? Est-elle facturée ?
11. Proposez-vous une formation ?
12. Comment gérez-vous les mises à jour de Nextcloud ? Sommes-nous prévenus ?
13. Comment se passe le support : canaux, horaires, et est-il destiné à tous les utilisateurs ?

**Contrat**
14. Quelle est la durée d'engagement minimale ?
15. Signez-vous un accord de sous-traitance RGPD ? Avez-vous des certifications (ISO 27001, HDS…) ?
16. En cas de départ, comment récupérons-nous nos données, et à quel coût ?

Merci pour vos réponses et pour un devis adapté à notre besoin.

Bien cordialement,
[Votre nom]
[Fonction] – [Nom de l'entreprise]
[Téléphone]

---

## 13. Ouiheberg

**Objet :** Nextcloud infogéré et supervisé 24/7 : demande d'informations

Bonjour,

[Paragraphe de contexte commun]

Votre offre de Nextcloud infogéré avec supervision 24/7 nous intéresse.

**Points essentiels**
1. Où se trouvent votre siège, votre équipe technique et les centres de données hébergeant Nextcloud ?
2. Quels engagements prenez-vous par contrat (SLA) : disponibilité, délai de prise en charge et de résolution ? La supervision 24/7 inclut-elle une intervention humaine la nuit et le week-end, ou seulement des alertes ?
3. Qui chez vous a accès à nos données ? Comment ces accès sont-ils contrôlés et tracés ? Les données sont-elles chiffrées ?
4. Comment fonctionnent les sauvegardes : fréquence, durée de conservation, lieu de stockage, restauration (qui la demande, quel délai, quel coût) ?

**Offre**
5. Quelle formule recommandez-vous pour [N] utilisateurs et [X] Go/To ? L'instance est-elle dédiée ?
6. Quelles applications sont incluses ? Peut-on utiliser notre domaine, et connecter notre annuaire ou un SSO ?
7. Quels droits d'administration aurons-nous ?

**Mise en service et maintenance**
8. La migration de nos données est-elle incluse ? Une formation est-elle proposée ?
9. Comment sont gérées les mises à jour ? Sommes-nous prévenus ?
10. Comment fonctionne le support (canaux, horaires, langue) ?

**Contrat**
11. Quels sont les tarifs et la durée d'engagement ?
12. Signez-vous un accord de sous-traitance RGPD ? Avez-vous des certifications ?
13. Comment récupérons-nous nos données si nous partons ?

Merci pour vos réponses.

Bien cordialement,
[Votre nom]
[Fonction] – [Nom de l'entreprise]
[Téléphone]

---

## 14. o2switch

**Objet :** Utilisation de Nextcloud dans votre hébergement pour une entreprise

Bonjour,

[Paragraphe de contexte commun]

Nous avons vu que Nextcloud peut être installé dans votre hébergement, avec des données stockées à Clermont-Ferrand. Nous voulons savoir si cette solution convient à un usage professionnel de [N] utilisateurs.

**Points essentiels**
1. Votre équipe technique est-elle basée à Clermont-Ferrand ? Le support peut-il aider sur Nextcloud lui-même, ou seulement sur l'hébergement ?
2. Quels engagements prenez-vous (SLA) : disponibilité, délai de réponse du support ?
3. Qui chez vous peut accéder à nos données ? Comment ces accès sont-ils encadrés ? Le serveur étant mutualisé, comment nos données sont-elles isolées de celles des autres clients ?
4. Quelles sauvegardes réalisez-vous (fréquence, conservation, lieu) ? Pouvons-nous restaurer nous-mêmes, et que se passe-t-il pour une restauration complète ?

**Adaptation à notre usage**
5. Qui installe et met à jour Nextcloud : vous, ou nous via l'outil d'installation ? Les mises à jour sont-elles automatiques ?
6. Y a-t-il des limites (ressources, nombre d'utilisateurs, taille de fichiers, synchronisation) qui pourraient gêner [N] utilisateurs en synchronisation permanente ?
7. L'édition en ligne (Collabora ou OnlyOffice) et Talk fonctionnent-ils dans votre hébergement ?
8. Peut-on connecter notre annuaire ou un SSO ?
9. Avez-vous une offre plus adaptée (serveur dédié ou cloud) si l'hébergement mutualisé ne suffit pas ?

**Contrat**
10. Quels sont les tarifs et la durée d'engagement ?
11. Signez-vous un accord de sous-traitance RGPD ?
12. Comment récupérer nos données si nous partons ?

Merci pour vos réponses.

Bien cordialement,
[Votre nom]
[Fonction] – [Nom de l'entreprise]
[Téléphone]

---

## 15. LWS

**Objet :** Offre Nextcloud géré : questions pour une PME

Bonjour,

[Paragraphe de contexte commun]

Votre offre de Nextcloud géré, avec des données hébergées en France, nous intéresse.

**Points essentiels**
1. Dans quels centres de données nos données seraient-elles hébergées ? Où se trouve l'équipe technique chargée de Nextcloud ?
2. Quels engagements prenez-vous par contrat (SLA) : disponibilité, délai de prise en charge et de résolution, horaires du support ?
3. Qui chez vous a accès à nos données ? Comment ces accès sont-ils contrôlés et tracés ? Les données sont-elles chiffrées ?
4. Comment fonctionnent les sauvegardes : fréquence, durée de conservation, lieu de stockage, restauration (à notre demande, délai, coût) ?

**Offre**
5. Que recouvre exactement le terme « géré » : installation, mises à jour, sécurité, supervision, support à l'utilisation ?
6. Quelle formule recommandez-vous pour [N] utilisateurs et [X] Go/To ? L'instance est-elle dédiée ou mutualisée ?
7. Quelles applications sont disponibles ? Peut-on utiliser notre domaine, et connecter notre annuaire ou un SSO ?
8. Quels droits d'administration aurons-nous ?

**Mise en service et maintenance**
9. Prenez-vous en charge la migration de nos données existantes ?
10. Comment sont gérées les mises à jour majeures ? Sommes-nous prévenus ?

**Contrat**
11. Quels sont les tarifs et la durée d'engagement ?
12. Signez-vous un accord de sous-traitance RGPD ? Avez-vous des certifications ?
13. Comment récupérons-nous nos données si nous partons, et dans quel délai sont-elles supprimées ?

Merci pour vos réponses.

Bien cordialement,
[Votre nom]
[Fonction] – [Nom de l'entreprise]
[Téléphone]
