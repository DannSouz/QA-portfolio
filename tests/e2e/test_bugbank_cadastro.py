"""
Testes automatizados Web (E2E) — Bug Bank (https://bugbank.netlify.app/)
Espelha os casos manuais de manual-testing/test-cases/bug-bank/casos-de-teste.md.
"""

import re
import pytest
from playwright.sync_api import Page, expect

BUGBANK_URL = "https://bugbank.netlify.app/"


def abrir_formulario_cadastro(page: Page):
    """Abre o Bug Bank e clica no botão Registrar para ir ao formulário de cadastro."""
    page.goto(BUGBANK_URL)
    page.get_by_role("button", name="Registrar").click()
    return page.locator(".card__register")


# ==============================================================================
# CT01: Cadastro com dados válidos e saldo inicial
# ==============================================================================
def test_ct01_cadastro_valido_cria_conta_com_saldo(page: Page):
    form = abrir_formulario_cadastro(page)

    # Preenche os campos usando o texto de dica (placeholder) — sem coordenadas fixas!
    form.get_by_placeholder("Informe seu e-mail").fill("danna.qa@teste.com")
    form.get_by_placeholder("Informe seu Nome").fill("Danna QA")
    form.get_by_placeholder("Informe sua senha").fill("Senha123")
    form.get_by_placeholder("Informe a confirmação da senha").fill("Senha123")

    # Ativa o switch "Criar conta com saldo?" e clica em Cadastrar
    form.locator("#toggleAddBalance").click(force=True)
    form.get_by_role("button", name="Cadastrar").click()

    # Confere se o modal de sucesso apareceu com o número da conta criada
    modal = page.locator("#modalText")
    expect(modal).to_be_visible()
    expect(modal).to_contain_text(re.compile(r"A conta \d+-\d+ foi criada com sucesso"))


# ==============================================================================
# CT02 / BUG-001: E-mail obrigatório em branco
# ==============================================================================
@pytest.mark.xfail(reason="BUG-001: exibe 'É campo obrigatório' em vez de 'Email não pode ser vazio'")
def test_ct02_email_em_branco_exibe_erro(page: Page):
    form = abrir_formulario_cadastro(page)

    # Preenche os campos usando o texto de dica (placeholder) — sem coordenadas fixas!
    form.get_by_placeholder("Informe seu Nome").fill("Danna QA")
    form.get_by_placeholder("Informe sua senha").fill("Senha123")
    form.get_by_placeholder("Informe a confirmação da senha").fill("Senha123")

    # Clica em Cadastrar
    form.get_by_role("button", name="Cadastrar").click()

    # Valida que a mensagem de erro aparece no formulário
    expect(form.get_by_text("Email não pode ser vazio")).to_be_visible(timeout=2000)
# ==============================================================================
# CT03: E-mail em formato inválido
# ==============================================================================
def test_ct03_email_invalido_exibe_erro(page: Page):
    form = abrir_formulario_cadastro(page)

    # Preenche os campos usando o texto de dica (placeholder) — sem coordenadas fixas!
    form.get_by_placeholder("Informe seu e-mail").fill("usuario.invalido")
    form.get_by_placeholder("Informe seu Nome").fill("Danna QA")
    form.get_by_placeholder("Informe sua senha").fill("Senha123")
    form.get_by_placeholder("Informe a confirmação da senha").fill("Senha123")

    # Clica em Cadastrar
    form.get_by_role("button", name="Cadastrar").click()

    # Valida que a mensagem de erro aparece no formulário
    expect(form.get_by_text("Formato inválido")).to_be_visible()


# ==============================================================================
# Senha e confirmação diferentes
# ==============================================================================
def test_senhas_diferentes_exibe_modal_erro(page: Page):
    form = abrir_formulario_cadastro(page)

    # Preenche os campos usando o texto de dica (placeholder) — sem coordenadas fixas!
    form.get_by_placeholder("Informe seu e-mail").fill("usuario@exemplo.com")
    form.get_by_placeholder("Informe seu Nome").fill("Danna QA")
    form.get_by_placeholder("Informe sua senha").fill("Senha123")
    form.get_by_placeholder("Informe a confirmação da senha").fill("OutraSenha")

    # Clica em Cadastrar
    form.get_by_role("button", name="Cadastrar").click()

    # Valida que o modal de erro aparece
    expect(page.locator("#modalText")).to_have_text("As senhas não são iguais.")