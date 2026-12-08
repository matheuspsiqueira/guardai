# Skills do GuardAI

## O que é uma skill

Uma **skill** é um guia passo a passo que ensina o agente a executar uma tarefa específica bem feita. Em vez de deixar o agente improvisar, a skill dá um processo claro a seguir.

Cada skill fica em uma pasta com um arquivo `SKILL.md`, no formato do padrão aberto de skills para agentes. O que faz o GuardAI usar a skill é o registro dela no `AGENTS.md`.

## Skills disponíveis

| Skill | O que faz |
|-------|-----------|
| [`vulnerability-analysis`](vulnerability-analysis/README.md) | Analisa vulnerabilidades perguntando o contexto antes, avaliando impacto, probabilidade e severidade e orientando a correção |

## Como o agente usa as skills

A pessoa não precisa "chamar" a skill. Basta conversar de forma natural. O agente identifica a necessidade e aplica a skill certa por trás dos panos.

A lista oficial de skills, com quando usar cada uma, fica na seção **Skills** do [`AGENTS.md`](../AGENTS.md).

## Como criar uma nova skill

1. Crie uma pasta dentro de `skills/` com um nome curto em inglês.
2. Adicione um arquivo `SKILL.md` com o cabeçalho (`name`, igual ao nome da pasta, e `description`, que diz quando usar a skill) e o processo passo a passo. Use a skill existente como modelo.
3. Registre a skill na tabela da seção **Skills** do `AGENTS.md` e na tabela deste arquivo.

Mantenha a skill curta e direta. Ela é lida pelo agente a cada uso, então cada linha a mais custa tokens.