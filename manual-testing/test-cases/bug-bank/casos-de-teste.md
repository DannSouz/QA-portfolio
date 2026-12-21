# Casos de Teste — Cadastro (Bug Bank)

- **Aplicação sob teste:** [Bug Bank](https://bugbank.netlify.app/)
- **Módulo:** Cadastro de Nova Conta
- **Tipos de teste:** Funcional (Positivo, Negativo) e Validação de Mensagens
- **Evidências visuais (PDF):** [casos-de-teste-cadastro-bug-bank.pdf](./casos-de-teste-cadastro-bug-bank.pdf)

---

## Resumo de Execução

| ID | Cenário | Tipo | Status | Defeito Associado |
| :--- | :--- | :--- | :---: | :--- |
| **CT01** | Cadastro com dados válidos e saldo inicial | Positivo | ✅ PASS | — |
| **CT02** | Cadastro com campo E-mail obrigatório em branco | Negativo | ❌ FAIL | [BUG-001](../../bug-reports/BUG-001-email-obrigatorio.md) |
| **CT03** | Cadastro com e-mail em formato inválido | Negativo | ✅ PASS | — |

---

## CT01 — Cadastro com dados válidos

- **Pré-condição:** Usuário na tela inicial do Bug Bank com o modal de **Registrar** aberto.
- **Massa de dados:** E-mail válido, Nome preenchido, Senha e Confirmação de Senha iguais, opção *"Criar conta com saldo?"* ativada.

```gherkin
Dado que estou na tela de cadastro do Bug Bank
Quando preencho todos os campos obrigatórios com dados válidos
  E ativo a opção "Criar conta com saldo"
  E clico em "Cadastrar"
Então o sistema deve exibir o modal de confirmação com o número da conta criada
  E a conta deve iniciar com saldo de R$ 1.000,00
```

- **Resultado Obtido:** Conta criada com sucesso, número da conta exibido e saldo inicial de `R$ 1.000,00` confirmado.
- **Status:** ✅ PASS

---

## CT02 — E-mail obrigatório em branco

- **Pré-condição:** Usuário no formulário de cadastro do Bug Bank.
- **Massa de dados:** Campo E-mail vazio; demais campos preenchidos com dados válidos.

```gherkin
Dado que estou na tela de cadastro do Bug Bank
Quando deixo o campo "E-mail" em branco
  E preencho Nome, Senha e Confirmação de Senha corretamente
  E clico em "Cadastrar"
Então o sistema deve bloquear o cadastro
  E exibir a mensagem de validação "Email não pode ser vazio"
```

- **Resultado Obtido:** O sistema bloqueou o cadastro, mas exibiu a mensagem `"É campo obrigatório"` em vez de `"Email não pode ser vazio"`.
- **Status:** ❌ FAIL → Registrado em [BUG-001](../../bug-reports/BUG-001-email-obrigatorio.md).

---

## CT03 — Cadastro com e-mail em formato inválido

- **Pré-condição:** Usuário no formulário de cadastro do Bug Bank.
- **Massa de dados:** E-mail sem domínio válido (ex.: `usuario.invalido`); demais campos válidos.

```gherkin
Dado que estou na tela de cadastro do Bug Bank
Quando informo um e-mail com formato inválido
  E preencho os demais campos obrigatórios
  E clico em "Cadastrar"
Então o sistema deve identificar o formato inválido
  E impedir a criação da conta
```

- **Resultado Obtido:** O sistema acusou formato inválido, bloqueou o envio e nenhuma conta foi criada.
- **Status:** ✅ PASS

---

[← Voltar para Bug Bank](./README.md) • [← Voltar para Manual Testing](../../README.md)
