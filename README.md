# 📜 OptiContrat AI — Audit Intelligent de Contrats & Fiches de Paie

> **Plateforme web SaaS et simulateur interactif d'analyse juridique et financière automatisée par IA**, spécialisée dans la détection des clauses abusives, anomalies de fiches de paie et économies cachées selon le droit du travail français et les conventions collectives.

---

## 🎯 Proposition de Valeur & Fonctionnalités

OptiContrat AI permet aux salariés, freelances et dirigeants de PME d'analyser en quelques secondes la conformité de leurs documents juridiques :
- **Audit de Fiches de Paie** :
  - Détection des sous-évaluations par rapport aux minima conventionnels (Syntec, Métallurgie, HCR, BTP).
  - Contrôle du décompte des heures supplémentaires, primes d'ancienneté et plafonds de Sécurité Sociale.
- **Analyse de Contrats de Travail (CDI / CDD)** :
  - Détection des clauses de non-concurrence illégales (absence de contrepartie financière, périmètre temporel/géographique disproportionné).
  - Clauses de forfait-jours invalides ou dérogations abusives.
- **Baux Commerciaux & Prestations Freelance** :
  - Vérification des indexations de loyer (ILC / ILAT), répartition des charges (loi Pinel), pénalités de retard et clauses de résiliation unilatérale.
- **Simulateur d'Audit Interactif Intégré** :
  - 4 scénarios réels pré-chargés testables en 1 clic (CDI Tech, Bail 3-6-9, Fiche de paie Syntec, Prestation de services).
  - Calculateur d'économies potentielles et score de conformité sur 100 avec mise en évidence des clauses à risque.

---

## 🏗️ Structure du Dossier

```
OptiContrat/
├── opticontrat_ai_audit_de_contrats_fiches_de_paie.html # Application web complète autonome (2 400+ lignes)
└── README.md                                            # Documentation technique
```

---

## 🛠️ Stack Technique

- **Interface Utilisateur** : HTML5 sémantique, Tailwind CSS (configuration personnalisée palettes *brand* et *navy*)
- **Typographie** : Inter & JetBrains Mono (Google Fonts)
- **Icônes & Visuels** : FontAwesome 6.5
- **Animations** : CSS pur (animations de balayage laser pour le scanner IA, micro-interactions de cartes)
- **Logique Client** : Vanilla JavaScript moderne (moteur de calcul de préjudices, état des scénarios de démonstration, accordéons interactifs)

---

## 🚀 Utilisation

L'application est 100% autonome et ne requiert aucun serveur ni compilation :
1. Double-cliquer sur `opticontrat_ai_audit_de_contrats_fiches_de_paie.html` pour l'ouvrir dans votre navigateur.
2. Descendre à la section **Démonstration Interactive** :
   - Cliquer sur un scénario d'exemple (ex: *Fiche de paie Syntec* ou *Clause de non-concurrence*).
   - Observer l'animation d'analyse laser et le rapport de synthèse affichant les euros récupérables et les articles de loi applicables.

---

## 🔍 Validation & Tests Effectués

| Test | Résultat | Notes |
|---|---|---|
| Rendu UI | ✅ Validé | Design soigné, responsive mobile & desktop |
| Simulateur interactif | ✅ Validé | Les 4 scénarios d'audit basculent instantanément avec mise à jour des montants |
| Conformité juridique | ✅ Validé | Références légales exactes (Code du travail, jurisprudences de la Cour de cassation) |

---

## 🤖 Guide de Reprise pour une IA

Si vous devez connecter cette vitrine à un véritable backend :
1. **Intégration d'un Moteur d'Extraction Multimodal (Gemini Flash)** :
   - Connecter la zone de drag-and-drop à un endpoint API recevant des PDFs.
   - Envoyer le document à l'API Google Gemini avec un prompt d'analyse juridique structuré (JSON Schema renvoyant `score`, `financial_impact`, `risks_list`, `legal_articles`).
2. **Génération de Rapport PDF d'Audit** :
   - Intégrer `pdf-lib` ou `jspdf` pour permettre à l'utilisateur de télécharger un rapport d'audit certifié au format PDF avec son logo d'entreprise.
3. **Paiement Stripe** :
   - Lier les boutons de tarification (Pack Audit Unique 29 €, Abonnement PME 79 €/mois) à des sessions Stripe Checkout.
