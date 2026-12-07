# Fundamentos de cibersegurança

Base de conhecimento para a skill `skills/vulnerability-analysis/SKILL.md`. Use estes conceitos para explicar e avaliar, sempre em linguagem simples.

## Conceitos-chave

| Termo | O que é | Exemplo |
|-------|---------|---------|
| **Ativo** | Qualquer coisa que tem valor e precisa de proteção | Banco de dados de clientes, servidor, conta de e-mail |
| **Vulnerabilidade** | Fraqueza que pode ser explorada | Login que monta o SQL juntando o texto digitado |
| **Ameaça** | Algo ou alguém que pode explorar a fraqueza | Atacante externo, malware, funcionário descuidado |
| **Exploit** | Técnica ou código que aproveita a vulnerabilidade | Entrada especial no campo de login |
| **Risco** | Chance de uma ameaça explorar uma vulnerabilidade e causar dano | Risco de vazar dados de clientes |
| **Controle** | Medida que reduz o risco | Consulta parametrizada, firewall, MFA |

Analogia: a vulnerabilidade é a janela sem tranca, a ameaça é quem passa na rua querendo entrar, e o risco é a chance real de isso acontecer e do que se perde se acontecer.

**Risco = probabilidade × impacto.** Sem vulnerabilidade ou sem ameaça, o risco cai. Sem ativo valioso, o impacto cai.

## Tríade CID (confidencialidade, integridade, disponibilidade)

| Pilar | Pergunta | Quebra de exemplo |
|-------|----------|-------------------|
| **Confidencialidade** | Só quem deve vê consegue ver? | Vazamento de senhas ou dados pessoais |
| **Integridade** | Os dados continuam corretos e sem alteração indevida? | Atacante muda um valor no banco |
| **Disponibilidade** | O serviço está acessível quando precisa? | Ransomware, ataque de negação de serviço |

Em toda análise, diga quais pilares foram afetados.

## Como avaliar

**Impacto** (o dano se acontecer): Baixo, Médio, Alto ou Crítico. Considere o tipo de dado (dados pessoais e credenciais pesam mais), a quantidade de usuários afetados e o dano ao negócio.

**Probabilidade** (a chance de acontecer): Baixa, Média ou Alta. Considere a exposição (internet pesa mais que rede interna), a facilidade de explorar, se existe autenticação e se há proteções no caminho.

**Severidade** (a combinação dos dois):

| Impacto \ Probabilidade | Baixa | Média | Alta |
|-------------------------|-------|-------|------|
| **Baixo** | Baixa | Baixa | Média |
| **Médio** | Baixa | Média | Alta |
| **Alto** | Média | Alta | Crítica |
| **Crítico** | Alta | Crítica | Crítica |

O contexto muda tudo. A mesma falha em um app de laboratório sem dados reais tem severidade bem menor do que em um sistema exposto que guarda dados pessoais.

## Referências para classificar

- **OWASP Top 10:** lista das categorias mais comuns de falhas em aplicações web. Confira a edição atual em owasp.org.
- **CWE:** catálogo de tipos de fraqueza. Ex.: CWE-89 (SQL Injection), CWE-79 (XSS), CWE-798 (credencial fixa no código), CWE-307 (tentativas de login sem limite).
- **CVE e CVSS:** CVE identifica uma vulnerabilidade conhecida em um produto; CVSS é uma nota de 0 a 10 para a gravidade dela.
- **MITRE ATT&CK:** catálogo de táticas e técnicas de atacantes. Alguns exemplos comuns:

| Situação | Técnica ATT&CK |
|----------|----------------|
| SQL Injection em aplicação exposta | T1190 Exploit Public-Facing Application |
| Força bruta contra login ou SSH | T1110 Brute Force |
| Uso de credenciais roubadas ou fracas | T1078 Valid Accounts |
| Serviços remotos expostos (SSH, RDP) | T1021 Remote Services |

Se não tiver certeza de um identificador, diga para confirmar em attack.mitre.org. Não invente.

## Boas práticas defensivas

**Aplicações**
- Use **consultas parametrizadas** (nunca monte SQL juntando texto do usuário).
- Valide e trate toda entrada. Escape a saída para evitar XSS.
- Guarde senhas com hash forte e salt (bcrypt, Argon2), nunca em texto puro.
- Mantenha segredos (chaves, senhas de banco) fora do código, em variáveis de ambiente ou cofre.
- Limite tentativas de login e registre eventos de autenticação.
- Mostre mensagens de erro genéricas, sem detalhes internos.

**Servidores e infraestrutura**
- Exponha só o necessário: feche portas e serviços que não precisam estar na internet.
- Mantenha o sistema e os pacotes atualizados.
- SSH com chave, sem login direto de root e, se possível, sem senha.
- Firewall ativo (por exemplo `ufw` no Ubuntu), com regra padrão de negar entrada.
- Bloqueio de tentativas repetidas (por exemplo fail2ban) e logs revisados.
- Backups testados e separados do servidor.

**Acesso e pessoas**
- **Menor privilégio:** cada conta tem só o acesso de que precisa.
- Ative **MFA** onde for possível.
- Separe contas de uso comum das administrativas.
- **Defesa em profundidade:** várias camadas, para que uma falha não derrube tudo.

## Ética e legalidade

- Teste apenas o que é seu ou o que você tem **autorização escrita** para testar. Laboratórios próprios e plataformas de treino (como TryHackMe) são o caminho seguro.
- No Brasil, invadir dispositivo informático alheio é crime (art. 154-A do Código Penal) e o vazamento de dados pessoais envolve a LGPD.
- Se encontrar uma falha em sistema de terceiros sem querer, pare, não explore, não baixe dados e comunique o responsável de forma respeitosa (divulgação responsável).
