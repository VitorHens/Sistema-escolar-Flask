# -*- coding: utf-8 -*-
from flask import request, jsonify
import traceback
from api.service.matricula_service import MatriculaService
"""
Classe responsável por controlar os endpoints da API REST para a entidade Matricula.

Implementa métodos de CRUD e autenticação, utilizando injeção de dependência
para receber a instância de MatriculaService, desacoplando a lógica de negócio
da camada de controle.
"""
class MatriculaControl:
    def __init__(self, matricula_service: MatriculaService):
        """
        Construtor da classe MatriculaControl
        :param matricula_service: Instância do MatriculaService (injeção de dependência)
        """
        print("⬆️  MatriculaControl.constructor()")
        self.__matricula_service = matricula_service    

    def store(self):
        """Cria um novo matrícula"""
        print("🔵 MatriculaControl.store()")
        
        json_Matricula = request.json.get("Matricula")
        newmatr_id = self.__matricula_service.createMatricula(json_Matricula)
        return jsonify({
        "success": True,
        "message": "Cadastro realizado com sucesso",
        "data": {
            "Matricula": {
                "matr_id": newmatr_id,
                "Turma": {
                    "tur_id": json_Matricula.get("Turma", {}).get("tur_id"),
                    "Disciplina":{
                        "dis_id": json_Matricula.get("Turma", {}).get("Disciplina", {}).get("dis_id"),
                        "dis_nome": json_Matricula.get("Turma", {}).get("Disciplina", {}).get("dis_nome")
                    },
                    "Professor":{
                        "prof_id": json_Matricula.get("Turma", {}).get("Professor", {}).get("prof_id"),
                        "prof_nome": json_Matricula.get("Turma", {}).get("Professor", {}).get("prof_nome")
                    }
                },
                "Aluno": {
                    "alu_id": json_Matricula.get("Aluno", {}).get("alu_id"),
                    "alu_nome": json_Matricula.get("Aluno", {}).get("alu_nome")
                },
            }
        }
    }), 201
        

    def index(self):
        """Lista todos os matrículas cadastrados"""
        
        lista_Matriculas = self.__matricula_service.findAll()
        return jsonify({
            "success": True,
            "message": "Executado com sucesso",
            "data": {"Matriculas": lista_Matriculas}
        }), 200
        

    def show(self, matr_id):
        """Busca um matrícula pelo ID"""
        
        Matricula = self.__matricula_service.findById(matr_id)
        return jsonify({
            "success": True,
            "message": "Executado com sucesso",
            "data": Matricula
        }), 200
        

    def update(self, matr_id):
        """Atualiza os dados de um matrícula existente"""
        Matricula_atualizado = self.__matricula_service.updateMatricula(matr_id, request.json)

        if Matricula_atualizado: 
            return jsonify({
                "success": True,
                "message": "Atualizado com sucesso",
                "data": {
                "Matricula": {
                    "matr_id": int(matr_id),
                    "Turma": {
                        "tur_id": request.json["Matricula"]["Turma"].get("tur_id"),
                        "Disciplina":{
                            "dis_id": request.json["Matricula"]["Turma"].get("Disciplina", {}).get("dis_id"),
                            "dis_nome": request.json["Matricula"]["Turma"].get("Disciplina", {}).get("dis_nome")
                        },
                        "Professor":{
                            "prof_id": request.json["Matricula"]["Turma"].get("Professor", {}).get("prof_id"),
                            "prof_nome": request.json["Matricula"]["Turma"].get("Professor", {}).get("prof_nome")
                        }
                    },
                    "Aluno": {
                        "alu_id": request.json["Matricula"]["Aluno"].get("alu_id"),
                        "alu_nome": request.json["Matricula"]["Aluno"].get("alu_nome")
                    },
                }                      
                }
            }), 200
        else:
            # Caso não tenha conseguido atualizar
            return jsonify({
                "success": False,
                "error": {
                    "message": f"Não foi possível atualizar o matrícula com ID {matr_id}",
                    "code": 404
                },
                "data": {}
            }), 404

    def destroy(self, matr_id):
        """Remove um matrícula pelo ID"""
        
        excluiu = self.__matricula_service.deleteMatricula(matr_id)
        if not excluiu:
            return jsonify({
                "success": False,
                "message": "matrícula não encontrado",
                "error": {"message": f"Não existe matrícula com id {matr_id}"}
            }), 404

        return jsonify({
            "success": True,
            "message": "Excluído com sucesso"
        }), 204
        
