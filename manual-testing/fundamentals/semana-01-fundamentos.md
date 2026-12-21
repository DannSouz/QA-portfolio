# 📖 Semana 01 — Fundamentos de Testes

Resumo estruturado dos conceitos base de **Quality Assurance e Testes de Software**.

> **Tópicos:** [Erro, Defeito e Falha](#erro-defeito-e-falha) • [Teste vs. Debugging](#teste-e-debugging) • [Verificação vs. Validação](#verificação-e-validação) • [7 Princípios de Teste](#7-princípios-de-teste)

---

## Erro, defeito e falha

| Conceito | Definição |
| :--- | :--- |
| **Erro** | Uma ação humana incorreta que pode resultar na introdução de um defeito. |
| **Defeito** | Uma imperfeição existente em um componente, sistema ou outro produto de trabalho. |
| **Falha** | Comportamento incorreto observado quando um sistema ou componente é executado. |

### Exemplo prático

- **Requisito:** O sistema deve permitir o cadastro de usuários com 18 anos ou mais.
- **Implementação:** `idade > 18`
- **Análise:**
  - **Erro:** interpretação ou implementação incorreta do limite estabelecido no requisito.
  - **Defeito:** utilização de `> 18` em vez de `>= 18`.
  - **Falha:** usuário com exatamente 18 anos tem seu cadastro recusado.

---

## Teste e debugging

Teste e debugging são atividades diferentes e complementares:

| Atividade | Objetivo |
| :--- | :--- |
| **Teste** | Avaliar a qualidade e revelar falhas no software. |
| **Debugging** | Investigar a causa de um problema, envolvendo a localização e correção do defeito. |

---

## Verificação e validação

| Conceito | O que avalia | Pergunta principal |
| :--- | :--- | :--- |
| **Verificação** | Se o produto está de acordo com os requisitos e especificações definidos. | **Estamos construindo o produto corretamente?** |
| **Validação** | Se o produto atende às necessidades dos usuários. | **Estamos construindo o produto certo?** |

---

## 7 Princípios de Teste

1. **Testes mostram a presença de defeitos:** os testes podem revelar defeitos, mas não conseguem provar que o sistema está completamente livre deles.
2. **Testes exaustivos são impossíveis:** testar todas as combinações e possibilidades geralmente não é viável, sendo necessário priorizar os testes.
3. **Testar cedo economiza tempo e dinheiro:** defeitos identificados nas etapas iniciais tendem a gerar menos retrabalho e custos.
4. **Defeitos se agrupam:** uma quantidade relativamente pequena de componentes pode concentrar grande parte dos defeitos encontrados.
5. **Paradoxo do pesticida:** executar repetidamente os mesmos testes pode diminuir sua capacidade de encontrar novos defeitos.
6. **Testes dependem do contexto:** a estratégia e os tipos de testes utilizados dependem do sistema, dos riscos e dos objetivos.
7. **Ausência de defeitos é uma falácia:** mesmo um sistema com poucos ou nenhum defeito conhecido pode não atender às necessidades dos usuários.

---

[← Voltar para Fundamentos](./README.md) • [← Voltar para Manual Testing](../README.md)
