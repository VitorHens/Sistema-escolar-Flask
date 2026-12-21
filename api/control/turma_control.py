# -*- coding: utf-8 -*-
from flask import request, jsonify
import traceback
from api.service.turma_service import TurmaService
"""
Classe responsável por controlar os endpoints da API REST para a entidade Turma.

Implementa métodos de CRUD e autenticação, utilizando injeção de dependência
para receber a instância de TurmaService, desacoplando a lógica de negócio
da camada de controle.
"""
class TurmaControl:
    def __init__(self, turma_service: TurmaService):
        """
        Construtor da classe TurmaControl
        :param turma_service: Instância do TurmaService (injeção de dependência)
        """
        print("⬆️  TurmaControl.constructor()")
        self.__turma_service = turma_service    

    def store(self):
        """Cria um novo turma"""
        print("🔵 TurmaControl.store()")
        
        json_Turma = request.json.get("Turma")
        newtur_id = self.__turma_service.createTurma(json_Turma)
        return jsonify({
        "success": True,
        "message": "Cadastro realizado com sucesso",
        "data": {
            "Turma": {
                "tur_id": newtur_id,
                "Disciplina":{
                    "dis_id": json_Turma.get("Disciplina", {}).get("dis_id"),
                    "dis_nome": json_Turma.get("Disciplina", {}).get("dis_nome")
                },
                "Professor":{
                    "prof_id": json_Turma.get("Professor", {}).get("prof_id"),
                    "prof_nome": json_Turma.get("Professor", {}).get("prof_nome")
                }
            }
        }
    }), 201
        

    def index(self):
        """Lista todos os turmas cadastrados"""
        
        lista_Turmas = self.__turma_service.findAll()
        return jsonify({
            "success": True,
            "message": "Executado com sucesso",
            "data": {"Turmas": lista_Turmas}
        }), 200
        

    def show(self, tur_id):
        """Busca um turma pelo ID"""
        
        Turma = self.__turma_service.findById(tur_id)
        return jsonify({
            "success": True,
            "message": "Executado com sucesso",
            "data": Turma
        }), 200
        

    def update(self, tur_id):
        """Atualiza os dados de um turma existente"""
        Turma_atualizado = self.__turma_service.updateTurma(tur_id, request.json)

        if Turma_atualizado: 
            return jsonify({
                "success": True,
                "message": "Atualizado com sucesso",
                "data": {
                    "Turma": {
                        "tur_id": tur_id,
                        "Disciplina":{
                            "dis_id": request.json.get("Turma", {}).get("Disciplina", {}).get("dis_id"),
                            "dis_nome": request.json.get("Turma", {}).get("Disciplina", {}).get("dis_nome")
                        },
                        "Professor":{
                            "prof_id": request.json.get("Turma", {}).get("Professor", {}).get("prof_id"),
                            "prof_nome": request.json.get("Turma", {}).get("Professor", {}).get("prof_nome")
                        }
                    }              
                }
            }), 200
        else:
            # Caso não tenha conseguido atualizar
            return jsonify({
                "success": False,
                "error": {
                    "message": f"Não foi possível atualizar o turma com ID {tur_id}",
                    "code": 404
                },
                "data": {}
            }), 404

    def destroy(self, tur_id):
        """Remove um turma pelo ID"""
        
        excluiu = self.__turma_service.deleteTurma(tur_id)
        if not excluiu:
            return jsonify({
                "success": False,
                "message": "turma não encontrado",
                "error": {"message": f"Não existe turma com id {tur_id}"}
            }), 404

        return jsonify({
            "success": True,
            "message": "Excluído com sucesso"
        }), 204
        
