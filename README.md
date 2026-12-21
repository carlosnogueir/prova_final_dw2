## Como executar

Na raiz do projeto, com o ambiente virtual ativo:

```
pip install -r requirements.txt
python app.py
```

Duas contas são criadas na primeira execução:

```
coordenacao@fatec.local   senha: prova123   (papel: coordenacao)
secretaria@fatec.local    senha: prova123   (papel: comum)
```

Para recomeçar com o banco original, pare o servidor e apague a pasta `instance`.

---

## Como entregar

Ao terminar **cada item**, grave e envie:

```
git add .
git commit -m "item 4"
git push
```

Use exatamente a mensagem `item N`, com o número do item. **Envie a cada item** — não deixe para o final.

---

## Estrutura do projeto

```
app.py                              # cria o app e as contas iniciais
models/minicurso.py                  # entidade Minicurso
models/usuario.py                   # entidade Usuario, com o campo papel
dao/minicurso_dao.py                 # acesso aos dados de Minicurso
dao/usuario_dao.py
controllers/minicurso_controller.py  # paginas
controllers/auth_controller.py      # entrar, criar conta e sair
controllers/api_controller.py       # dados em JSON
templates/                          # base, index, editar, login, cadastro
static/script.js
RESPOSTAS.md                        # voce escreve R1, R2 e o Item 12 aqui
```

---

## Itens

Todos os itens têm o **mesmo valor** e são **independentes**: se travar em um, passe ao seguinte. Os itens 2, 3, 4, 5, 7, 8, 9 e 10 estão marcados no código com um comentário `ITEM N`. Os itens 1 e 6 são **falhas**: o enunciado descreve o sintoma e o arquivo, e você encontra a causa.

### Item 1 — Falha no cadastro · `dao/minicurso_dao.py`

**Sintoma:** ao cadastrar pela tela, a mensagem de sucesso aparece, mas o registro **não fica gravado**: ele não aparece na lista.

**Está pronto quando:** um registro cadastrado pela tela aparece na lista e continua lá depois de parar e iniciar o servidor.

### Item 2 — Contagem e lista vazia · `templates/index.html`

Acima da lista, exiba:

- havendo registros, a contagem, no formato `N registro(s).` — por exemplo, `3 registro(s).`;
- não havendo nenhum, a frase `Nenhum minicurso cadastrado.`

**Está pronto quando:** com registros aparece só a contagem; depois de excluir todos, aparece só a frase.

### Item 3 — Contador na sessão · `controllers/minicurso_controller.py`

Conte, **na sessão**, quantas vezes a pessoa abriu a listagem. A chave da sessão deve se chamar `aberturas`. O template já exibe o valor, no rodapé da página.

**Está pronto quando:** o número ao lado de "Aberturas nesta sessão" aumenta de 1 em 1 a cada vez que a listagem é aberta.

### Item 4 — Gravar a edição · `controllers/minicurso_controller.py`

O formulário de edição abre preenchido e é enviado por `POST`, mas nada é gravado. Trate o envio na rota `editar`: grave a alteração e **redirecione** para a listagem.

**Está pronto quando:** depois de editar e salvar, a listagem mostra os valores novos e atualizar a página no navegador **não** repete a gravação.

### Item 5 — Proteção das páginas · `controllers/minicurso_controller.py`

Hoje qualquer pessoa abre a listagem e a edição sem entrar no sistema. Proteja **todas** as rotas desse Blueprint em **um ponto só**: quem não estiver logado deve ser redirecionado para a tela de entrada.

**Está pronto quando:** sem entrar no sistema, abrir `/` ou `/editar/1` leva à tela de entrada; depois de entrar, as páginas abrem normalmente.

### Item 6 — Falha no cadastro de conta · `controllers/auth_controller.py`

**Sintoma:** uma conta criada pela tela "Criar conta" **não consegue entrar** no sistema, embora as contas iniciais entrem normalmente. Além disso, a senha dessa conta fica **legível** no banco de dados.

