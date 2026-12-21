"""Offline unit and configuration regression tests."""
import ast
import unittest
from pathlib import Path
from types import SimpleNamespace

from core.security import (
    cliente_do_advogado, senha_aceitavel, sessao_valida, webhook_autorizado,
)

ROOT = Path(__file__).resolve().parents[1]


class SecurityTests(unittest.TestCase):
    def test_password_minimum(self):
        self.assertFalse(senha_aceitavel("short"))
        self.assertTrue(senha_aceitavel("fictional-long-password"))

    def test_password_maximum(self):
        self.assertTrue(senha_aceitavel("a" * 128))
        self.assertFalse(senha_aceitavel("a" * 129))

    def test_invalid_password_type(self):
        self.assertFalse(senha_aceitavel(None))

    def test_webhook_missing_configuration(self):
        self.assertFalse(webhook_autorizado(None, "x" * 40))
        self.assertFalse(webhook_autorizado("", ""))
        self.assertFalse(webhook_autorizado("short", "short"))

    def test_webhook_wrong_credential(self):
        self.assertFalse(webhook_autorizado("a" * 32, "b" * 32))
        self.assertFalse(webhook_autorizado("a" * 32, None))

    def test_webhook_valid_credential(self):
        self.assertTrue(webhook_autorizado("a" * 32, "a" * 32))

    def test_inactive_session(self):
        self.assertFalse(sessao_valida(SimpleNamespace(ativo=False, tipo="admin"), "admin"))

    def test_deleted_session(self):
        self.assertFalse(sessao_valida(None, "admin"))

    def test_changed_role(self):
        self.assertFalse(sessao_valida(SimpleNamespace(ativo=True, tipo="cliente"), "advogado"))

    def test_valid_role(self):
        self.assertTrue(sessao_valida(SimpleNamespace(ativo=True, tipo="advogado"), "advogado"))

    def test_invalid_role(self):
        self.assertFalse(sessao_valida(SimpleNamespace(ativo=True, tipo="unknown"), "unknown"))

    def test_client_scope(self):
        cliente = SimpleNamespace(ativo=True, tipo="cliente", advogado_id=7)
        self.assertTrue(cliente_do_advogado(cliente, 7))
        self.assertFalse(cliente_do_advogado(cliente, 8))

    def test_invalid_client(self):
        self.assertFalse(cliente_do_advogado(None, 7))
        self.assertFalse(cliente_do_advogado(SimpleNamespace(ativo=False, tipo="cliente", advogado_id=7), 7))
        self.assertFalse(cliente_do_advogado(SimpleNamespace(ativo=True, tipo="admin", advogado_id=7), 7))

    def test_no_destructive_demo_endpoint(self):
        code = ast.parse((ROOT / "routes/aux_routes.py").read_text())
        self.assertFalse(any(isinstance(n, ast.Attribute) and n.attr in {"drop_all", "route"} for n in ast.walk(code)))

    def test_compose_not_exposing_datastores(self):
        compose = (ROOT / "whatsapp-api/docker-compose.yml").read_text()
        self.assertNotIn("5432:5432", compose)
        self.assertNotIn("6379:6379", compose)
        self.assertIn("127.0.0.1:8080:8080", compose)
        self.assertIn("${POSTGRES_PASSWORD:?", compose)
        self.assertIn("${REDIS_PASSWORD:?", compose)
        self.assertIn("${EVOLUTION_API_KEY:?", compose)

    def test_no_automatic_deployment(self):
        self.assertFalse((ROOT / ".github/workflows/deploy.yml").exists())

    def test_oauth_tokens_ignored(self):
        self.assertIn("token_google_*.json", (ROOT / ".gitignore").read_text().splitlines())


if __name__ == "__main__":
    unittest.main()
