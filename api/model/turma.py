# -*- coding: utf-8 -*-
from api.model.disciplina import Disciplina
from api.model.professor import Professor

"""
Representa a entidade Turma do sistema.

Objetivo:
- Encapsular os dados de um funcionário.
- Garantir integridade dos atributos via getters e setters.
- Associar corretamente um funcionário a um disciplina.
"""
class Turma:
    def __init__(self):
        """
        Inicializa todos os atributos como atributos de instância.
        """
        # Atributos privados de instância
        self.__tur_id = None
        self.__disciplina = None
        self.__professor = None

    @property
    def tur_id(self):
        """
        Getter para tur_id
        :return: int - Identificador do funcionário
        """
        return self.__tur_id

    @tur_id.setter
    def tur_id(self, valor):
        """
        Define o ID do funcionário.

        🔹 Regra de domínio: garante que o ID seja sempre um número inteiro positivo.

        :param valor: int - Número inteiro positivo representando o ID do funcionário.
        :raises ValueError: se não for número inteiro positivo.

        Exemplo:
        >>> f = Turma()
        >>> f.tur_id = 10   # ✅ válido
        >>> f.tur_id = -5   # ❌ lança erro
        """
        try:
            if isinstance(valor, bool) or (isinstance(valor, float) and not valor.is_integer()):
                raise ValueError
            parsed = int(valor)
        except (ValueError, TypeError, OverflowError):
            raise ValueError("tur_id deve ser um número inteiro.")

        if parsed <= 0:
            raise ValueError("tur_id deve ser um número inteiro positivo.")

        self.__tur_id = parsed

    @property
    def disciplina(self):
        """
        Getter para disciplina
        :return: disciplina - Objeto disciplina associado
        """
        return self.__disciplina

    @disciplina.setter
    def disciplina(self, value):
        """
        Define o disciplina da Turma.

        🔹 Regra de domínio: garante que sempre exista um disciplina válido associado.

        :param value: disciplina - Instância válida da classe disciplina.
        :raises ValueError: se não for instância de disciplina.

        Exemplo:
        >>> f = Turma()
        >>> f.disciplina = disciplina()
        """
        if not isinstance(value, Disciplina):
            raise ValueError("disciplina deve ser uma instância válida de disciplina.")

        self.__disciplina = value

    @property
    def professor(self):
        """
        Getter para professor
        :return: disciplina - Objeto disciplina associado
        """
        return self.__professor

    @professor.setter
    def professor(self, value):
        """
        Define o professor da Turma.

        🔹 Regra de domínio: garante que sempre exista um disciplina válido associado.

        :param value: disciplina - Instância válida da classe professor.
        :raises ValueError: se não for instância de professor.

        Exemplo:
        >>> f = Turma()
        >>> f.professor = professor()
        """
        if not isinstance(value, Professor):
            raise ValueError("professor deve ser uma instância válida de professor.")

        self.__professor = value


    @property
    def Disciplina(self):
        return self.disciplina

    @Disciplina.setter
    def Disciplina(self, value):
        self.disciplina = value

    @property
    def Professor(self):
        return self.professor

    @Professor.setter
    def Professor(self, value):
        self.professor = value

    @property
    def dis_id(self):
        return self.disciplina.dis_id if self.disciplina else None

    @property
    def prof_id(self):
        return self.professor.prof_id if self.professor else None
