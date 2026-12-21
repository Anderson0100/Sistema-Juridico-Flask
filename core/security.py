"""Small, side-effect-free security checks shared by the application."""
import hmac


def senha_aceitavel(senha):
    return isinstance(senha, str) and 12 <= len(senha) <= 128


def webhook_autorizado(esperado, recebido):
    # Missing/weak configuration fails closed; compare constant-time bytes.
    return (
        isinstance(esperado, str)
        and len(esperado) >= 32
        and isinstance(recebido, str)
        and hmac.compare_digest(esperado.encode("utf-8"), recebido.encode("utf-8"))
    )


def sessao_valida(usuario, tipo):
    return (
        usuario is not None
        and bool(usuario.ativo)
        and tipo in {"admin", "advogado", "cliente"}
        and usuario.tipo == tipo
    )


def cliente_do_advogado(cliente, advogado_id):
    return (
        cliente is not None
        and cliente.tipo == "cliente"
        and bool(cliente.ativo)
        and cliente.advogado_id == advogado_id
    )
