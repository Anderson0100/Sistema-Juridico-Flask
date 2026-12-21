"""Integration tests using a disposable in-memory database; never call providers."""
import importlib.util
import os
import unittest
from unittest.mock import patch


FLASK_AVAILABLE = all(importlib.util.find_spec(name) for name in
                      ("flask", "flask_sqlalchemy", "flask_wtf", "werkzeug"))
if os.getenv("REQUIRE_FLASK_TESTS") == "true" and not FLASK_AVAILABLE:
    raise RuntimeError("Flask integration dependencies missing")


@unittest.skipUnless(FLASK_AVAILABLE, "Flask dependencies not installed")
class FlaskIntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.env = patch.dict(os.environ, {
            "DATABASE_URL": "sqlite:///:memory:",
            "SECRET_KEY": "fictional-ci-only-not-for-deployment-123456789",
            "SESSION_COOKIE_SECURE": "false",
            "ENABLE_SCHEDULER": "false",
            "WHATSAPP_WEBHOOK_TOKEN": "",
            "ENABLE_WHATSAPP_AI": "false",
            "OPENAI_API_KEY": "",
            "EVOLUTION_API_URL": "",
            "EVOLUTION_API_KEY": "",
            "EVOLUTION_INSTANCE": "",
        })
        cls.env.start()
        cls.addClassCleanup(cls.env.stop)
        from app import app
        from services.db import db
        from models import Usuario
        from werkzeug.security import generate_password_hash

        app.config.update(TESTING=True, WTF_CSRF_ENABLED=False)
        cls.app, cls.db, cls.Usuario = app, db, Usuario
        cls.password = "fictional-password-only"
        with app.app_context():
            db.create_all()
            lawyer = Usuario(nome="Advogado fictício", tipo="advogado",
                              email="lawyer@example.invalid", senha=generate_password_hash(cls.password))
            db.session.add(lawyer)
            db.session.flush()
            cls.lawyer_id = lawyer.id
            client = Usuario(nome="Cliente fictício", tipo="cliente", cpf="00000000000",
                             data_nascimento="2000-01-01", advogado_id=lawyer.id,
                             senha=generate_password_hash(cls.password), ativo=True)
            db.session.add(client)
            db.session.commit()
            cls.client_id = client.id

    def setUp(self):
        self.client = self.app.test_client()

    def test_seed_not_registered(self):
        self.assertEqual(self.client.get("/seed").status_code, 404)

    def test_webhook_disabled_without_token(self):
        self.assertEqual(self.client.post("/webhook/whatsapp", json={}).status_code, 403)

    def test_webhook_authorized_non_message(self):
        with patch.dict(os.environ, {"WHATSAPP_WEBHOOK_TOKEN": "x" * 32}):
            response = self.client.post("/webhook/whatsapp", json={"event": "test"},
                                        headers={"X-Webhook-Token": "x" * 32})
            self.assertEqual(response.status_code, 200)

    def test_client_birthdate_not_password(self):
        self.client.post("/login", data={"tipo": "cliente", "cpf": "00000000000",
                                         "data_nascimento": "2000-01-01"})
        with self.client.session_transaction() as session:
            self.assertNotIn("usuario_id", session)

    def test_client_password_login(self):
        response = self.client.post("/login", data={"tipo": "cliente", "cpf": "00000000000",
                                                    "senha": self.password})
        self.assertEqual(response.status_code, 302)
        with self.client.session_transaction() as session:
            self.assertEqual(session.get("usuario_id"), self.client_id)

    def test_stale_role_session(self):
        with self.client.session_transaction() as session:
            session["usuario_id"] = self.client_id
            session["usuario_tipo"] = "advogado"
        response = self.client.get("/advogado/processos")
        self.assertEqual(response.status_code, 302)
        with self.client.session_transaction() as session:
            self.assertNotIn("usuario_id", session)

    def test_process_rejects_missing_client(self):
        with self.client.session_transaction() as session:
            session["usuario_id"] = self.lawyer_id
            session["usuario_tipo"] = "advogado"
        self.assertEqual(self.client.post("/advogado/processos/novo", data={}).status_code, 403)

    def test_logout_get_does_not_mutate(self):
        self.assertEqual(self.client.get("/logout").status_code, 405)
