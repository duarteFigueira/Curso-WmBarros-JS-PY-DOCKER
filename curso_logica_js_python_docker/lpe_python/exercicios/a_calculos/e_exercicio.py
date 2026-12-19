# Importando as bibliotecas nescessarias 
from flask import request, jsonify, Blueprint
# Criando uma Blueprint (e auxilia na Localização).
exercicio_5_bp = Blueprint("exercicio_5", __name__)


# Conteúdo desse exercício:
# ======================================================================.
@exercicio_5_bp.post("/consumo-combustivel")
def consumo_combustivel():

    # Pegar os valores no forto JSON.
    dados = request.get_json()

    distancia = dados.get("distancia")
    litros = dados.get("litros")

    resultado = distancia / litros 

    return jsonify({"CONSUMO MÉDIO (KM/L) = ": resultado})