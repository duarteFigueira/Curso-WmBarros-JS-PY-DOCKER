# Arquivo index para iniciar o projeto no Container do Docker.
from flask import Flask, jsonify, request, send_from_directory

# Importando as Blueprints criadas (junto com o caminho do arquivo - Exemplos):
from exemplos.calculos.calculadoras import calculadora_bp
from exemplos.condicionais.condicionais import condicionais_calculos_bp
from exemplos.condicionais.media import media_bp
from exemplos.laco_repeticao.laco_repeticao import laco_repeticao_bp
from exemplos.colecoes.colecoes import carrinho_compra_bp
from exemplos.gerir_arquivos.arquivos import arquivos_bp as arquivos_exemplo_bp
from exemplos.api.cotacao_dolar import api_bp as api_cotacao_bp

# Importando as Blueprints dos Exercícios - Exercícios!
from exercicios.a_calculos.a_exercicio import exercicio_1_bp
from exercicios.a_calculos.b_exercicio import exercicio_2_bp
from exercicios.a_calculos.c_exercicio import exercicio_3_bp
from exercicios.a_calculos.d_exercicio import exercicio_4_bp
from exercicios.a_calculos.e_exercicio import exercicio_5_bp
from exercicios.b_colecoes.a_exercicio import colecoes_bp
from exercicios.b_colecoes.b_exercicio import colecoes_ganhos_bp
from exercicios.b_colecoes.c_exercicio import colecoes_login_bp
from exercicios.c_condicionais.a_exercicio import operadores_calculos_bp_1
from exercicios.c_condicionais.b_exercicio import operadores_calculos_bp_2
from exercicios.c_condicionais.c_exercicio import operadores_calculos_bp_3
from exercicios.c_condicionais.d_exercicio import operadores_calculos_bp_4
from exercicios.c_condicionais.e_exercicio import operadores_calculos_bp_5
from exercicios.d_laco_repeticao.a_exercicio import laco_repeticao_bp_1
from exercicios.d_laco_repeticao.b_exercicio import laco_repeticao_bp_2
from exercicios.e_manipular_arquivos.a_exercicio import arquivos_bp as arquivos_exercicio_bp
from exercicios.f_chamadas_js_fetch_python.a_exercicio.back_end import operadores_bp
from exercicios.f_chamadas_js_fetch_python.b_exercicio.back_end import conversor_temperatura_bp
from exercicios.f_chamadas_js_fetch_python.c_exercicio.back_end import juros_simples_bp
from exercicios.f_chamadas_js_fetch_python.d_exercicio.back_end import estoque_bp
from exercicios.f_chamadas_js_fetch_python.e_exercicio.back_end import dividir_conta_bp
from exercicios.g_chamando_api_externa.a_exercicio import api_bp as api_cep_bp

# Declarando uma Variável em Python.
app = Flask(__name__)

# CORS - Permite que os arquivos HTML (fetch) conversem com o Flask no Docker.
@app.after_request
def liberar_cors(resposta):
    resposta.headers["Access-Control-Allow-Origin"] = "*"
    resposta.headers["Access-Control-Allow-Headers"] = "Content-Type"
    resposta.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
    return resposta

# Registro do arquivo Blueprint (Exemplos)!
# name= - Dá um nome único para a Blueprint (o Flask não aceita dois nomes iguais).
app.register_blueprint(calculadora_bp)
app.register_blueprint(condicionais_calculos_bp)
app.register_blueprint(media_bp)
app.register_blueprint(laco_repeticao_bp, name="laco_repeticao_exemplo")
app.register_blueprint(carrinho_compra_bp)
app.register_blueprint(arquivos_exemplo_bp)
app.register_blueprint(api_cotacao_bp, name="api_cotacao_dolar")

# Registro do arquivo Blueprint (Exercícios)!
app.register_blueprint(exercicio_1_bp)
app.register_blueprint(exercicio_2_bp)
app.register_blueprint(exercicio_3_bp)
app.register_blueprint(exercicio_4_bp)
app.register_blueprint(exercicio_5_bp)
app.register_blueprint(colecoes_bp)
app.register_blueprint(colecoes_ganhos_bp)
app.register_blueprint(colecoes_login_bp)

# url_prefix - As rotas de c_condicionais repetem as de f_chamadas (mesma URL),
# então ficam em /condicionais/... (ex.: /condicionais/calculo_media_ponderada).
app.register_blueprint(operadores_calculos_bp_1, name="operadores_calculadora_1", url_prefix="/condicionais")
app.register_blueprint(operadores_calculos_bp_2, name="operadores_calculadora_2", url_prefix="/condicionais")
app.register_blueprint(operadores_calculos_bp_3, name="operadores_calculadora_3", url_prefix="/condicionais")
app.register_blueprint(operadores_calculos_bp_4, name="operadores_calculadora_4", url_prefix="/condicionais")
app.register_blueprint(operadores_calculos_bp_5, name="operadores_calculadora_5", url_prefix="/condicionais")

app.register_blueprint(laco_repeticao_bp_1, name="laco_repeticao_exercicio_1")
app.register_blueprint(laco_repeticao_bp_2, name="laco_repeticao_exercicio_2")

# url_prefix - /listar-arquivos já existe no exemplo, então o exercício fica em /exercicio/...
app.register_blueprint(arquivos_exercicio_bp, url_prefix="/exercicio")

# Exercícios - Chamadas JS (fetch) com Python.
app.register_blueprint(operadores_bp)
app.register_blueprint(conversor_temperatura_bp)
app.register_blueprint(juros_simples_bp)
app.register_blueprint(estoque_bp)
app.register_blueprint(dividir_conta_bp)

# Exercício - Chamando API externa (ViaCEP).
app.register_blueprint(api_cep_bp, name="api_buscar_cep")

# def - função para retorno de uma mensagem.
# def - function nativa do python.
@app.get("/primeira-chamada")
def primeiro_teste():
    return "Projeto Flask funcionando!"

@app.get("/segunda-chamada")
def segundo_teste():
    return "Seja bem vindo(a) ao curso de Lógica de Programação com Python!"

# Permite rodar também com: python app.py (no Docker o comando é "flask run").
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5009, debug=True)