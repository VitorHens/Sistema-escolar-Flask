# Sistema escolar em Python com Flask

Projeto acadêmico em dupla de [Vitor Hens](https://github.com/VitorHens) e [Felipe Gamez Sanches](https://github.com/FelipeGSanches09). As versões em [Node.js](https://github.com/VitorHens/Sistema-escolar-JS) e [Flask](https://github.com/VitorHens/Sistema-escolar-Flask) tratam do mesmo fluxo escolar com organizações de código diferentes.

**Publicação em andamento.** Os arquivos estão sendo enviados por módulo. As instruções de execução completa dependem da publicação dos arquivos de inicialização.

## Como os dados se relacionam

Um professor e uma disciplina formam uma turma. A matrícula vincula o aluno à turma e serve de referência para registrar nota e frequência.

- [Modelo de disciplina](api/model/disciplina.py) — valida o identificador e o nome antes de salvar.
- [Banco de dados](docs/Banco.sql) — mostra as tabelas e seus relacionamentos no MySQL.

## Divisão dos módulos

| Participante | Módulos |
| --- | --- |
| Vitor | Disciplina, turma e matrícula |
| Felipe | Aluno, professor e nota |

[Ver o portfólio de Vitor](https://github.com/VitorHens)
