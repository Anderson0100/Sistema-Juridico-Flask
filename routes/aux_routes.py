"""Comandos locais de demonstração (nenhum endpoint HTTP de manutenção)."""
import secrets

import click
from werkzeug.security import generate_password_hash

from app import app
from models import Usuario, Processo
from services.db import db
from core.security import senha_aceitavel


@app.cli.command("init-demo")
def init_demo():
    """Cria três contas fictícias em um banco SQLite vazio, sem apagar dados."""
    if db.engine.url.get_backend_name() != "sqlite":
        raise click.ClickException("Use exclusivamente um banco SQLite descartável.")
    if db.engine.url.database in (None, "", ":memory:"):
        raise click.ClickException("Use um arquivo SQLite de demonstração.")
    db.create_all()
    if Usuario.query.first() is not None or Processo.query.first() is not None:
        raise click.ClickException("O banco não está vazio; nenhum registro foi substituído.")

    credenciais = {tipo: secrets.token_urlsafe(24) for tipo in ("admin", "advogado", "cliente")}
    admin = Usuario(nome="Admin Demo", email="admin@example.invalid",
                    tipo="admin", senha=generate_password_hash(credenciais["admin"]))
    advogado = Usuario(nome="Advogado Demo", email="advogado@example.invalid",
                       tipo="advogado", senha=generate_password_hash(credenciais["advogado"]))
    db.session.add_all([admin, advogado])
    db.session.flush()
    cliente = Usuario(nome="Cliente Demo", cpf="00000000000", tipo="cliente",
                      advogado_id=advogado.id,
                      senha=generate_password_hash(credenciais["cliente"]))
    db.session.add(cliente)
    db.session.flush()
    db.session.add(Processo(numero="DEMO-001", descricao="Processo fictício",
                            cliente_id=cliente.id, advogado_id=advogado.id,
                            criado_por=advogado.id))
    db.session.commit()
    click.echo("Contas de demonstração. Guarde as senhas localmente; não compartilhe.")
    click.echo(f"Admin: admin@example.invalid | {credenciais['admin']}")
    click.echo(f"Advogado: advogado@example.invalid | {credenciais['advogado']}")
    click.echo(f"Cliente: CPF 00000000000 | {credenciais['cliente']}")


@app.cli.command("reset-password")
@click.argument("usuario_id", type=int)
@click.password_option(confirmation_prompt=True)
def reset_password(usuario_id, password):
    """Redefine uma senha localmente; não envia credenciais pela rede."""
    if not senha_aceitavel(password):
        raise click.ClickException("Use uma senha de 12 a 128 caracteres.")
    usuario = db.session.get(Usuario, usuario_id)
    if usuario is None:
        raise click.ClickException("Usuário não encontrado.")
    usuario.senha = generate_password_hash(password)
    db.session.commit()
    click.echo("Senha atualizada.")
