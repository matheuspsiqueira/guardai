# GuardAI

> Uma especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para análise defensiva de vulnerabilidades, feita só com arquivos Markdown.

Projeto final do bootcamp **Cibersegurança do Zero à Prática** (DIO). Nenhum modelo foi treinado: o agente aprende pelo que está escrito nos arquivos.

## A especialização e por quê

O DIO Agent é um mentor de estudos. O GuardAI o transforma em um **mentor de cibersegurança** que, em vez de responder direto, age como um analista de segurança:

- pergunta o contexto antes de sugerir qualquer comando;
- avalia **impacto, probabilidade e severidade**;
- explica a exploração em nível conceitual e cita a técnica do MITRE ATT&CK;
- orienta a correção, valida e ensina a prevenir.

**Por que:** quem está começando em cibersegurança costuma pular para a ferramenta ou o comando. Um bom analista começa pelo contexto e pelo risco. A especialização ensina esse hábito.

## Arquivos criados ou alterados

| Arquivo | O que mudou |
|---------|-------------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **Novo.** O roteiro da análise, com regras defensivas e formato fixo de relatório |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | **Novo.** Explica a skill para pessoas |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **Novo.** Vulnerabilidade, ameaça, risco, tríade CID, severidade, referências e boas práticas |
| [`agent/persona.md`](agent/persona.md) | **Alterado.** Seção de especialização em cibersegurança |
| [`AGENTS.md`](AGENTS.md) | **Alterado.** Skill na tabela, base de conhecimento e regras da especialização |
| [`exemplos/app_vulneravel.py`](exemplos/app_vulneravel.py) | **Novo.** Login vulnerável a SQL Injection, só para laboratório |
| [`agent/app.py`](agent/app.py) | Versão corrigida, com consulta parametrizada |
| [`docs/cenarios-de-teste.md`](docs/cenarios-de-teste.md) | **Novo.** Cenários e prompts de teste |
| Removidos | **Removidos.** Skills, conhecimentos e docs específicos da plataforma DIO (plano de estudos, destravar desafio, Carreira AI Builder, glossário etc.), para manter só a especialização em cibersegurança. |

## Como rodar

1. Instale o Hermes ([documentação](https://hermes-agent.nousresearch.com/docs)). No Windows, pelo PowerShell:

   ```powershell
   iex (irm https://hermes-agent.nousresearch.com/install.ps1)
   ```

2. Clone este repositório:

   ```bash
   git clone https://github.com/matheuspsiqueira/guardai.git
   ```

3. Abra um terminal **dentro da pasta do projeto** (no VS Code, abra a pasta `guardai`) e rode:

   ```bash
   hermes
   ```

   Aberto em outro lugar, o Hermes não encontra os arquivos do agente.

4. Converse. Exemplo: *"Tenho um servidor Ubuntu de laboratório exposto na internet."* O agente deve perguntar o contexto antes de qualquer comando. Mais cenários em [`docs/cenarios-de-teste.md`](docs/cenarios-de-teste.md).

## A melhoria escolhida: relatório sempre no mesmo formato

A skill obriga o agente a entregar cada análise com os mesmos campos (falha, técnica ATT&CK, tríade CID, impacto, probabilidade, severidade, correção, prioridade, validação e risco residual). Assim dá para **comparar casos diferentes** lado a lado. A severidade sai de uma matriz impacto × probabilidade descrita em `security-basics.md`, o que reduz o achismo.

## Evidências

### Cenário 1: SQL Injection em um login

#### Perguntas de contexto do agente
Antes de analisar, o agente pergunta se o código é de laboratório e se usa dados reais.

![Perguntas de contexto](docs/prints/cenario1/perguntas-contexto.png)

#### Análise do app.py
Relatório no formato fixo da skill, com impacto, probabilidade e severidade.

![Análise do app.py](docs/prints/cenario1/analise-app.png)

#### Validação da correção
Nova varredura confirmando que o SQL Injection foi mitigado.

![Correção apontada pelo agente](docs/prints/cenario1/validacao.png)
![Resultado da nova varredura](docs/prints/cenario1/validacao2.png)

### Cenário 2: servidor Ubuntu de laboratório
O agente pergunta o contexto antes de sugerir qualquer comando.

![Pergunta de contexto no cenário 2](docs/prints/cenario2/pergunta-contexto.png)

## Limites e ética

Use apenas código e servidores seus ou de laboratório. O agente recusa analisar alvos de terceiros sem autorização e não gera exploits funcionais nem malware.

## Créditos

Baseado no [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da Digital Innovation One.
