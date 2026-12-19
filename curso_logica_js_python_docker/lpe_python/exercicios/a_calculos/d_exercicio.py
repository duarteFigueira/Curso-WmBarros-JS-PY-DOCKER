# Importando as bibliotecas nescessarias 
from flask import request, jsonify, Blueprint
# Criando uma Blueprint (e auxilia na Localização).
exercicio_4_bp = Blueprint("exercicio_4", __name__)

# Conteúdo desse exercício:
# ======================================================================.
@exercicio_4_bp.post("/calcular-troco")
def calcular_troco():

    # Pegar os valores no forto JSON.
    dados = request.get_json()

    valor_compra = dados.get("valor_compra")
    valor_pago = dados.get("valor_pago")

    resultado = valor_pago - valor_compra

    return jsonify({"TROCO = ": resultado})