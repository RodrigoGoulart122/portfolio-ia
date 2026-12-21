instrucoes = "Você é o assistente da Loja Exemplo. Seja educado."

cliente = {
    "nome": "Ana",
    "pedido": "4521",
    "produto": "Fone de ouvido",
}

def montar_mesa(instrucoes, cliente, mensagem):
    return f"""{instrucoes}

<cliente>
Nome: {cliente['nome']}
Pedido {cliente['pedido']}: {cliente['produto']}
</cliente>

Cliente: {mensagem}"""

mesa = montar_mesa(instrucoes, cliente, "Meu pedido ainda não chegou")
print(mesa)