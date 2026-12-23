<div align="center">

# ₊˚⊹♡ QA Portfolio ♡⊹˚₊

🧪 **Quality Assurance • Testes Manuais • Automação (API & E2E)** 🧪

🌸 casos de teste em Gherkin • evidências • bug reports ISTQB • GitHub Actions CI 🌸

<br>

[![QA Automated Tests](https://github.com/DannSouz/QA-portfolio/actions/workflows/ci.yml/badge.svg)](https://github.com/DannSouz/QA-portfolio/actions/workflows/ci.yml)

<br>

[![Online Resume](https://img.shields.io/badge/Online_Resume-FF69B4?style=for-the-badge&logo=read-the-docs&logoColor=white)](https://dannsouz.github.io/My-Resume/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-DDA0DD?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/danna-souza/)
[![GitHub Profile](https://img.shields.io/badge/GitHub_Profile-FF8FAB?style=for-the-badge&logo=github&logoColor=white)](https://github.com/DannSouz)

</div>

---

## 🧪 Sobre este portfólio

Este repositório reúne meus artefatos práticos de **Quality Assurance (QA)** desenvolvidos na transição de **Qualidade Industrial** para **Testes de Software**, organizados em dois pilares:

- **`manual-testing/`** — fundamentos de teste, análise de requisitos, casos de teste em Gherkin/Markdown, evidências visuais e bug reports no padrão ISTQB.
- **`tests/`** — automação de testes de **API REST** (`pytest` + `requests`) e **Web E2E** (`Playwright`), executados continuamente via **GitHub Actions CI**.

---

## ୨୧ Arquitetura do repositório

```text
QA-portfolio/
├── .github/workflows/
│   └── ci.yml                             # Pipeline CI (API + E2E)
├── manual-testing/                        # Testes manuais, fundamentos e defeitos
│   ├── fundamentals/                      # Conceitos base e análise de requisitos
│   ├── test-cases/bug-bank/               # Casos de teste (Gherkin) + PDF de evidências
│   └── bug-reports/                       # Relatos de defeitos no padrão ISTQB (BUG-001)
├── tests/                                 # Automação de testes (Python + Pytest)
│   ├── api/test_serverest_api.py          # Testes automatizados de API REST (ServeRest)
│   └── e2e/test_bugbank_cadastro.py       # Testes Web E2E com Playwright (Bug Bank)
└── requirements.txt
```

---

## ✧ Projetos em destaque

### [Bug Bank — Testes Manuais + Automação E2E](./manual-testing/test-cases/bug-bank/README.md)

Cobertura ponta a ponta do formulário de cadastro da aplicação **Bug Bank**, conectando especificação manual em Gherkin, rastreabilidade de defeito e automação Web E2E com Playwright.

| Caso de Teste | Cenário | Manual | Automação E2E |
| :--- | :--- | :---: | :---: |
| **CT01** | Cadastro com dados válidos (criação de conta e saldo inicial) | PASS | Automatizado |
| **CT02** | E-mail obrigatório em branco *(divergência na mensagem de validação)* | FAIL | `xfail` ([BUG-001](./manual-testing/bug-reports/BUG-001-email-obrigatorio.md)) |
| **CT03** | Cadastro com e-mail em formato inválido | PASS | Automatizado |

- **[Documentação completa do projeto](./manual-testing/test-cases/bug-bank/README.md)**
- **[Casos de teste em Markdown / Gherkin](./manual-testing/test-cases/bug-bank/casos-de-teste.md)**
- **[Bug Report formal do CT02 — BUG-001 (ISTQB)](./manual-testing/bug-reports/BUG-001-email-obrigatorio.md)**
- **[PDF com evidências visuais](./manual-testing/test-cases/bug-bank/casos-de-teste-cadastro-bug-bank.pdf)**
- **[Suíte E2E em Playwright](./tests/e2e/test_bugbank_cadastro.py)**

### [ServeRest — Automação de Testes de API REST](./tests/api/test_serverest_api.py)

Testes automatizados de API REST desenvolvidos em **Python** com `pytest` e `requests`, validando fluxos e contratos da API pública **ServeRest** dentro da pipeline de CI.

### [Fundamentos & Análise de Requisitos](./manual-testing/fundamentals/README.md)

Estudos aplicados a cenários reais de negócio:

- **[Semana 01 — Fundamentos de Testes](./manual-testing/fundamentals/semana-01-fundamentos.md):** erro, defeito e falha; teste vs. debugging; verificação e validação; princípios de teste.
- **[Análise de Requisitos — Funcionalidade de Login](./manual-testing/fundamentals/exercicio-funcionalidade-login.md):** levantamento de cenários e identificação de lacunas e ambiguidades antes da execução.
- **[Análise de Defeito — Regra de Frete](./manual-testing/fundamentals/exercicios-regra-de-frete.md):** análise de valor limite (`valor > 200` vs. `valor >= 200`) e verificação vs. validação.

---

## 🌷 Como executar os testes localmente

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
pytest -v
```

---

## 💗 Habilidades praticadas

- Interpretação de requisitos, regras de negócio e análise de valor limite
- Escrita de cenários em Gherkin (positivos, negativos e exploratórios)
- Reporte de defeitos no padrão **ISTQB** com evidências e rastreabilidade
- Automação de testes de **API REST** (`pytest` + `requests`) e **Web E2E** (`Playwright`)
- Execução contínua de testes com **GitHub Actions CI**

`QA` `Manual Testing` `Gherkin` `ISTQB` `Pytest` `Playwright` `API Testing` `GitHub Actions`

---

<div align="center">

˚₊‧꒰ა 🎀 ໒꒱ ‧₊˚

💗 qualidade, rastreabilidade e melhoria contínua 💗

🌷 por [Danna Souza](https://github.com/DannSouz) 🌷

⋆｡‧˚ʚ♡ɞ˚‧｡⋆

</div>
