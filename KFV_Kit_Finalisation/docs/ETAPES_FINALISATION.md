# KFV — Plan de finalisation étape par étape

## Phase 1 — Cadrage et validation (semaines 1 à 4)
1. Désigner le porteur juridique du projet et clarifier si KFV sera une structure indépendante, une association ou un programme porté par une organisation existante.
2. Faire valider le concept par un comité de pilotage : autorités concernées, communes pilotes, société civile, juriste, spécialiste cybersécurité et représentants citoyens.
3. Sélectionner trois communes pilotes après consultations et critères écrits (besoins, accessibilité, disponibilité des partenaires).
4. Obtenir des lettres d'intérêt et accords de collaboration. Ne pas annoncer SNEL, REGIDESO, Police, Gouvernorat ou Service National comme partenaires tant qu'ils n'ont pas signé.
5. Valider les catégories, les règles de vérification, les délais indicatifs et les mécanismes de réponse.

Livrables : note de cadrage, cartographie des acteurs, procès-verbal de validation, lettres d'intérêt, choix des communes.

## Phase 2 — Cahier des charges et protection (semaines 3 à 8)
1. Décrire les parcours citoyen, agent communal, vérificateur KFV, administrateur et superviseur Service National.
2. Définir les statuts : RECU, EN_VERIFICATION, CONFIRME, TRANSMIS, EN_COURS, RESOLU_A_VERIFIER, RESOLU_VERIFIE, CONTESTE, REJETE.
3. Définir précisément qui voit l'identité, les coordonnées, les pièces jointes et les échanges privés.
4. Faire examiner le projet par un juriste congolais au regard du droit applicable, notamment le Code du numérique et la protection des données.
5. Faire réaliser une analyse de risques : représailles, fausses accusations, divulgation de données, accès non autorisé, harcèlement.
6. Prévoir consentement, minimisation des données, durée de conservation, suppression/rectification, procédure de contestation et signalement urgent hors plateforme.

Livrables : cahier des charges validé, politique de confidentialité, règles de modération, matrice des rôles et permissions.

## Phase 3 — Développement MVP (mois 2 à 5)
1. Remplacer la base SQLite par PostgreSQL pour le pilote multi-utilisateur ; ajouter PostGIS si la cartographie est retenue.
2. Ajouter authentification sécurisée (OAuth2/OIDC ou solution équivalente), MFA pour administrateurs et rôles à privilèges minimaux.
3. Ajouter stockage privé des photos/documents, antivirus, limites de taille et liens temporaires.
4. Ajouter le portail agent : file de dossiers, affectation, notes internes, transmission, réponses et historique.
5. Ajouter le module Service National : missions mixtes par commune, équipes, chef d'équipe, tâches (voirie, nettoyage, assainissement), calendrier, preuve de réalisation et validation terrain.
6. Ajouter le retour citoyen : note de 1 à 5, commentaire modéré et procédure anti-manipulation.
7. Ajouter tableau de bord public avec données agrégées et anonymisées uniquement.
8. Ajouter journal d'audit non modifiable par les agents ordinaires, sauvegardes chiffrées et alertes techniques.

Livrables : MVP web/API, base centrale, documentation technique, tests automatisés.

## Phase 4 — Tests et préparation (mois 6 à 7)
1. Tests fonctionnels de chaque parcours et de chaque rôle.
2. Tests de sécurité indépendants : contrôle d'accès, injection, fuite de données, abus de l'API, récupération de compte.
3. Test de charge et restauration d'une sauvegarde.
4. Simulations avec faux dossiers uniquement ; formation des équipes et agents.
5. Corriger les anomalies critiques avant toute mise en ligne.

Livrables : rapport de tests, registre des risques, procédures d'incident, équipes formées.

## Phase 5 — Pilote contrôlé (mois 8 à 10)
1. Lancer dans trois communes confirmées, avec canaux d'assistance et communication claire.
2. Commencer avec catégories limitées et services qui ont accepté le protocole.
3. Suivre chaque semaine : dossiers reçus, vérifiés, transmis, délais, résolutions vérifiées, dossiers contestés, incidents de confidentialité.
4. Ne publier que des statistiques agrégées ; pas de noms de plaignants ni d'accusations non vérifiées.
5. Réunir régulièrement citoyens, communes et services pour résoudre les blocages.

Livrables : rapports mensuels, registre des décisions, retours utilisateurs, tableau de bord pilote.

## Phase 6 — Évaluation et extension (mois 11 à 12)
1. Faire évaluer le pilote par un tiers indépendant.
2. Mesurer l'adoption, la qualité des dossiers, les délais, le taux de résolution vérifiée, la satisfaction et les incidents.
3. Publier les limites et les résultats, y compris les résultats négatifs.
4. Réviser le budget, les accords et le modèle de gouvernance.
5. Étendre à d'autres communes seulement si les critères de sécurité, de capacité et de coopération sont remplis.

Livrables : rapport d'évaluation, budget actualisé, plan d'extension.

## Budget de référence à confirmer
Le dossier conceptuel utilise une enveloppe indicative de 180 000 USD sur 12 mois : études/conception 8 000 ; développement/infrastructure 63 000 ; personnel/coordination 55 000 ; équipements/terrain/formation/communication 19 000 ; évaluation/autres coûts 12 000 ; réserve 23 000. Ce n'est pas un devis : chaque ligne doit être justifiée par quantités, coûts unitaires, devis et règles d'achat.

## Indicateurs de résultat
- Pourcentage de signalements vérifiés dans le délai cible.
- Pourcentage de dossiers transmis au bon service.
- Délai médian entre réception et première réponse.
- Pourcentage de résolutions confirmées par vérification.
- Satisfaction citoyenne, ventilée par commune sans identifier les personnes.
- Nombre d'incidents de sécurité et délai de traitement.
- Missions Service National planifiées, réalisées et validées.

## Décisions à obtenir avant de présenter un lancement
- Autorité ou structure porteuse clairement désignée.
- Accord écrit des services destinataires.
- Communes pilotes validées.
- Budget et financement confirmés.
- Numéro vert vérifié auprès de l'opérateur et conditions de gratuité établies.
- Avis juridique et audit de sécurité planifiés.
- Équipe opérationnelle et mécanisme indépendant de suivi désignés.
