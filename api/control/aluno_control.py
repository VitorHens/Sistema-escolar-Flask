from flask import request, jsonify
from api.service.aluno_service import AlunoService
"""
Classe responsável por controlar os endpoints da API REST para a entidade Aluno.

Esta classe implementa métodos CRUD e utiliza injeção de dependência
para receber a instância de AlunoService, desacoplando a lógica de negócio
da camada de controle.
"""
class AlunoControl:
    def __init__(self, aluno_service:AlunoService):
        """
        Construtor da classe AlunoControl
        :param Aluno_service: Instância do AlunoService (injeção de dependência)
        """
        print("⬆️  AlunoControl.constructor()")
        self.__aluno_service = aluno_service

    def store(self):
        """Cria um novo Aluno"""
        print("🔵 AlunoControle.store()")
       
        aluno_body_request = request.json.get("Aluno")
        novo_id = self.__aluno_service.createAluno(aluno_body_request)

        obj_resposta = {
            "success": True,
            "message": "Cadastro realizado com sucesso",
            "data": {
                "Alunos": [
                    {
                        "alu_id": novo_id,
                        "alu_nome": aluno_body_request.get("alu_nome")
                    }
                ]
            }
        }

        if novo_id:
            return jsonify(obj_resposta), 200
        

    def index(self):
        """Lista todos os Alunos cadastrados"""
        print("🔵 AlunoControle.index()")
       
        array_Alunos = self.__aluno_service.findAll()
        
        return jsonify({
            "success": True,
            "message": "Busca realizada com sucesso",
            "data": {"Alunos": array_Alunos}
        }), 200
        

    def show(self):
          # Pega o alu_id diretamente da URI
        alu_id = request.view_args.get("alu_id")

        Aluno = self.__aluno_service.findById(alu_id)
        obj_resposta = {
            "success": True,
            "message": "Executado com sucesso",
            "data": {"Alunos": Aluno}
        }
        return jsonify(obj_resposta), 200
      

    def update(self):
        """Atualiza os dados de um Aluno existente"""
        print("🔵 AlunoControle.update()")
       
        # Pega o alu_id diretamente da URI
        alu_id = request.view_args.get("alu_id")

        # Pega os dados do Aluno no corpo da requisição
        json_Aluno = request.json.get("Aluno")
        print(json_Aluno)

        resposta = self.__aluno_service.updateAluno(alu_id, json_Aluno)
        return jsonify({
            "success": True,
            "message": "Aluno atualizado com sucesso",
            "data": {
                "Aluno": {
                    "alu_id": int(alu_id),
                    "alu_nome": json_Aluno.get("alu_nome")
                }
            }
        }), 200
   

    def destroy(self):
        """Remove um Aluno pelo ID"""
        print("🔵 AlunoControle.destroy()")
        # Pega o alu_id diretamente da URI
        alu_id = request.view_args.get("alu_id")
        
        excluiu = self.__aluno_service.deleteAluno(alu_id)
        if not excluiu:
            return jsonify({
                "success": False,
                "message": f"Não existe Aluno com id {alu_id}"
            }), 404

        return jsonify({
            "success": True,
            "message": "Excluído com sucesso"
        }), 204
        
