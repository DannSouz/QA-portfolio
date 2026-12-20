# 🎀 QA Portfolio ₊˚⊹♡

<div align="center">

🌸 Portfólio público de estudos e projetos práticos em **Quality Assurance e Testes de Software**

✨ documentando cenários, evidências, análise de requisitos e defeitos reais, um teste de cada vez ♡

<br>

[![QA Automated Tests](https://github.com/DannSouz/QA-portfolio/actions/workflows/ci.yml/badge.svg)](https://github.com/DannSouz/QA-portfolio/actions/workflows/ci.yml)
[![Online Resume](https://img.shields.io/badge/Online_Resume-FF69B4?style=for-the-badge&logo=read-the-docs&logoColor=white)](https://dannsouz.github.io/My-Resume/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-DDA0DD?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/danna-souza/)
[![GitHub Profile](https://img.shields.io/badge/GitHub_Profile-FF8FAB?style=for-the-badge&logo=github&logoColor=white)](https://github.com/DannSouz)

</div>

---

## 💗 Sobre este portfólio

Este repositório reúne meus estudos estruturados, exercícios práticos e projetos de **Quality Assurance (QA)** desenvolvidos na minha transição de **Qualidade Industrial** para **Testes de Software**.

O objetivo é manter artefatos reais e rastreáveis de QA — da interpretação de requisitos à criação de casos de teste, registro de evidências e identificação de divergências.

---

## 🧪 Projeto em Destaque

### 🎀 [Bug Bank — Testes Manuais de Cadastro](./02-casos-de-testes/bug-bank/readme.md)

Projeto prático de testes manuais no formulário de cadastro da aplicação **Bug Bank**, cobrindo cenários positivos, negativos e exploratórios com comparação entre resultado esperado e resultado obtido.

| Caso de Teste | Cenário | Status |
|---|---|---|
| **CT01** | Cadastro com dados válidos (criação de conta e saldo inicial) | ✅ PASS |
| **CT02** | E-mail obrigatório em branco *(divergência na mensagem de validação)* | ❌ FAIL |
| **CT03** | Cadastro com e-mail em formato inválido | ✅ PASS |

- 📄 **[Ver documentação completa do projeto](./02-casos-de-testes/bug-bank/readme.md)**
- 🧪 **[Ver casos de teste em Markdown / Gherkin](./02-casos-de-testes/bug-bank/casos-de-teste.md)**
- 🐞 **[Ver bug report formal do CT02 (BUG-001)](./05-bug-reports/BUG-001-email-obrigatorio.md)**
- 📸 **[Abrir PDF com evidências visuais](./02-casos-de-testes/bug-bank/casos-de-teste-cadastro-bug-bank.pdf)**

---

## 📚 Exercícios & Fundamentos

### 🌸 [01 — Fundamentos de Testes](./01-fundamentos-de-testes/README.md)

Estudos teóricos e exercícios práticos aplicados a cenários de negócio:

- **[Semana 01 — Fundamentos de Testes](./01-fundamentos-de-testes/semana-01-fundamentos.md):** erro, defeito e falha; teste vs. debugging; verificação e validação; princípios de teste.
- **[Análise de Requisitos — Funcionalidade de Login](./01-fundamentos-de-testes/exercicio-funcionalidade-login.md):** levantamento de cenários e identificação de lacunas e ambiguidades nos requisitos antes da execução.
- **[Análise de Defeito — Regra de Frete](./01-fundamentos-de-testes/exercicios-regra-de-frete.md):** identificação de falha em condição de limite (`valor > 200` vs. `valor >= 200`) e diferenciação entre verificação e validação.

---

## 🗂️ Estrutura do Portfólio

| Módulo | Conteúdo | Status |
|---|---|---|
| [01-fundamentos-de-testes](./01-fundamentos-de-testes/) | Conceitos base, análise de requisitos e regra de negócio | ✅ Concluído |
| [02-casos-de-testes](./02-casos-de-testes/bug-bank/) | Cenários em Gherkin/Markdown, execução e evidências (*Bug Bank*) | ✅ Ativo |
| [05-bug-reports](./05-bug-reports/) | Relatos estruturados de defeitos no padrão ISTQB (`BUG-001`) | ✅ Ativo |
| [tests/api](./tests/api/test_serverest_api.py) | Automação de testes de API REST (`pytest` + `requests` na ServeRest) | ✅ Concluído |
| [tests/e2e](./tests/e2e/test_bugbank_cadastro.py) | Automação Web E2E com Playwright (Python) no *Bug Bank* (inclui `xfail` do `BUG-001`) | ✅ Concluído |
| [.github/workflows/ci.yml](./.github/workflows/ci.yml) | Pipeline de integração contínua (GitHub Actions) | ✅ Configurado |

### ▶️ Como rodar os testes automatizados localmente

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
pytest -v
```

---

## 🌷 Habilidades praticadas

- Interpretação de requisitos e regras de negócio
- Criação e execução de cenários positivos, negativos e exploratórios
- Análise de resultado esperado x resultado obtido e identificação de defeitos
- Registro de evidências e organização de artefatos de teste

---

<div align="center">

˚₊‧꒰ა 🎀 ໒꒱ ‧₊˚

**testando • documentando • aprendendo • evoluindo**

🌸 um teste de cada vez ♡

</div>
