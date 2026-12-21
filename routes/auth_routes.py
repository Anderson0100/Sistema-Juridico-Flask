import re

from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import check_password_hash

from core.auth import login_required
from core.security import senha_aceitavel
from google_calendar import get_auth_url, save_token
from models import Usuario


auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/")
def index():
    return redirect(url_for("auth.login"))


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        tipo = request.form.get("tipo", "")
        senha = request.form.get("senha", "")
        user = None

        if tipo in {"admin", "advogado"}:
            user = Usuario.query.filter_by(
                email=request.form.get("email", "").strip(),
                tipo=tipo
            ).first()
        elif tipo == "cliente":
            cpf = re.sub(r"\D", "", request.form.get("cpf", ""))
            if len(cpf) == 11:
                user = Usuario.query.filter_by(cpf=cpf, tipo="cliente").first()

        if (user and user.ativo and user.senha and senha_aceitavel(senha)
                and check_password_hash(user.senha, senha)):
            session.clear()
            session.update({
                "usuario_id": user.id,
                "usuario_nome": user.nome,
                "usuario_tipo": user.tipo,
            })
            destino = {
                "admin": "admin.painel_admin",
                "advogado": "adv.painel_advogado",
                "cliente": "painel_cliente",
            }
            return redirect(url_for(destino[tipo]))

        flash("Login inválido", "danger")

    return render_template("login.html")


@auth_bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("auth.login"))


@auth_bp.route("/google/login")
@login_required("advogado")
def google_login():
    usuario_id = session["usuario_id"]
    auth_url, state = get_auth_url(usuario_id)
    session["google_oauth_state"] = state
    return redirect(auth_url)


@auth_bp.route("/google/callback")
@login_required("advogado")
def google_callback():
    code = request.args.get("code")
    state = request.args.get("state")
    esperado = session.pop("google_oauth_state", None)

    if not code or not state or state != esperado:
        return "Erro ao autenticar com Google", 400

    usuario_id = session["usuario_id"]
    save_token(code, usuario_id)

    flash("Google Agenda conectada com sucesso.", "success")
    return redirect(url_for("adv.painel_advogado"))


@auth_bp.route("/conectar-google")
@login_required("advogado")
def conectar_google():
    usuario_id = session["usuario_id"]
    auth_url, state = get_auth_url(usuario_id)
    session["google_oauth_state"] = state
    return redirect(auth_url)
