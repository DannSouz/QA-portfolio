# BUG-001 — Divergência na mensagem de validação de e-mail obrigatório no cadastro

## Metadados (Padrão ISTQB)

| Campo | Valor |
| :--- | :--- |
| **ID** | `BUG-001` |
| **Projeto / Módulo** | Bug Bank — Formulário de Cadastro |
| **Caso de Teste Relacionado** | [CT02 — E-mail obrigatório em branco](../test-cases/bug-bank/casos-de-teste.md#ct02--e-mail-obrigatório-em-branco) |
| **Severidade** | Baixa *(funcionalidade de bloqueio opera corretamente; divergência de copy/requisito)* |
| **Prioridade** | Baixa |
| **Status** | Aberto |
| **Ambiente** | Web — `https://bugbank.netlify.app/` |

---

## Descrição

Ao tentar realizar um cadastro deixando o campo **E-mail** vazio, o sistema bloqueia o envio do formulário corretamente, porém exibe uma mensagem genérica divergente do texto especificado no requisito.

## Passos para Reproduzir

1. Acessar `https://bugbank.netlify.app/`.
2. Clicar no botão **Registrar**.
3. Deixar o campo **E-mail** em branco.
4. Preencher **Nome**, **Senha** e **Confirmação de senha** com dados válidos.
5. Clicar em **Cadastrar**.

## Resultado Esperado

O sistema deve impedir o cadastro e exibir abaixo do campo E-mail a mensagem especificada no requisito:
> `"Email não pode ser vazio"`

## Resultado Obtido

O sistema impede o cadastro, mas exibe a mensagem genérica:
> `"É campo obrigatório"`

## Evidência e Rastreabilidade

- Captura de tela registrada em [casos-de-teste-cadastro-bug-bank.pdf](../test-cases/bug-bank/casos-de-teste-cadastro-bug-bank.pdf) (seção CT02).
- Cobertura automatizada marcada como `xfail` em [`tests/e2e/test_bugbank_cadastro.py`](../../tests/e2e/test_bugbank_cadastro.py).

---

[← Voltar para Bug Reports](./README.md) • [← Voltar para Manual Testing](../README.md)
