# Respostas — Avaliação Final de DW2 — Versão R

Nome:

RA:

## R1 (Item 11, parte a)

Sem estar autenticado, abra as duas rotas pelo navegador e pelo console.

Status da página  /  : 302

Status da API  /api/minicursos  : 401

Explicação (com suas palavras, por que os dois números são diferentes):

A página `/` pertence ao Blueprint protegido, por isso o navegador é redirecionado com status 302 para a tela de entrada. A API retorna 401 diretamente, pois exige autenticação e informa a recusa em JSON.


## R2 (Item 11, parte b)

Agora **autenticado**, execute no console do navegador:

    fetch("/api/minicursos", { method: "PUT" })

Status observado: 405

Explicação (com suas palavras, por que o servidor responde esse número):

O método PUT não está permitido na rota `/api/minicursos`, que aceita apenas GET. Por isso o servidor responde 405 Method Not Allowed.


## Ambiente e versionamento (Item 12)

Comandos exatos que você usou para criar o ambiente virtual, instalar as
dependências e executar o projeto nesta máquina:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Por que `venv/` e `instance/` não vão para o repositório:

`venv/` contém o ambiente virtual e arquivos de execução locais, que podem variar entre máquinas e não devem ser versionados. `instance/` contém o banco SQLite e dados locais gerados pela aplicação, que são específicos desta execução e não fazem parte do código-fonte.


