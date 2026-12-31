from dotenv import load_dotenv
import anthropic

load_dotenv()                      # lê a chave do arquivo .env
cliente = anthropic.Anthropic()    # usa a ANTHROPIC_API_KEY automaticamente

resposta = cliente.messages.create(
    model="claude-haiku-5-5",      # o modelo mais rápido e barato, ótimo para estudar
    max_tokens=300,
    system="Você é um professor de IA. Responda em português, em até 3 frases.",
    messages=[{"role": "user", "content": "O que é uma janela de contexto?"}],
)

print(resposta.content[0].text)
print("---")
print("Tokens de entrada:", resposta.usage.input_tokens)
print("Tokens de saída:", resposta.usage.output_tokens)