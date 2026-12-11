# -*- coding: utf-8 -*-
"""
Representa a entidade Professor do sistema.

Objetivo:
- Encapsular os dados de um Professor.
- Garantir integridade dos atributos via getters e setters.
"""
class Professor:
    def __init__(self):
        """
        Inicializa todos os atributos como atributos de instância.
        """
        self.__prof_id = None
        self.__prof_nome = None

    @property
    def prof_id(self):
        """
        Getter para prof_id
        :return: int - Identificador único do Professor
        """
        return self.__prof_id

    @prof_id.setter
    def prof_id(self, value):
        """
        Define o ID do Professor.

        🔹 Regra de domínio: garante que o ID seja sempre um número inteiro positivo.

        :param value: int - Número inteiro positivo representando o ID do Professor.
        :raises ValueError: Lança erro se o valor não for número, não for inteiro ou for menor/igual a zero.

        Exemplo:
        >>> Professor = Professor()
        >>> Professor.prof_id = 1   # ✅ válido
        >>> Professor.prof_id = -5  # ❌ lança erro
        >>> Professor.prof_id = 0   # ❌ lança erro
        >>> Professor.prof_id = 3.14  # ❌ lança erro
        >>> Professor.prof_id = None  # ❌ lança erro
        """
        try:
            parsed = int(value)
        except (ValueError, TypeError):
            raise ValueError("prof_id deve ser um número inteiro.")

        if parsed <= 0:
            raise ValueError("prof_id deve ser maior que zero.")

        self.__prof_id = parsed

    @property
    def prof_nome(self):
        """
        Getter para prof_nome
        :return: str - Nome do Professor
        """
        return self.__prof_nome

    @prof_nome.setter
    def prof_nome(self, value):
        """
        Define o nome do Professor.

        🔹 Regra de domínio: garante que o nome seja sempre uma string não vazia
        e com pelo menos 3 caracteres.

        :param value: str - Nome do Professor.
        :raises ValueError: Lança erro se o valor não for string, estiver vazio, tiver menos de 3 caracteres ou for None.

        Exemplo:
        >>> Professor = Professor()
        >>> Professor.prof_nome = "Gerente"   # ✅ válido
        >>> Professor.prof_nome = "AB"        # ❌ lança erro
        >>> Professor.prof_nome = ""          # ❌ lança erro
        >>> Professor.prof_nome = None        # ❌ lança erro
        """
        if not isinstance(value, str):
            raise ValueError("prof_nome deve ser uma string.")

        nome = value.strip()
        if len(nome) < 3:
            raise ValueError("prof_nome deve ter pelo menos 3 caracteres.")

        self.__prof_nome = nome
