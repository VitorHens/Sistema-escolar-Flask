# Sistema escolar em Python com Flask

Projeto acadêmico em dupla de [Vitor Hens](https://github.com/VitorHens) e [Felipe Gamez Sanches](https://github.com/FelipeGSanches09). As versões em [Node.js](https://github.com/VitorHens/Sistema-escolar-JS) e [Flask](https://github.com/VitorHens/Sistema-escolar-Flask) tratam do mesmo fluxo escolar com organizações de código diferentes.

![Painel com acesso aos seis módulos](docs/painel.png)

## O que dá para fazer

O professor pode organizar turmas, matricular alunos e acompanhar notas e frequência. Cada área tem busca, cadastro, edição e exclusão. O menu indica a página atual e o botão **Sair** encerra a sessão no navegador.

<details>
<summary>Ver tela de entrada</summary>

![Tela de acesso do professor](docs/login.png)

</details>

## Como executar no Windows

Use Python com pip e MySQL. Abra o PowerShell na raiz deste repositório. O servidor usa a conta local `root` do MySQL em `127.0.0.1:3306`. Informe a senha apenas na sessão atual.

```powershell
$env:DB_PASSWORD = [System.Net.NetworkCredential]::new('', (Read-Host 'Senha do MySQL' -AsSecureString)).Password
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Banco de dados

As duas versões usam o banco `universidadeWeb`. Se ele já estiver configurado, pule esta etapa. Para criar as tabelas e carregar os dados de exemplo em uma instalação nova, execute o instalador que lê [docs/Banco.sql](docs/Banco.sql).

```powershell
.\.venv\Scripts\python.exe install.py
```

### Iniciar o servidor

```powershell
.\.venv\Scripts\python.exe app.py
```

Abra [a tela de login](http://localhost:8080/Login.html) no navegador. Para executar as duas versões ao mesmo tempo, defina `$env:PORT = '8081'` antes de iniciar o segundo servidor e acesse [a porta 8081](http://localhost:8081/Login.html).

### Primeiro acesso

No banco de demonstração, consulte uma conta de exemplo no MySQL.

```sql
SELECT prof_nome, prof_id FROM universidadeWeb.professor ORDER BY prof_id LIMIT 1;
```

Informe o nome e o ID na tela de acesso. O ID é um identificador público. Use este projeto apenas para demonstração local com dados fictícios. Para uso real, substitua o acesso por nome e ID por autenticação com senha individual.

### Roteiro de teste

1. Entre com uma conta de professor do banco local.
2. Cadastre uma disciplina e vincule uma turma a ela e a um professor.
3. Cadastre um aluno e faça a matrícula nessa turma.
4. Registre uma nota e a frequência. Reabra a tela e confira os dados salvos.
5. Edite a nota, confira a alteração e exclua os registros de teste na ordem inversa das dependências.
6. Clique em **Sair** e confira o retorno à tela de entrada.

### Ambiente de validação

Os testes locais usaram Python 3.14 e Flask com MariaDB do XAMPP e Chrome. Foram conferidos o login, a saída, os formulários dos seis módulos em largura de celular e as operações de criação, consulta, edição e exclusão da API.

Para apontar o servidor para um banco de teste já preparado, defina `DB_PORT` e `DB_NAME` antes de iniciar. Os valores padrão são `3306` e `universidadeWeb`. O instalador usa o banco padrão. O Flask gera uma chave temporária ao iniciar se a variável `JWT_SECRET` estiver vazia.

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
