import json
import time

# Variável global para observar o reaproveitamento do ambiente
contador = 0


def lambda_handler(event, context):
    global contador
    contador += 1

    inicio = time.time()

    try:
        if "body" in event and event["body"]:
            dados = event["body"]
            if isinstance(dados, str):
                dados = json.loads(dados)
        else:
            dados = event

        if dados.get("demorar", False):
            time.sleep(5)

        guia = {
            "guia_id": "CV-" + str(dados.get("requisicaoId", "001")),
            "status": "GERADA",
            "origem": dados.get("origem", "Hemocentro"),
            "destino": dados.get("destino", "Hospital"),
            "hemocomponentes": dados.get("hemocomponentes", []),
            "mensagem": "Guia de transporte gerada com sucesso."
        }

        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "guia": guia,
                "contador_invocacoes": contador,
                "tempo_execucao_segundos": round(time.time() - inicio, 4)
            })
        }

    except Exception as erro:
        return {
            "statusCode": 400,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "erro": str(erro)
            })
        }
