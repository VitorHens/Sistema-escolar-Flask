# -*- coding: utf-8 -*-
from api.model.turma import Turma
from api.model.aluno import Aluno

"""
Representa a entidade Matricula do sistema.

Objetivo:
- Encapsular os dados de um funcionário.
- Garantir integridade dos atributos via getters e setters.
- Associar corretamente um funcionário a um turma.
"""
class Matricula:
    def __init__(self):
        """
        Inicializa todos os atributos como atributos de instância.
        """
        # Atributos privados de instância
        self.__matr_id = None
        self.__turma = None
        self.__aluno = None

    @property
    def matr_id(self):
        """
        Getter para matr_id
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
        >>> f = Matricula()
        >>> f.matr_id = 10   # ✅ válido
        >>> f.matr_id = -5   # ❌ lança erro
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
    def turma(self):
        """
        Getter para turma
        :return: turma - Objeto turma associado
        """
        return self.__turma

    @turma.setter
    def turma(self, value):
        """
        Define o turma da matricula.

        🔹 Regra de domínio: garante que sempre exista um turma válido associado.

        :param value: turma - Instância válida da classe turma.
        :raises ValueError: se não for instância de turma.

        Exemplo:
        >>> f = Matricula()
        >>> f.turma = turma()
        """
        if not isinstance(value, Turma):
            raise ValueError("turma deve ser uma instância válida de turma.")

        self.__turma = value

    @property
    def aluno(self):
        """
        Getter para aluno
        :return: turma - Objeto turma associado
        """
        return self.__aluno

    @aluno.setter
    def aluno(self, value):
        """
        Define o aluno da matricula.

        🔹 Regra de domínio: garante que sempre exista um turma válido associado.

        :param value: turma - Instância válida da classe aluno.
        :raises ValueError: se não for instância de aluno.

        Exemplo:
        >>> f = Matricula()
        >>> f.aluno = aluno()
        """
        if not isinstance(value, Aluno):
            raise ValueError("aluno deve ser uma instância válida de aluno.")

        self.__aluno = value


    @property
    def Turma(self):
        return self.turma

    @Turma.setter
    def Turma(self, value):
        self.turma = value

    @property
    def Aluno(self):
        return self.aluno

    @Aluno.setter
    def Aluno(self, value):
        self.aluno = value

    @property
    def tur_id(self):
        return self.turma.tur_id if self.turma else None

    @property
    def alu_id(self):
        return self.aluno.alu_id if self.aluno else None
