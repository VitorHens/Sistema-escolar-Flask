from flask import request, jsonify
from api.service.professor_service import ProfessorService
"""
Classe responsável por controlar os endpoints da API REST para a entidade Professor.

Esta classe implementa métodos CRUD e utiliza injeção de dependência
para receber a instância de ProfessorService, desacoplando a lógica de negócio
da camada de controle.
"""
class ProfessorControl:
    def __init__(self, professor_service:ProfessorService):
        """
        Construtor da classe ProfessorControl
        :param professor_service: Instância do ProfessorService (injeção de dependência)
        """
        print("⬆️  ProfessorControl.constructor()")
        self.__professor_service = professor_service

    def login(self):
        print ("🔵 ProfessorControl.login()")
        """Autentica um funcionário pelo email e senha"""
        
        json_Professor = request.json.get("Professor")
        resultado = self.__professor_service.loginProfessor(json_Professor)
        return jsonify({
            "success": True,
            "message": "Login efetuado com sucesso!",
            "data": resultado
        }), 201

    def store(self):
        """Cria um novo Professor"""
        print("🔵 ProfessorControle.store()")
       
        professor_body_request = request.json.get("Professor")
        novo_id = self.__professor_service.createProfessor(professor_body_request)

        obj_resposta = {
            "success": True,
            "message": "Cadastro realizado com sucesso",
            "data": {
                "Professores": [
                    {
                        "prof_id": novo_id,
                        "prof_nome": professor_body_request.get("prof_nome")
                    }
                ]
            }
        }

        if novo_id:
            return jsonify(obj_resposta), 200
        

    def index(self):
        """Lista todos os Professores cadastrados"""
        print("🔵 ProfessorControle.index()")
       
        array_Professores = self.__professor_service.findAll()
        
        return jsonify({
            "success": True,
            "message": "Busca realizada com sucesso",
            "data": {"Professores": array_Professores}
        }), 200
        

    def show(self):
          # Pega o prof_id diretamente da URI
        prof_id = request.view_args.get("prof_id")

        Professor = self.__professor_service.findById(prof_id)
        obj_resposta = {
            "success": True,
            "message": "Executado com sucesso",
            "data": {"Professores": Professor}
        }
        return jsonify(obj_resposta), 200
      

    def update(self):
        """Atualiza os dados de um Professor existente"""
        print("🔵 ProfessorControle.update()")
       
        # Pega o prof_id diretamente da URI
        prof_id = request.view_args.get("prof_id")

        # Pega os dados do Professor no corpo da requisição
        json_Professor = request.json.get("Professor")
        print(json_Professor)

        resposta = self.__professor_service.updateProfessor(prof_id, json_Professor)
        return jsonify({
            "success": True,
            "message": "Professor atualizado com sucesso",
            "data": {
                "Professor": {
                    "prof_id": int(prof_id),
                    "prof_nome": json_Professor.get("prof_nome")
                }
            }
        }), 200
   

    def destroy(self):
        """Remove um Professor pelo ID"""
        print("🔵 ProfessorControle.destroy()")
        # Pega o prof_id diretamente da URI
        prof_id = request.view_args.get("prof_id")
        
        excluiu = self.__professor_service.deleteProfessor(prof_id)
        if not excluiu:
            return jsonify({
                "success": False,
                "message": f"Não existe Professor com id {prof_id}"
            }), 404

        return jsonify({
            "success": True,
            "message": "Excluído com sucesso"
        }), 204
        
