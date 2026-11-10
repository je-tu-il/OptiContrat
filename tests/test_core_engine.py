import unittest
import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

from core_engine import audit_fiche_paie, detect_clauses_abusives
from auth_engine import AuthEngine

class TestOptiContrat(unittest.TestCase):
    def setUp(self):
        self.test_db = os.path.join(BASE_DIR, "test_accounts.db")
        if os.path.exists(self.test_db):
            os.remove(self.test_db)
        self.auth = AuthEngine(self.test_db)

    def tearDown(self):
        if os.path.exists(self.test_db):
            os.remove(self.test_db)

    def test_fiche_paie(self):
        res = audit_fiche_paie(2500, 151.67, 10)
        self.assertTrue(res["conformite_smic"])
        self.assertGreater(res["majoration_heures_sup"], 0)
        self.assertGreater(res["salaire_net_estime"], 1800)

    def test_clauses_abusives(self):
        t1 = "Le salarie est soumis a une clause de non-concurrence de 2 ans sans autre modalite."
        res = detect_clauses_abusives(t1)
        self.assertEqual(res["statut"], "ALERTE")
        self.assertEqual(len(res["anomalies_detectees"]), 1)

    def test_business_account_and_audit_credits_payload(self):
        # 1. Register corporate HR account
        ok, res = self.auth.register("rh@entreprise.fr", "AuditSocial2026", "Directeur RH")
        self.assertTrue(ok)
        self.assertIn("token", res)
        self.assertEqual(res["user"]["email"], "rh@entreprise.fr")

        # 2. Verify token payload
        ok_v, payload = self.auth.verify_token(res["token"])
        self.assertTrue(ok_v)
        self.assertEqual(payload["email"], "rh@entreprise.fr")

        # 3. Deduct audit credit
        ok_d, remaining = self.auth.deduct_credits(payload["sub"], amount=5)
        self.assertTrue(ok_d)
        self.assertEqual(remaining, 15)

if __name__ == "__main__":
    unittest.main()
