
# Security Basics — Fundamentos de Segurança

## 1. Application Security (AppSec)

Application Security é a prática de identificar, prevenir e corrigir vulnerabilidades durante o desenvolvimento e a manutenção de aplicações.

Objetivos principais:
- Proteger a confidencialidade dos dados.
- Preservar a integridade das informações.
- Garantir a disponibilidade dos serviços.
- Reduzir a superfície de ataque.
- Aplicar segurança durante todo o ciclo de desenvolvimento.

## 2. Princípios fundamentais

### Confidencialidade
Somente pessoas e sistemas autorizados devem acessar informações protegidas.

### Integridade
Os dados devem permanecer corretos e não podem ser modificados sem autorização.

### Disponibilidade
Sistemas e informações devem estar acessíveis quando necessários.

### Princípio do menor privilégio
Cada usuário, processo ou serviço deve possuir somente as permissões necessárias para executar suas funções.

### Defesa em profundidade
Utilizar várias camadas de segurança para reduzir o impacto de uma falha isolada.

## 3. Classificação de vulnerabilidades

### CWE
Common Weakness Enumeration é uma base de classificação de fraquezas comuns em software.

Exemplos:
- CWE-89: SQL Injection.
- CWE-79: Cross-Site Scripting (XSS).
- CWE-22: Path Traversal.
- CWE-287: Improper Authentication.

### OWASP
OWASP fornece projetos, padrões e orientações para segurança de aplicações.

O OWASP Top 10 apresenta categorias de riscos importantes para aplicações web.

### MITRE ATT&CK
MITRE ATT&CK documenta táticas e técnicas utilizadas por adversários.

Não deve ser confundido com CWE:
- CWE descreve fraquezas.
- ATT&CK descreve comportamentos e técnicas de ataque.

## 4. SQL Injection

SQL Injection ocorre quando entradas controladas pelo usuário são incorporadas indevidamente a comandos SQL.

### Causa comum
Construção de consultas por concatenação ou interpolação de strings sem parametrização.

### Exemplo vulnerável

```python
query = f"SELECT * FROM users WHERE username = '{username}'"
```

### Correção

```python
query = "SELECT * FROM users WHERE username = ?"
resultado = conn.execute(query, (username,))
```

### Classificação
- CWE-89.
- OWASP: categoria Injection no contexto do OWASP Top 10 de 2021.

### Prevenção
- Utilizar consultas parametrizadas.
- Evitar concatenação de entradas em comandos SQL.
- Aplicar o princípio do menor privilégio ao usuário do banco.
- Não armazenar senhas em texto puro.
- Não expor informações sensíveis em logs.

## 5. Autenticação e senhas

Boas práticas:
- Armazenar senhas utilizando algoritmos próprios para hashing de senhas, como Argon2id, bcrypt ou scrypt.
- Nunca armazenar senhas em texto puro.
- Implementar proteção contra tentativas automatizadas de login.
- Utilizar autenticação multifator quando apropriado.
- Não revelar se o usuário ou a senha estão incorretos de maneira que facilite enumeração de contas.

## 6. Processo básico de análise AppSec

1. Entender a aplicação e seu contexto.
2. Confirmar o escopo e a autorização.
3. Identificar possíveis vulnerabilidades.
4. Avaliar probabilidade e impacto.
5. Classificar utilizando CWE e referências OWASP.
6. Propor correções.
7. Validar as correções com testes.
8. Documentar evidências e resultados.

## 7. Regras para o agente

- Priorizar exemplos seguros e laboratórios controlados.
- Não presumir autorização para testar sistemas de terceiros.
- Não inventar resultados de testes.
- Explicar a diferença entre vulnerabilidade, ameaça e risco.
- Justificar avaliações de severidade.
- Adaptar explicações ao nível de conhecimento do usuário.
- Sempre explicar como validar uma correção.
