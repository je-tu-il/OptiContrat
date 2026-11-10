# -*- coding: utf-8 -*-
"""OptiContrat Core Engine - Audit de Contrats et Bulletins de Paie"""
def audit_fiche_paie(brut, heures_mensuelles=151.67, heures_sup=0.0):
    taux_horaire = brut / heures_mensuelles
    majoration_sup = heures_sup * (taux_horaire * 1.25)
    net_estime = (brut + majoration_sup) * 0.78
    charges_patronales = (brut + majoration_sup) * 0.42
    return {
        "taux_horaire": round(taux_horaire, 2),
        "majoration_heures_sup": round(majoration_sup, 2),
        "salaire_brut_total": round(brut + majoration_sup, 2),
        "salaire_net_estime": round(net_estime, 2),
        "charges_patronales_estimees": round(charges_patronales, 2),
        "conformite_smic": taux_horaire >= 11.65
    }

def detect_clauses_abusives(texte_contrat):
    clauses_risque = []
    t = texte_contrat.lower()
    if "non-concurrence" in t and "contrepartie financière" not in t:
        clauses_risque.append("Clause de non-concurrence nulle : absence de contrepartie financière obligatoire")
    if "forfait jour" in t and "cadre" not in t:
        clauses_risque.append("Forfait jours potentiellement non valide pour salarié non-cadre autonome")
    if "démission d'office" in t:
        clauses_risque.append("Clause illicite de rupture automatique du contrat de travail")
    return {"anomalies_detectees": clauses_risque, "statut": "ALERTE" if clauses_risque else "CONFORME"}
