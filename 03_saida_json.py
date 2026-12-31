import json
from dotenv import load_dotenv
import anthropic

load_dotenv()
cliente = anthropic.Anthropic()

pedido = "Quero um campo de observação na tela de pedidos para os vendedores anotarem combinados com o cliente."

instrucoes = """Você é um analista de negócio de uma consultoria OutSystems.
Transforme o pedido do cliente em uma história de usuário.
Responda SOMENTE com um JSON válido, sem texto antes ou depois, neste formato:
{"historia": "Eu como ... quero ... para que ...",
 "criterios": ["Dado ..., quando ..., então ..."],
 "perguntas_para_o_cliente": ["..."]}"""

resposta = cliente.messages.create(
    model="claude-haiku-5-5",
    max_tokens=800,
    system=instrucoes,
    messages=[{"role": "user", "content": f"<pedido>{pedido}</pedido>"}],
)

texto = resposta.content[0].text

try:
    dados = json.loads(texto)          # transforma o texto em dicionário Python
except json.JSONDecodeError:
    print("O modelo não devolveu um JSON válido:")
    print(texto)
    raise SystemExit

print("HISTÓRIA:", dados["historia"])
print("\nCRITÉRIOS:")
for criterio in dados["criterios"]:
    print(" -", criterio)
print("\nPERGUNTAS PARA O CLIENTE:")
for pergunta in dados["perguntas_para_o_cliente"]:
    print(" -", pergunta)