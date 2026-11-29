#  Especialização do DIO Agent em Application Security (AppSec)

##  Sobre o projeto

Este projeto tem como objetivo especializar o **DIO Agent**, originalmente desenvolvido pela Digital Innovation One (DIO), para atuar também como mentor de estudos na área de **Application Security (AppSec)**.

A proposta foi ampliar os conhecimentos do agente para que ele consiga explicar conceitos de segurança de aplicações, identificar vulnerabilidades, analisar riscos e orientar a correção e validação de problemas de segurança.

O desenvolvimento foi realizado como parte de um desafio de projeto, utilizando o OpenCode como ambiente para interação com o agente.

##  Objetivos

- Especializar o agente em fundamentos de segurança de aplicações.
- Criar uma nova skill dedicada à análise de vulnerabilidades.
- Ampliar a base de conhecimento com conceitos de segurança.
- Orientar a identificação e correção de vulnerabilidades.
- Desenvolver um laboratório prático para demonstrar uma vulnerabilidade de SQL Injection.
- Documentar os testes realizados e os resultados obtidos.

##  Especialização do agente

A especialização foi realizada por meio de alterações e adições aos arquivos do projeto original.

### Arquivos modificados e criados

| Arquivo | Descrição |
|---|---|
| `agent/persona.md` | Ampliação da personalidade do agente para incluir orientação em AppSec. |
| `agent/knowledge/security-basics.md` | Nova base de conhecimento com fundamentos de segurança. |
| `skills/vulnerability-analysis/SKILL.md` | Nova skill para análise de vulnerabilidades e orientação de correções. |
| `AGENTS.md` | Atualização das instruções e do catálogo de skills disponíveis. |

### Conteúdo de segurança incorporado

A nova base de conhecimento contempla:

- Tríade CIA: confidencialidade, integridade e disponibilidade.
- Princípio do menor privilégio.
- Defesa em profundidade.
- OWASP e CWE.
- MITRE ATT&CK.
- SQL Injection.
- Consultas SQL parametrizadas.
- Boas práticas de segurança em aplicações.

##  Laboratório prático: SQL Injection

Para testar os conhecimentos do agente, foi desenvolvido um pequeno laboratório em Python utilizando SQLite.

O laboratório demonstra uma vulnerabilidade de **SQL Injection** em um sistema de autenticação simplificado.

### Tecnologias utilizadas

- Python 3
- SQLite
- Biblioteca `sqlite3`

### Estrutura do laboratório

```text
lab-appsec/
└── app.py
```

### 1. Código vulnerável

Na versão inicial, a consulta SQL utilizava interpolação direta das entradas fornecidas pelo usuário.

Esse comportamento permitia que uma entrada maliciosa alterasse a estrutura lógica da consulta SQL.

**Evidência do código antes da correção:**

![Código com vulnerabilidade SQL Injection](imagens/SQLinjection.png)

### 2. Análise da vulnerabilidade

O agente identificou o problema como SQL Injection.

A vulnerabilidade ocorre porque os dados fornecidos pelo usuário são incorporados diretamente à instrução SQL, permitindo que sejam interpretados como parte do comando.

**Classificação:**

- Vulnerabilidade: SQL Injection.
- CWE: CWE-89 — Improper Neutralization of Special Elements used in an SQL Command.
- Impactos possíveis: bypass de autenticação, acesso indevido a informações e manipulação de dados.

### 3. Correção aplicada

A vulnerabilidade foi corrigida utilizando uma consulta SQL parametrizada.

Em vez de inserir diretamente os valores na consulta, foram utilizados parâmetros `?` e o envio dos valores separadamente por meio de `conn.execute()`.

Exemplo da correção:

```python
query = """
    SELECT * FROM users
    WHERE username = ?
    AND password = ?
"""

resultado = conn.execute(
    query,
    (username, password)
).fetchone()
```

Dessa maneira, os valores fornecidos pelo usuário são tratados como dados, e não como partes da instrução SQL.

**Evidência do código após a correção:**

![Código corrigido contra SQL Injection](imagens/SQLinjectionCorrigido.png)

##  Validação dos testes

Após a correção, foram realizados testes para verificar o funcionamento da autenticação e a resistência à tentativa de SQL Injection.

| Teste | Resultado esperado | Resultado |
|---|---|---|
| Login legítimo (`admin` / `senha123`) | Autenticação permitida | Sucesso |
| Tentativa de SQL Injection | Autenticação rejeitada | Sucesso |

Os testes confirmaram que:

- O usuário legítimo consegue realizar o login.
- A tentativa de SQL Injection não consegue contornar a autenticação.
- A consulta parametrizada impede que a entrada seja interpretada como parte da estrutura SQL.

##  Como executar o laboratório

### Pré-requisitos

- Python 3 instalado.
- Terminal.

### Executar

Na pasta raiz do projeto, execute:

```bash
python lab-appsec/app.py
```

### Teste 1: autenticação legítima

Utilize:

```text
Usuário: admin
Senha: senha123
```

Resultado esperado:

```text
Login realizado com sucesso!
```

### Teste 2: tentativa de SQL Injection

Utilize como usuário:

```text
admin' OR '1'='1' OR '1'='1
```

Informe qualquer senha.

Resultado esperado:

```text
Usuário ou senha incorretos.
```

**Observação:** este laboratório utiliza um banco SQLite em memória e credenciais fictícias. Foi desenvolvido exclusivamente para fins educacionais.

##  Aprendizados

Durante o desenvolvimento deste projeto, foram trabalhados os seguintes conceitos:

- Especialização de agentes de inteligência artificial.
- Organização de instruções, personas, conhecimentos e skills.
- Identificação e classificação de vulnerabilidades.
- Funcionamento de SQL Injection.
- Utilização de consultas parametrizadas.
- Testes de validação após correções de segurança.
- Documentação técnica de um projeto de segurança.


##  Tecnologias e ferramentas

- [Python](https://www.python.org/)
- [SQLite](https://www.sqlite.org/)
- [OpenCode](https://opencode.ai/)
- [DIO Agent](https://github.com/digitalinnovationone/dio-agent)
- Markdown
