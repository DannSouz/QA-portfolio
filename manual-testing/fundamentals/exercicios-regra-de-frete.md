# 📦 Exercício — Análise de Regra de Frete

- **Tipo:** Análise de valor limite e identificação de defeito
- **Conceitos aplicados:** Erro, defeito e falha • Verificação vs. validação

---

## Requisito

> Compras de **R$ 200,00 ou mais** devem receber **frete grátis**.

---

## Resultados observados

| Valor da compra | Resultado esperado | Resultado observado | Conformidade |
| :--- | :--- | :--- | :---: |
| R$ 199,99 | Frete de R$ 15 | Frete de R$ 15 | ✅ Conforme |
| R$ 200,00 | Frete grátis | Frete de R$ 15 | ❌ Divergente |
| R$ 200,01 | Frete grátis | Frete grátis | ✅ Conforme |
| R$ 250,00 | Frete grátis | Frete grátis | ✅ Conforme |

---

## Análise técnica

### Falha identificada
Uma compra de exatamente **R$ 200,00** recebeu cobrança de frete, contrariando o requisito especificado.

### Possível defeito
A condição pode ter sido implementada utilizando:

```python
valor > 200
```

quando deveria considerar:

```python
valor >= 200
```

### Resultado esperado
Compras com valor igual ou superior a **R$ 200,00** devem receber frete grátis.

### Verificação ou validação?
**Verificação**, pois o comportamento observado está sendo comparado diretamente com um requisito especificado.

---

[← Voltar para Fundamentos](./README.md) • [← Voltar para Manual Testing](../README.md)
