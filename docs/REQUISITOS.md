# Requisitos da loja e contrato de observação

Este é o **documento de referência dos requisitos**. O oráculo (resultado esperado) dos seus casos deve ser **derivado destas regras**, não do que o sistema devolve ao executar.

## Regras fixas

- Dinheiro é sempre em **centavos inteiros**. Nunca use decimais.
- O instante de referência dos casos é **15/06/2026 12:00**, no fuso `America/Sao_Paulo`.
- O pagamento é simulado (sem cartão).

## Requisitos

| ID | Regra |
|---|---|
| REQ-CAT-001 | Apenas produto **ativo** entra no carrinho e no pedido. |
| REQ-CAR-001 | A quantidade é um **inteiro positivo** (booleano não vale). O subtotal soma `preço unitário × quantidade`, em centavos. |
| REQ-CUP-001 | O cupom deve existir, estar ativo e conter o instante de referência no intervalo **inclusivo** `valid_from ≤ agora ≤ valid_until`. |
| REQ-CUP-002 | Cupom percentual: `desconto = subtotal × valor // 100` (trunca frações de centavo). Cupom fixo: valor em centavos. Aplicam-se o **mínimo** e o **teto** do cupom, e o desconto nunca passa do subtotal; o total nunca é negativo. |
| REQ-EST-001 | Se um item excede o estoque, o pedido é rejeitado, sem pedido confirmado e sem consumo de estoque. Quantidade **igual** ao estoque é aceita. |
| REQ-PED-001 | O checkout **recalcula** os itens persistidos e registra totais coerentes com o carrinho no momento da confirmação. |
| REQ-PED-002 | Repetir o checkout com a **mesma chave de idempotência** e o mesmo usuário devolve o primeiro pedido: um pedido e um único débito de estoque. |
| REQ-PAG-001 | Pagamento recusado registra pedido recusado **sem** consumir estoque; pagamento aprovado valida e confirma. |

Ordem do cálculo: subtotal → validação do cupom → desconto limitado → total não negativo.

## Dados fictícios disponíveis nos casos

| Item | Valor |
|---|---|
| `SKU-CAFE` (produto usado pelos casos) | preço padrão 10000 centavos; estoque padrão 5; ativo, salvo `inputs.active=false` |
| Cupom `PUC20` | 20% (percentual); mínimo 0; teto 5000 centavos; vigente em 15/06/2026 |
| Cupom `EXPIRADO10` | 10% (percentual); vigência encerrada em 2025 |
| Cupom `FIXO15` | fixo de 1500 centavos; mínimo de subtotal 5000 centavos; vigente |

## Operações aceitas e entradas permitidas

| Operação | Uso | Entradas (`inputs`) |
|---|---|---|
| `calculate_cart` | calcula totais | `items` (lista de `{unit_price_cents, quantity}`, 1 a 20 itens) ou `unit_price_cents`/`quantity`; `coupon_code` |
| `apply_coupon` | aplica cupom a um item | `coupon_code`, `items` (usa o 1º item) ou `quantity` |
| `check_stock` / `checkout` | fecha pedido | `stock`, `quantity`, `initial_quantity`, `unit_price_cents`, `active`, `coupon_code`, `idempotency_key`, `payment_action` |
| `payment` | fecha pedido com pagamento | as de checkout; `payment_action`: `aprovar` ou `recusar` |
| `repeat_checkout` | repete o checkout com a mesma chave | as de checkout; `idempotency_key` |

Entradas fora dessa lista são rejeitadas pelo schema.

## Chaves que podem aparecer em `expected`

O resultado do caso é **aprovado** quando **todas** as chaves de `expected` existem no observado e têm valor igual (comparação exata, tipo incluído). Chaves observáveis:

| Situação | Chaves |
|---|---|
| Regra de negócio violada | `accepted` (false), `requirement_id`, `error` (texto; evite usá-lo), `order_count` (0), `stock_after` |
| Cálculo ou cupom aceito | `accepted` (true), `subtotal_cents`, `discount_cents`, `total_cents` |
| Pedido fechado | `accepted`, `status` (ex.: `confirmed`, `refused`), `payment_result`, `subtotal_cents`, `discount_cents`, `total_cents`, `order_count`, `stock_after` |
| `repeat_checkout` | `accepted`, `order_count`, `stock_after`, `same_order`, `created_second` |

O `expected` não pode ser vazio, e você nunca deve preenchê-lo com o valor que o sistema devolveu: derive-o do requisito.
