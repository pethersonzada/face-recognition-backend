import unittest
from pydantic import ValidationError
from app import DemoRequest


class ValidationTests(unittest.TestCase):
    def test_valid_request(self):
        data = DemoRequest(name=" Pessoa Teste ", email="TESTE@example.com", organization="Empresa", consent=True, international_consent=True, privacy_version="2026-11-v2")
        self.assertEqual(data.email, "teste@example.com")
        self.assertEqual(data.name, "Pessoa Teste")

    def test_invalid_email(self):
        with self.assertRaises(ValidationError):
            DemoRequest(name="Teste", email="invalido", organization="Empresa", consent=True, international_consent=True, privacy_version="2026-11-v2")

    def test_extra_fields(self):
        with self.assertRaises(ValidationError):
            DemoRequest(name="Teste", email="teste@example.com", organization="Empresa", consent=True, international_consent=True, privacy_version="2026-11-v2", biometric="not accepted")
