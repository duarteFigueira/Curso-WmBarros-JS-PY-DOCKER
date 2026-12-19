# Importando as bibliotecas nescessarias 
from flask import request, jsonify, Blueprint
# Criando uma Blueprint (e auxilia na Localização).
exercicio_3_bp = Blueprint("exercicio_3", __name__)


# Conteúdo desse exercício:
# ======================================================================.
@exercicio_3_bp.post("/calculo-media")
def calculo_media():

    # Pegar os valores no formato JSON.
    dados = request.get_json()

    nota_1 = dados.get("nota1")
    nota_2 = dados.get("nota2")
    nota_3 = dados.get("nota3")
    nota_4 = dados.get("nota4")

    resultado = (nota_1 + nota_2 + nota_3 + nota_4) / 4

    return jsonify({"MÉDIA = ": resultado})