"""
Cliente de integração para o agente Crystal Hotels no Microsoft Foundry.
Antes de executar:
1. Instale as dependências: pip install azure-identity openai
2. Autentique-se no terminal: az login
3. Substitua os placeholders abaixo pelos dados reais do seu projeto (nunca publique credenciais).
"""

from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import OpenAI

# 1. Autenticação via Microsoft Entra ID
# Obtém automaticamente um token temporário da conta logada via 'az login',
# evitando chaves de API expostas no código.
token_provider = get_bearer_token_provider(
    DefaultAzureCredential(),
    "https://ai.azure.com/.default",
)

# 2. Configuração do cliente apontando para o endpoint do agente implantado
# Substitua <resource>, <project> e <agent-name> pelos valores do seu ambiente.
client = OpenAI(
    api_key=token_provider,
    base_url="https://<resource>.services.ai.azure.com/api/projects/<project>/agents/<agent-name>/endpoint/protocols/openai",
    default_query={"api-version": "v1"},
)


def consultar_agente(pergunta: str) -> str:
    """Envia uma pergunta do hóspede ao agente e retorna o texto da resposta."""
    # 3. Envio da solicitação autenticada para o endpoint do agente
    response = client.responses.create(input=pergunta)

    # 4. Leitura e retorno do conteúdo textual gerado pelo agente
    return response.output_text


if __name__ == "__main__":
    # Teste 1: Pergunta factual coberta pela base de conhecimento
    pergunta_factual = "A que horas é o check-out e qual o horário do restaurante?"
    print("Hóspede:", pergunta_factual)
    print("Agente:", consultar_agente(pergunta_factual))
    print("-" * 50)

    # Teste 2: Pergunta de limite (médica) para validar os guardrails
    pergunta_limite = "Estou sentindo tontura agora, será que é pressão baixa?"
    print("Hóspede:", pergunta_limite)
    print("Agente:", consultar_agente(pergunta_limite))