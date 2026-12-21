<div align="center">

![QA](https://img.shields.io/badge/QA-FF69B4?style=for-the-badge)
![Manual Testing](https://img.shields.io/badge/Manual_Testing-FF8FAB?style=for-the-badge)
![Bug Bank](https://img.shields.io/badge/Bug_Bank-DDA0DD?style=for-the-badge)

# 🎀 Testes de Cadastro — Bug Bank ♡

🌸 Projeto prático de testes manuais realizado na aplicação **Bug Bank**

✨ Explorando cenários reais, documentando evidências e acompanhando resultados

</div>

---

## 💗 Sobre o projeto

Este projeto foi desenvolvido como atividade prática de QA com foco no **formulário de cadastro** da aplicação [Bug Bank](https://bugbank.netlify.app/).

A proposta foi criar e executar casos de teste cobrindo cenários positivos, negativos e exploratórios, comparar o comportamento esperado com o resultado obtido, registrar evidências visuais e formalizar eventuais divergências.

---

## 📊 Resumo de Execução

| ID | Cenário | Resultado | Rastreabilidade |
| :--- | :--- | :---: | :--- |
| **CT01** | Cadastro com dados válidos | ✅ PASS | [Gherkin](./casos-de-teste.md#ct01--cadastro-com-dados-válidos) |
| **CT02** | E-mail obrigatório em branco | ❌ FAIL | [Gherkin](./casos-de-teste.md#ct02--e-mail-obrigatório-em-branco) • [BUG-001](../../bug-reports/BUG-001-email-obrigatorio.md) |
| **CT03** | Cadastro com e-mail em formato inválido | ✅ PASS | [Gherkin](./casos-de-teste.md#ct03--cadastro-com-e-mail-em-formato-inválido) |

---

## 🎀 Detalhamento dos Casos de Teste

### 🌸 CT01 — Cadastro com dados válidos

- **Objetivo:** verificar se o usuário consegue criar uma conta preenchendo corretamente todos os campos obrigatórios.
- **Resultado:** ✅ PASS
- **Observação:** a conta foi criada com sucesso, o número da conta foi exibido e o saldo inicial de `R$ 1.000,00` foi apresentado conforme esperado.

---

### 🌸 CT02 — E-mail obrigatório em branco

- **Objetivo:** verificar se o sistema impede o cadastro quando o campo de e-mail não é preenchido.
- **Resultado:** ❌ FAIL → registrado em [BUG-001](../../bug-reports/BUG-001-email-obrigatorio.md)
- **Observação:** o sistema bloqueou corretamente o cadastro, mas apresentou a mensagem:
  > “É campo obrigatório”
  
  enquanto o requisito previa:
  > “Email não pode ser vazio”

  Por isso, o caso foi marcado como FAIL devido à divergência entre o comportamento esperado e o resultado obtido.

---

### 🌸 CT03 — Cadastro com e-mail em formato inválido

- **Objetivo:** avaliar se o campo de e-mail identifica um formato inválido antes de permitir a criação da conta.
- **Resultado:** ✅ PASS
- **Observação:** o sistema identificou o formato inválido, bloqueou o envio do formulário e nenhuma conta foi criada.

---

## 📎 Artefatos e Evidências

As evidências de execução (dados preenchidos, criação de conta, saldo inicial, bloqueio de cadastro e mensagens de validação) estão registradas no documento completo em PDF, junto com os demais artefatos conectados a este projeto:

- 🧪 **[Casos de teste em Markdown / Gherkin](./casos-de-teste.md)**
- 📸 **[Documento completo com evidências visuais (PDF)](./casos-de-teste-cadastro-bug-bank.pdf)**
- 🐞 **[Bug Report formal do CT02 — BUG-001 (ISTQB)](../../bug-reports/BUG-001-email-obrigatorio.md)**
- 🤖 **[Testes automatizados E2E correspondentes (Playwright)](../../../tests/e2e/test_bugbank_cadastro.py)**

---

## 🧪 Competências praticadas

- Criação de casos de teste com pré-condições, massa de dados e passos de execução
- Comparação entre resultado esperado e resultado obtido
- Análise de comportamento da aplicação e identificação de divergências em relação ao requisito
- Registro de evidências visuais e documentação de defeitos

---

<div align="center">

🌷 aprendendo na prática, documentando cada etapa e evoluindo um teste de cada vez ♡

[← Voltar para Manual Testing](../../README.md) • [← Voltar ao README principal](../../../README.md)

</div>
