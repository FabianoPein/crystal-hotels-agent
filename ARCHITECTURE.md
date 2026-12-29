# Arquitetura do Agente Crystal Hotels

Esta documentação descreve os componentes reais e o fluxo de dados do agente `crystal-hotels-assistant` implantado no Microsoft Foundry.

## Componentes Principais

1. **Modelo de Linguagem:** Modelo implantado no Microsoft Foundry (ex.: `gpt-5.4-mini`) configurado com temperatura baixa para garantir consistência factual nas respostas.
2. **Base de Conhecimento (Pesquisa de Arquivos):** Repositório vetorial contendo cinco documentos oficiais do hotel devidamente nomeados:
   - `Políticas do hotel.docx`
   - `Restaurant menus.docx`
   - `Lista de serviços de spa.docx`
   - `Guia da Região.docx`
   - `Compilação de perguntas frequentes.docx`
3. **Prompt do Sistema e Personalidade:** Configurado com a variante **Concierge** (tom polido e consultivo) e regras explícitas de busca em todos os arquivos, priorização de políticas para regras oficiais, priorização de cardápios para alimentação e citação obrigatória no padrão `[Fonte: nome do arquivo]`.
4. **Limites de Segurança (Guardrails):** Restrições diretas nas instruções que proíbem aconselhamento médico, jurídico ou de emergência, além de bloquear suposições quando a informação não existe nos documentos.
5. **Autenticação e Acesso:** Integração via endpoint HTTPS protegido por Microsoft Entra ID (`DefaultAzureCredential`), eliminando o uso de chaves de API fixas no código.

## Fluxo de Solicitação e Resposta

```text
[Hóspede no App/Chat]
        |
        | 1. Envia pergunta em texto
        v
[Aplicativo Cliente (Python)]
        |
        | 2. Obtém token Bearer via Microsoft Entra ID (az login / RBAC)
        v
[Endpoint do Agente no Microsoft Foundry]
        |
        | 3. Valida permissão e aplica Prompt do Sistema + Limites de Segurança
        v
[Ferramenta de Pesquisa de Arquivos]
        |
        | 4. Recupera trechos relevantes dos 5 documentos .docx
        v
[Modelo de Linguagem]
        |
        | 5. Gera resposta fundamentada em tom Concierge + [Fonte: arquivo]
        v
[Aplicativo Cliente (Python)]
        |
        | 6. Exibe a resposta final ao hóspede
        v
[Hóspede no App/Chat]
```