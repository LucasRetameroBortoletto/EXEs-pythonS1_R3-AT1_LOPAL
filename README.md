# S1_R3 — AT1 | LOPAL

Coleção de exercícios introdutórios em **Python**, desenvolvidos como atividade avaliativa da disciplina de Lógica de Programação e Algoritmos (LOPAL). Cada arquivo aborda um conceito fundamental: entrada/saída de dados, operações aritméticas, manipulação de strings e estruturas condicionais.

---

## 📁 Estrutura do projeto

```
S1_R3-AT1_LOPAL/
├── Exe.01.py   # Cálculo de IMC
├── Exe.02.py   # Extração do primeiro nome
├── Exe.03.py   # Validação e extração de domínio de e-mail
├── Exe.04.py   # Cálculo de latas de tinta
├── Exe.05.py   # Cálculo de salário líquido
├── Exe.06.py   # Verificação de ano bissexto
├── Exe.07.py   # Troca de valores entre variáveis
├── Exe.08.py   # Verificação de número par ou ímpar
└── Exe.09.py   # Ordenação de três números
```

---

## 📝 Descrição dos exercícios

### Exe.01 — Cálculo de IMC
Solicita a **altura** (em metros) e o **peso** (em kg) do usuário e calcula o Índice de Massa Corporal (IMC) usando a fórmula `IMC = peso / altura²`, exibindo o resultado com duas casas decimais.

**Conceitos:** `input()`, `float()`, operações aritméticas, f-strings.

---

### Exe.02 — Extração do primeiro nome
Recebe o **nome completo** do usuário, divide a string pelo espaço e exibe apenas o **primeiro nome** em uma saudação personalizada.

**Conceitos:** `str.split()`, indexação de listas, f-strings.

---

### Exe.03 — Validação e domínio de e-mail
Verifica se o endereço de e-mail digitado contém o caractere `@`. Se válido, extrai e exibe o **domínio** (parte após o `@`). Caso contrário, informa que o endereço é inválido.

**Conceitos:** operador `in`, `str.split()`, estrutura `if/else`.

---

### Exe.04 — Cálculo de latas de tinta
Recebe a **área a ser pintada** (em m²) e calcula a quantidade de latas de tinta necessárias, considerando que cada litro cobre 3 m² e cada lata contém 18 litros. O valor é arredondado para cima e o custo total é calculado com base em R$ 80,00 por lata.

**Conceitos:** biblioteca `math` (`math.ceil()`), operações com `float`.

---

### Exe.05 — Cálculo de salário líquido
Recebe o **salário por hora** e as **horas trabalhadas no mês**, calcula o salário bruto e aplica os seguintes descontos:

| Desconto         | Percentual |
|------------------|-----------|
| Imposto de Renda | 11%       |
| INSS             | 8%        |
| Sindicato        | 5%        |

Exibe o salário bruto, cada desconto individualmente e o **salário líquido** final.

**Conceitos:** operações com porcentagem, múltiplos `print()` com f-strings.

---

### Exe.06 — Ano bissexto
Recebe um **ano** e verifica se é bissexto, aplicando as regras oficiais:
- Divisível por 4 **e** não divisível por 100, **ou**
- Divisível por 400.

**Conceitos:** operador módulo (`%`), operadores lógicos `and`/`or`, `if/else`.

---

### Exe.07 — Troca de valores entre variáveis
Recebe dois valores inteiros (`a` e `b`) e realiza a **troca dos conteúdos** entre elas usando uma variável auxiliar (`ValorNeutro`), exibindo os novos valores ao final.

**Conceitos:** variável temporária, atribuição de variáveis.

---

### Exe.08 — Par ou ímpar
Recebe um número inteiro e determina se ele é **par** ou **ímpar** verificando o resto da divisão por 2.

**Conceitos:** operador módulo (`%`), estrutura `if/else`.

---

### Exe.09 — Ordenação de três números
Recebe três números inteiros e os exibe em **ordem crescente** (menor → meio → maior) utilizando blocos encadeados de `if/elif/else` para determinar a posição de cada valor.

**Conceitos:** estruturas condicionais aninhadas, operadores relacionais e lógicos.

---

## ▶️ Como executar

Certifique-se de ter o **Python 3** instalado. Para rodar qualquer exercício:

```bash
python Exe.01.py
```

Substitua `Exe.01.py` pelo arquivo desejado. Todos os programas são interativos e solicitam os dados via terminal.

**Requisito:** Python 3.6+ (uso de f-strings).

---

## 🛠️ Tecnologias

- **Linguagem:** Python 3
- **Biblioteca externa:** `math` (apenas no Exe.04, já inclusa na biblioteca padrão)
