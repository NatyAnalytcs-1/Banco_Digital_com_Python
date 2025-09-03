# Banco Digital com Python

Este repositório contém o código desenvolvido para o desafio proposto pela DIO. O objetivo é criar uma aplicação em Python que simule operações básicas de um sistema bancário.

---

## Descrição do desafio

Fomos contratados por um grande banco para desenvolver o seu novo sistema digital. O banco deseja modernizar suas operações e escolheu Python para a primeira versão do projeto. Nesta versão inicial, o sistema deve implementar três operações básicas: depósito, saque e extrato.

📱 Operações do sistema:

💲 Depósito:
- Permite adicionar valores positivos à conta do usuário.
- Registra cada depósito no extrato.
- Exibe o saldo atualizado após cada operação.
- Exemplo de exibição do saldo: R$ 1500.45.

💲 Saque
- Permite até 3 saques diários.
- Limite máximo por saque: R$ 500,00.
- Verifica se há saldo suficiente antes de realizar o saque.
- Caso não seja possível sacar (saldo insuficiente ou limite excedido), exibe uma mensagem informativa.
- Registra cada saque no extrato.
- Exibe o saldo atualizado após cada tentativa de saque.

💲 Extrato
- Lista todas as movimentações da conta (depósitos e saques).
- Exibe o saldo atual no final do extrato.
- Caso não haja movimentações, exibe: "Não foram realizadas movimentações."
- Menu do sistema
- O usuário pode escolher entre quatro opções: Depósito / Saque / Extrato / Sair.
- O sistema deve continuar rodando até que o usuário escolha sair.

Formato dos valores:
- Todos os valores monetários são exibidos no formato brasileiro:
- R$ XXX.XX
- Exemplo: R$ 1500.45

## 🔗 Estrutura do código

- Depósito: adiciona valores positivos ao saldo e registra a operação no extrato.
- Saque: permite realizar saques respeitando limites e registra cada saque.
- Extrato: exibe todas as movimentações e o saldo atual.
- Menu: controla a interação com o usuário, permitindo navegar entre as operações ou sair do sistema.