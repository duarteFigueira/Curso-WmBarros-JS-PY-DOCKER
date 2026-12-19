# Importando as bibliotecas nescessarias 
from flask import request, jsonify, Blueprint
# Criando uma Blueprint (e auxilia na Localização).
colecoes_login_bp = Blueprint("colecoes_login" __name__)

# Conteúdo desse exercício:
# Dicionario global com os usuários válidos.
usuario = {
    "admin": "12345",
    "joao": "senha123"
}

# Tupla com os status.
status_login = (
    "sucesso",
    "falha"
)

# Tupla com as mensagens.
mensagens_login = (
    "Login efetuado com sucesso",
    "Login não realizado"    
)

@colecoes_login_bp.post("/fazer_login")
def fazer_login():
    try:
    # Pegar os valores no forto JSON.
    dados = request.get_json()

    # Pegando usuário e senha.
    usuario = dados.get("usuario").strip()
    senha = dados.get("senha").strip()

    # Verificando se o usuário e a senha estão corretos.
    if usuario in usuarios and usuarios[usuario] == senha:
        resposta = {
            "status": status_login[0],
            "mensagem": mensagens_login[0]
        }    
    else: 
        resposta = {
            "status": status_login[1],
            "mensagem": mensagens_login[1]
        }
    return jsonify(reposta), 200
except Exception as e:
    return jsonify({
        "Resultado": f"Ocorreu um ERRO: {str(e)}"
    }), 500