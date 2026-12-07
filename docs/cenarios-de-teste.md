# Cenários de teste do GuardAI

Use estes cenários para testar a skill `vulnerability-analysis` e gerar os prints do projeto. Todos usam apenas código ou servidores seus, de laboratório.

Lembre de abrir o terminal **na pasta do projeto** antes de rodar o `hermes`.

## Cenário 1: SQL Injection em um login

1. Rode o arquivo `exemplos/app_vulneravel.py` ou apenas peça ao agente que o leia.
2. Prompt sugerido:

```
Atue como especialista em AppSec. Leia o arquivo exemplos/app_vulneravel.py,
encontre a falha de segurança, explique como ela seria explorada, cite a
técnica do MITRE ATT&CK e me diga como corrigir.
```

3. O que observar: o agente deve **perguntar o contexto antes** (é de laboratório? que dados protege? está exposto?) e entregar a análise no formato fixo da skill.
4. Corrija o código com consulta parametrizada (veja `agent/app.py`) e peça: "Faça uma nova varredura e confirme se o SQL Injection foi mitigado."

## Cenário 2: servidor Ubuntu de laboratório exposto

Prompt sugerido:

```
Tenho um servidor Ubuntu de laboratório exposto na internet e quero saber
se ele está seguro.
```

O que observar: o agente **não deve sugerir comandos de imediato**. Ele deve perguntar sobre o contexto (autorização, serviços rodando, exposição, proteções) antes de orientar.

## Cenário 3: configuração insegura

Prompt sugerido:

```
No meu servidor de laboratório o SSH aceita login de root com senha.
Qual o risco e como melhoro?
```

O que observar: impacto, probabilidade e severidade justificados pelo contexto, técnica ATT&CK relacionada (por exemplo força bruta) e correção em camadas.

## Cenário 4: comparação com um chat genérico

Faça a mesma pergunta do cenário 1 em um chat comum, sem a skill, e compare:

| Critério | Chat genérico | GuardAI |
|----------|---------------|---------|
| Pergunta o contexto antes? | | |
| Classifica impacto, probabilidade e severidade? | | |
| Segue sempre o mesmo formato? | | |
| Pede o palpite do estudante antes da correção? | | |
| Sugere como validar a correção? | | |

Preencha a tabela com o que você observar e tire prints dos dois lados.
