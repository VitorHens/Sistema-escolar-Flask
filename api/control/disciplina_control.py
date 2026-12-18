from flask import request, jsonify
from api.service.disciplina_service import DisciplinaService
"""
Classe responsável por controlar os endpoints da API REST para a entidade Disciplina.

Esta classe implementa métodos CRUD e utiliza injeção de dependência
para receber a instância de DisciplinaService, desacoplando a lógica de negócio
da camada de controle.
"""
class DisciplinaControl:
    def __init__(self, disciplina_service:DisciplinaService):
        """
        Construtor da classe DisciplinaControl
        :param disciplina_service: Instância do DisciplinaService (injeção de dependência)
        """
        print("⬆️  DisciplinaControl.constructor()")
        self.__disciplina_service = disciplina_service

    def store(self):
        """Cria um novo Disciplina"""
        print("🔵 DisciplinaControle.store()")
       
        disciplina_body_request = request.json.get("Disciplina")
        novo_id = self.__disciplina_service.createDisciplina(disciplina_body_request)

        obj_resposta = {
            "success": True,
            "message": "Cadastro realizado com sucesso",
            "data": {
                "Disciplinas": [
                    {
                        "dis_id": novo_id,
                        "dis_nome": disciplina_body_request.get("dis_nome")
                    }
                ]
            }
        }

        if novo_id:
            return jsonify(obj_resposta), 200
        

    def index(self):
        """Lista todos os Disciplinas cadastrados"""
        print("🔵 DisciplinaControle.index()")
       
        array_Disciplinas = self.__disciplina_service.findAll()
        
        return jsonify({
            "success": True,
            "message": "Busca realizada com sucesso",
            "data": {"Disciplinas": array_Disciplinas}
        }), 200
        

    def show(self):
          # Pega o dis_id diretamente da URI
        dis_id = request.view_args.get("dis_id")

        Disciplina = self.__disciplina_service.findById(dis_id)
        if not Disciplina:
            return jsonify(success=False, message="Disciplina não encontrada."), 404
        obj_resposta = {
            "success": True,
            "message": "Executado com sucesso",
            "data": {"Disciplinas": Disciplina}
        }
        return jsonify(obj_resposta), 200
      

    def update(self):
        """Atualiza os dados de um Disciplina existente"""
        print("🔵 DisciplinaControle.update()")
       
        # Pega o dis_id diretamente da URI
        dis_id = request.view_args.get("dis_id")

        # Pega os dados do Disciplina no corpo da requisição
        json_Disciplina = request.json.get("Disciplina")


        if not self.__disciplina_service.findById(dis_id):
            return jsonify(success=False, message="Disciplina não encontrada."), 404
        self.__disciplina_service.updateDisciplina(dis_id, json_Disciplina)
        return jsonify({
            "success": True,
            "message": "Disciplina atualizada com sucesso",
            "data": {
                "Disciplina": {
                    "dis_id": int(dis_id),
                    "dis_nome": json_Disciplina.get("dis_nome")
                }
            }
        }), 200
   

    def destroy(self):
        """Remove um Disciplina pelo ID"""
        print("🔵 DisciplinaControle.destroy()")
        # Pega o dis_id diretamente da URI
        dis_id = request.view_args.get("dis_id")
        
        excluiu = self.__disciplina_service.deleteDisciplina(dis_id)
        if not excluiu:
            return jsonify({
                "success": False,
                "message": f"Não existe Disciplina com id {dis_id}"
            }), 404

        return jsonify({
            "success": True,
            "message": "Excluído com sucesso"
        }), 204
        