**Está pronto quando:** uma conta nova, criada depois da correção, consegue entrar. (Contas criadas antes da correção continuam sem entrar: crie outra, com outro e-mail, para testar.)

### Item 7 — Ler um registro pela API · `controllers/api_controller.py`

Crie a rota `GET /api/minicursos/<id>`, que devolve **um** registro em JSON. Se o id não existir, a resposta é **404**, com o corpo `{"erro": "Minicurso nao encontrado."}`.

**Está pronto quando:** logado, abrir `/api/minicursos/1` mostra o JSON do registro, e `/api/minicursos/999` responde 404 com o JSON de erro.

### Item 8 — Atualizar a lista sem recarregar · `static/script.js`

Ao clicar em "atualizar lista", a página deve pedir a lista à API, no endereço `/api/minicursos`, e redesenhá-la com o que chegar, **sem recarregar**. Use as funções que já existem no arquivo. Se não for possível falar com o servidor, avise na tela.

**Está pronto quando:** ao clicar no botão, a lista é redesenhada e aparece o aviso "… registro(s) lido(s) sem recarregar a página."

### Item 9 — Remover um registro pela API · `controllers/api_controller.py`

Crie a rota `DELETE /api/minicursos/<id>`, que remove **um** registro. Em caso de sucesso, a resposta é **204**, sem corpo. Se o id não existir, **404**, com o corpo `{"erro": "Minicurso nao encontrado."}`.

Para testar, entre no sistema, abra o console do navegador **na aba do sistema** e execute:

```javascript
fetch("/api/minicursos/1", { method: "DELETE" })
  .then(function (r) { console.log(r.status); });
```

**Está pronto quando:** o console mostra 204 e o registro some da listagem; repetir o mesmo comando mostra 404.

### Item 10 — Quem pode excluir · `controllers/minicurso_controller.py`

Hoje **qualquer** pessoa autenticada exclui registros pela tela. Somente a coordenação deve poder. O papel da conta está na sessão, na chave `usuario_papel`, e vale `coordenacao` ou `comum`. Quem não tiver o papel certo recebe **403**.

**Está pronto quando:** entrando como `coordenacao@fatec.local`, a exclusão pela tela funciona; entrando como `secretaria@fatec.local`, a mesma exclusão responde 403 e o registro **continua** na lista.

### Item 11 — Respostas R1 e R2 · `RESPOSTAS.md`

**(a)** Em uma **janela anônima** (sem entrar no sistema), com o **painel de rede** aberto, abra **dois** endereços e anote o código de status de cada um:

- a página inicial do sistema: `/`
- o endereço da API: `/api/minicursos` — digite-o **por inteiro** na barra de endereços

**(b)** Depois **entre no sistema**, abra o console do navegador **na aba do sistema** e execute:

```javascript
fetch("/api/minicursos", { method: "PUT" })
  .then(function (r) { console.log(r.status); });
```

Em `RESPOSTAS.md`, registre os **três** códigos de status e explique, em uma ou duas frases suas em cada caso, por que o servidor respondeu cada um deles.

### Item 12 — Ambiente, documentação e Git

Duas coisas, no mesmo item:

- No `RESPOSTAS.md`, na seção "Ambiente e versionamento", escreva os **comandos exatos** que você usou nesta máquina para criar o ambiente virtual, instalar as dependências e executar o projeto; e explique por que `venv/` e `instance/` **não** vão para o repositório.
- No Git, cada item resolvido tem o **seu próprio** commit, com a mensagem `item N`, enviado ao GitHub durante a avaliação. Resolver dois itens e gravar os dois em um commit só **não** atende: o histórico precisa mostrar a sequência do seu trabalho. Se um item for resolvido de passagem junto com outro, cite os dois números na mensagem (`item 3 e 5`).

---

## Como esta parte é corrigida

Cada um dos 12 itens é avaliado como **atende** ou **não atende**, pelo critério "está pronto quando". Não há meio ponto por item.

**Nota da Parte III = (itens atendidos ÷ 12) × 5,0**


