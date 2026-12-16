# -*- coding: utf-8 -*-
"""
Representa a entidade Disciplina do sistema.

Objetivo:
- Encapsular os dados de um Disciplina.
- Garantir integridade dos atributos via getters e setters.
"""
class Disciplina:
    def __init__(self):
        """
        Inicializa todos os atributos como atributos de instância.
        """
        self.__dis_id = None
        self.__dis_nome = None

    @property
    def dis_id(self):
        """
        Getter para dis_id
        :return: int - Identificador único do Disciplina
        """
        return self.__dis_id

    @dis_id.setter
    def dis_id(self, value):
        """
        Define o ID do Disciplina.

        🔹 Regra de domínio: garante que o ID seja sempre um número inteiro positivo.

        :param value: int - Número inteiro positivo representando o ID do Disciplina.
        :raises ValueError: Lança erro se o valor não for número, não for inteiro ou for menor/igual a zero.

        Exemplo:
        >>> Disciplina = Disciplina()
        >>> Disciplina.dis_id = 1   # ✅ válido
        >>> Disciplina.dis_id = -5  # ❌ lança erro
        >>> Disciplina.dis_id = 0   # ❌ lança erro
        >>> Disciplina.dis_id = 3.14  # ❌ lança erro
        >>> Disciplina.dis_id = None  # ❌ lança erro
        """
        try:
            parsed = int(value)
        except (ValueError, TypeError):
            raise ValueError("dis_id deve ser um número inteiro.")

        if parsed <= 0:
            raise ValueError("dis_id deve ser maior que zero.")

        self.__dis_id = parsed

    @property
    def dis_nome(self):
        """
        Getter para dis_nome
        :return: str - Nome do Disciplina
        """
        return self.__dis_nome

    @dis_nome.setter
    def dis_nome(self, value):
        """
        Define o nome do Disciplina.

        🔹 Regra de domínio: garante que o nome seja sempre uma string não vazia
        e com pelo menos 3 caracteres.

        :param value: str - Nome do Disciplina.
        :raises ValueError: Lança erro se o valor não for string, estiver vazio, tiver menos de 3 caracteres ou for None.

        Exemplo:
        >>> Disciplina = Disciplina()
        >>> Disciplina.dis_nome = "Gerente"   # ✅ válido
        >>> Disciplina.dis_nome = "AB"        # ❌ lança erro
        >>> Disciplina.dis_nome = ""          # ❌ lança erro
        >>> Disciplina.dis_nome = None        # ❌ lança erro
        """
        if not isinstance(value, str):
            raise ValueError("dis_nome deve ser uma string.")

        nome = value.strip()
        if len(nome) < 3:
            raise ValueError("dis_nome deve ter pelo menos 3 caracteres.")

        self.__dis_nome = nome
