import hashlib
import hmac
import sqlite3
from contextlib import closing
def verificar_senha(senha_digitada: str, hash_armazenado: str) -> bool:
    """Valida a senha usando scrypt no formato '<salt_hex>:<hash_hex>'."""
    try:
        salt_hex, hash_hex = hash_armazenado.split(":", 1)
        salt = bytes.fromhex(salt_hex)
        hash_esperado = bytes.fromhex(hash_hex)
    except ValueError:
        return False
    hash_calculado = hashlib.scrypt(
        senha_digitada.encode("utf-8"),
        salt=salt,
        n=16384,
        r=8,
        p=1,
        dklen=len(hash_esperado),
    )
    return hmac.compare_digest(hash_calculado, hash_esperado)
def fazer_login(usuario: str, senha: str) -> str:
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."
    if not usuario or not senha:
        return "Acesso Negado."
    with closing(sqlite3.connect("banco_de_dados.db")) as conexao:
        cursor = conexao.cursor()
        # Query parametrizada: '?' impede que a entrada altere a estrutura do SQL
        cursor.execute(
            "SELECT password FROM usuarios WHERE usuario = ?",
            (usuario,),
        )
        resultado = cursor.fetchone()
    if resultado and verificar_senha(senha, resultado[0]):
        return "Acesso Permitido!"
    return "Acesso Negado."