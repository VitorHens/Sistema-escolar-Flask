# -*- coding: utf-8 -*-
from flask import request, jsonify
import traceback
from api.service.nota_service import NotaService
"""
Classe responsável por controlar os endpoints da API REST para a entidade Nota.

Implementa métodos de CRUD e autenticação, utilizando injeção de dependência
para receber a instância de NotaService, desacoplando a lógica de negócio
da camada de controle.
"""
class NotaControl:
    def __init__(self, nota_service: NotaService):
        """
        Construtor da classe NotaControl
        :param nota_service: Instância do NotaService (injeção de dependência)
        """
        print("⬆️  NotaControl.constructor()")
        self.__nota_service = nota_service    

    def store(self):
        """Cria um novo matrícula"""
        print("🔵 NotaControl.store()")
        
        json_Nota = request.json.get("Nota")
        newfre_id = self.__nota_service.createNota(json_Nota)
        return jsonify({
        "success": True,
        "message": "Cadastro realizado com sucesso",
        "data": {
            "Nota": {
                "fre_id": newfre_id,
                "Matricula":{
                    "matr_id":json_Nota.get("Matricula", {}).get("matr_id"),
                    "Turma": {
                        "tur_id": json_Nota.get("Matricula", {}).get("Turma", {}).get("tur_id"),
                        "Disciplina":{
                            "dis_id": json_Nota.get("Matricula", {}).get("Turma", {}).get("Disciplina", {}).get("dis_id"),
                            "dis_nome": json_Nota.get("Matricula", {}).get("Turma", {}).get("Disciplina", {}).get("dis_nome")
                        },
                        "Professor":{
                            "prof_id": json_Nota.get("Matricula", {}).get("Turma", {}).get("Professor", {}).get("prof_id"),
                            "prof_nome": json_Nota.get("Matricula", {}).get("Turma", {}).get("Professor", {}).get("prof_nome")
                        }
                    },
                    "Aluno": {
                        "alu_id": json_Nota.get("Matricula", {}).get("Aluno", {}).get("alu_id"),
                        "alu_nome": json_Nota.get("Matricula", {}).get("Aluno", {}).get("alu_nome")
                    }
                },
            }
        }
    }), 201
        

    def index(self):
        """Lista todos os matrículas cadastrados"""
        
        lista_Notas = self.__nota_service.findAll()
        return jsonify({
            "success": True,
            "message": "Executado com sucesso",
            "data": {"Notas": lista_Notas}
        }), 200
        

    def show(self, fre_id):
        """Busca um matrícula pelo ID"""
        
        Nota = self.__nota_service.findById(fre_id)
        return jsonify({
            "success": True,
            "message": "Executado com sucesso",
            "data": Nota
        }), 200
        

    def update(self, fre_id):
        """Atualiza os dados de um matrícula existente"""
        Nota_atualizado = self.__nota_service.updateNota(fre_id, request.json)

        if Nota_atualizado: 
            return jsonify({
                "success": True,
                "message": "Atualizado com sucesso",
                "data": {
                    "Nota": {
                        "fre_id": int(fre_id),
                        "fre": request.json["Nota"]["frequencia"],
                        "nota": request.json.get("Nota", {}).get("nota"),
                        "Matricula":{
                            "matr_id": request.json.get("Nota", {}).get("Matricula", {}).get("matr_id"),
                            "Turma": {
                                "tur_id": request.json.get("Nota", {}).get("Matricula", {}).get("Turma", {}).get("tur_id"),
                                "Disciplina":{
                                    "dis_id": request.json.get("Nota", {}).get("Matricula", {}).get("Turma", {}).get("Disciplina", {}).get("dis_id"),
                                    "dis_nome": request.json.get("Nota", {}).get("Matricula", {}).get("Turma", {}).get("Disciplina", {}).get("dis_nome")
                                },
                                "Professor":{
                                    "prof_id": request.json.get("Nota", {}).get("Matricula", {}).get("Turma", {}).get("Professor", {}).get("prof_id"),
                                    "prof_nome": request.json.get("Nota", {}).get("Matricula", {}).get("Turma", {}).get("Professor", {}).get("prof_nome")
                                }
                            },
                            "Aluno": {
                                "alu_id": request.json.get("Nota", {}).get("Matricula", {}).get("Aluno", {}).get("alu_id"),
                                "alu_nome": request.json.get("Nota", {}).get("Matricula", {}).get("Aluno", {}).get("alu_nome")
                            }
                        }
                    }                      
                }
            }), 200
        else:
            # Caso não tenha conseguido atualizar
            return jsonify({
                "success": False,
                "error": {
                    "message": f"Não foi possível atualizar o matrícula com ID {fre_id}",
                    "code": 404
                },
                "data": {}
            }), 404

    def destroy(self, fre_id):
        """Remove um matrícula pelo ID"""
        
        excluiu = self.__nota_service.deleteNota(fre_id)
        if not excluiu:
            return jsonify({
                "success": False,
                "message": "matrícula não encontrado",
                "error": {"message": f"Não existe matrícula com id {fre_id}"}
            }), 404

        return jsonify({
            "success": True,
            "message": "Excluído com sucesso"
        }), 204
        
