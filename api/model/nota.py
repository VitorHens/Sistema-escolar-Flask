# -*- coding: utf-8 -*-
from api.model.matricula import Matricula

"""
Representa a entidade Nota do sistema.

Objetivo:
- Encapsular os dados de um funcionário.
- Garantir integridade dos atributos via getters e setters.
- Associar corretamente um funcionário a um matricula.
"""
class Nota:
    def __init__(self):
        """
        Inicializa todos os atributos como atributos de instância.
        """
        # Atributos privados de instância
        self.__fre_id = None
        self.__fre = None
        self.__nota = None
        self.__matr_id = None
        self.__matricula = None

    @property
    def fre_id(self):
        """
        Getter para fre_id
        :return: int - Identificador do funcionário
        """
        return self.__fre_id

    @fre_id.setter
    def fre_id(self, valor):
        """
        Define o ID do funcionário.

        🔹 Regra de domínio: garante que o ID seja sempre um número inteiro positivo.

        :param valor: int - Número inteiro positivo representando o ID do funcionário.
        :raises ValueError: se não for número inteiro positivo.

        Exemplo:
        >>> f = Nota()
        >>> f.fre_id = 10   # ✅ válido
        >>> f.fre_id = -5   # ❌ lança erro
        """
        try:
            if isinstance(valor, bool) or (isinstance(valor, float) and not valor.is_integer()):
                raise ValueError
            parsed = int(valor)
        except (ValueError, TypeError, OverflowError):
            raise ValueError("fre_id deve ser um número inteiro.")

        if parsed <= 0:
            raise ValueError("fre_id deve ser um número inteiro positivo.")

        self.__fre_id = parsed

    @property
    def fre(self):
        return self.__fre

    @fre.setter
    def fre(self, valor):
        try:
            parsed = float(valor)
        except (ValueError, TypeError, OverflowError):
            raise ValueError("Informe uma frequência numérica.")
        if isinstance(valor, bool) or not 0 <= parsed <= 100:
            raise ValueError("A frequência deve estar entre 0 e 100.")
        self.__fre = parsed

    @property
    def nota(self):
        return self.__nota

    @nota.setter
    def nota(self, valor):
        try:
            parsed = float(valor)
        except (ValueError, TypeError, OverflowError):
            raise ValueError("Informe uma nota numérica.")
        if isinstance(valor, bool) or not parsed.is_integer() or not 0 <= parsed <= 100:
            raise ValueError("A nota deve ser inteira entre 0 e 100.")
        self.__nota = int(parsed)

    @property
    def matr_id(self):
        """
        Getter para fre_id
        :return: int - Identificador do funcionário
        """
        return self.__matr_id

    @matr_id.setter
    def matr_id(self, valor):
        """
        Define o ID do funcionário.

        🔹 Regra de domínio: garante que o ID seja sempre um número inteiro positivo.

        :param valor: int - Número inteiro positivo representando o ID do funcionário.
        :raises ValueError: se não for número inteiro positivo.

        Exemplo:
        >>> f = Nota()
        >>> f.fre_id = 10   # ✅ válido
        >>> f.fre_id = -5   # ❌ lança erro
        """
        try:
            if isinstance(valor, bool) or (isinstance(valor, float) and not valor.is_integer()):
                raise ValueError
            parsed = int(valor)
        except (ValueError, TypeError, OverflowError):
            raise ValueError("matr_id deve ser um número inteiro.")

        if parsed <= 0:
            raise ValueError("matr_id deve ser um número inteiro positivo.")

        self.__matr_id = parsed

    @property
    def matricula(self):
        """
        Getter para matricula
        :return: matricula - Objeto matricula associado
        """
        return self.__matricula

    @matricula.setter
    def matricula(self, value):
        """
        Define o matricula da Nota.

        🔹 Regra de domínio: garante que sempre exista um matricula válido associado.

        :param value: matricula - Instância válida da classe matricula.
        :raises ValueError: se não for instância de matricula.

        Exemplo:
        >>> f = Nota()
        >>> f.matricula = matricula()
        """
        if not isinstance(value, Matricula):
            raise ValueError("matricula deve ser uma instância válida de matricula.")

        self.__matricula = value

    


    @property
    def Matricula(self):
        return self.matricula

    @Matricula.setter
    def Matricula(self, value):
        self.matricula = value
        if value is not None:
            self.matr_id = value.matr_id
