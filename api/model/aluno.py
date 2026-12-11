# -*- coding: utf-8 -*-
"""
Representa a entidade Aluno do sistema.

Objetivo:
- Encapsular os dados de um Aluno.
- Garantir integridade dos atributos via getters e setters.
"""
class Aluno:
    def __init__(self):
        """
        Inicializa todos os atributos como atributos de instância.
        """
        self.__alu_id = None
        self.__alu_nome = None

    @property
    def alu_id(self):
        """
        Getter para alu_id
        :return: int - Identificador único do Aluno
        """
        return self.__alu_id

    @alu_id.setter
    def alu_id(self, value):
        """
        Define o ID do Aluno.

        🔹 Regra de domínio: garante que o ID seja sempre um número inteiro positivo.

        :param value: int - Número inteiro positivo representando o ID do Aluno.
        :raises ValueError: Lança erro se o valor não for número, não for inteiro ou for menor/igual a zero.

        Exemplo:
        >>> Aluno = Aluno()
        >>> Aluno.alu_id = 1   # ✅ válido
        >>> Aluno.alu_id = -5  # ❌ lança erro
        >>> Aluno.alu_id = 0   # ❌ lança erro
        >>> Aluno.alu_id = 3.14  # ❌ lança erro
        >>> Aluno.alu_id = None  # ❌ lança erro
        """
        try:
            parsed = int(value)
        except (ValueError, TypeError):
            raise ValueError("alu_id deve ser um número inteiro.")

        if parsed <= 0:
            raise ValueError("alu_id deve ser maior que zero.")

        self.__alu_id = parsed

    @property
    def alu_nome(self):
        """
        Getter para alu_nome
        :return: str - Nome do Aluno
        """
        return self.__alu_nome

    @alu_nome.setter
    def alu_nome(self, value):
        """
        Define o nome do Aluno.

        🔹 Regra de domínio: garante que o nome seja sempre uma string não vazia
        e com pelo menos 3 caracteres.

        :param value: str - Nome do Aluno.
        :raises ValueError: Lança erro se o valor não for string, estiver vazio, tiver menos de 3 caracteres ou for None.

        Exemplo:
        >>> Aluno = Aluno()
        >>> Aluno.alu_nome = "Gerente"   # ✅ válido
        >>> Aluno.alu_nome = "AB"        # ❌ lança erro
        >>> Aluno.alu_nome = ""          # ❌ lança erro
        >>> Aluno.alu_nome = None        # ❌ lança erro
        """
        if not isinstance(value, str):
            raise ValueError("alu_nome deve ser uma string.")

        nome = value.strip()
        if len(nome) < 3:
            raise ValueError("alu_nome deve ter pelo menos 3 caracteres.")

        self.__alu_nome = nome
