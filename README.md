# Assistente Virtual Crystal Hotels (Microsoft Foundry)

Este projeto implementa um agente de IA conversacional no Microsoft Foundry para automatizar o atendimento aos hóspedes do Crystal Hotels. O assistente responde a dúvidas sobre políticas internas, horários, cardápios, serviços de spa e atrações locais com base em uma base de conhecimento controlada, utilizando autenticação segura via Microsoft Entra ID e citações obrigatórias das fontes consultadas.

## Recursos do Agente

**O que o agente pode fazer:**
- Responder perguntas factuais sobre horários de check-in, check-out, café da manhã e políticas de pets.
- Consultar e cruzar informações de múltiplos documentos oficiais do hotel na mesma resposta.
- Citar exatamente o documento de origem no formato `[Fonte: nome do arquivo]`.
- Solicitar esclarecimentos de forma educada quando a pergunta do hóspede for ambígua.

**O que o agente não faz (Limites de segurança):**
- Não fornece orientações médicas, jurídicas ou instruções de emergência, redirecionando o hóspede para a recepção ou serviços locais.
- Não inventa políticas, preços ou serviços que não constem nos documentos carregados.
- Não responde perguntas fora do contexto da hospedagem (como finanças, esportes ou assuntos gerais).

## Configuração e Execução do Código

### Pré-requisitos
- Python 3.9 ou superior instalado.
- CLI do Azure (Azure CLI) instalada.
- Conta no Microsoft Entra ID com a função `Foundry Agent Consumer` ou `Foundry User` atribuída ao projeto no Azure.

### Instalação
1. Instale as bibliotecas necessárias:
   ```bash
   pip install azure-identity openai
   ```
2. Faça login na sua conta do Azure pelo terminal:
   ```bash
   az login
   ```
3. Abra o arquivo `hotel_agent_client.py` e substitua os placeholders `<resource>`, `<project>` e `<agent-name>` pelos dados do seu ambiente no Microsoft Foundry.

### Execução
```bash
python hotel_agent_client.py
```

## Demonstração

O vídeo abaixo apresenta uma simulação local em Python demonstrando o fluxo esperado de solicitação e resposta do agente `crystal-hotels-assistant` (uma consulta factual com citação de múltiplas fontes e uma pergunta médica bloqueada pelos limites de segurança). A execução gravada não realiza chamadas reais a um endpoint pago do Azure; o código de integração real (com placeholders e autenticação via Microsoft Entra ID) está disponível em `hotel_agent_client.py`.

- [Gravação da Demonstração (Google Drive)](https://drive.google.com/file/d/1TzrDvEFgvUydu3bREDHp_K1jVcUuFFeh/view?usp=sharing)

## Links do Projeto
- [Documentação da Arquitetura](./ARCHITECTURE.md)
- [Exemplo de Código Comentado](./hotel_agent_client.py)