# Exercício Técnico — Catálogo de Produtos

Bem-vindo/a! Este exercício avalia conhecimentos de Python, Flask e SQLite.  
Tens **±2 horas** para completar as tarefas obrigatórias. A tarefa extra é um bónus.

---

## Estrutura do projeto

```
.
├── app.py            ← Aplicação Flask (rotas a implementar)
├── database.py       ← Camada de acesso à BD (a implementar)
├── requirements.txt
├── static/
│   └── style.css     ← Folha de estilos (podes editar à vontade)
└── templates/
    ├── base.html     ← Layout base (já implementado)
    ├── list.html     ← Template de listagem (a implementar)
    └── detail.html   ← Template de detalhe (a implementar)
```

---

## Instalação

```bash
# 1. Cria e ativa um ambiente virtual
python -m venv venv
source venv/bin/activate      # Linux/macOS
# venv\Scripts\activate       # Windows

# 2. Instala as dependências
pip install -r requirements.txt

# 3. Arranca o servidor
python app.py
```

A aplicação fica disponível em **http://127.0.0.1:5000**.  
A base de dados `catalog.db` é criada automaticamente quando corres `python app.py`, **depois de implementares a Tarefa 0**.

> Podes também inicializar a BD manualmente: `python database.py`

---

## Tarefas

### Tarefa 0 — Criar a base de dados  *(obrigatória)*

Ficheiro a editar: `database.py` → função `init_db()`

Quero um catálogo de **produtos de hardware** (periféricos, monitores, som, acessórios, etc.).  
Cada produto deve ter:

| Campo | Tipo | Notas |
|---|---|---|
| `id` | inteiro | chave primária auto-incrementada |
| `name` | texto | nome do produto, obrigatório |
| `category` | texto | categoria, obrigatório |
| `price` | decimal | preço em €, obrigatório |
| `stock` | inteiro | quantidade em stock, default 0 |
| `description` | texto | descrição curta, opcional |
| `created_at` | data | preenchida automaticamente pela BD |

- [ ] Escrever o SQL de criação da tabela `products`.
- [ ] Inserir **pelo menos 8 produtos** de exemplo em categorias variadas.
- [ ] Correr `python database.py` e confirmar que a BD é criada sem erros.

---

### Tarefa 1 — Listagem de produtos  *(obrigatória)*

Ficheiros a editar: `app.py` → rota `/` e `templates/list.html`

- [ ] Implementar a rota que lê **todos os produtos** da BD e os passa ao template.
- [ ] Renderizar uma tabela (ou cards) com: **nome**, **categoria**, **preço** e **stock**.
- [ ] O nome de cada produto deve ser um **link** para a página de detalhe.
- [ ] Mostrar o **total** de produtos listados.

---

### Tarefa 2 — Detalhe de produto  *(obrigatória)*

Ficheiros a editar: `app.py` → rota `/product/<id>` e `templates/detail.html`

- [ ] Implementar a rota que recebe o `id` e devolve os dados desse produto.
- [ ] Se o produto **não existir**, retornar um erro `404`.
- [ ] No template, exibir **todos os campos** do produto.
- [ ] Preço formatado com 2 casas decimais e símbolo **€**.
- [ ] Indicar visualmente se o produto está **Em stock** ou **Esgotado**.
- [ ] Incluir um link **← Voltar à listagem**.

---

### Tarefa Extra — Filtro por categoria  *(bónus)*

- [ ] Adicionar à rota `/` suporte ao query param `?category=<nome>`.
- [ ] Mostrar na página de listagem um formulário/select com as categorias disponíveis.
- [ ] Ao selecionar uma categoria, a lista filtra automaticamente os produtos.

---

## O que será avaliado

| Critério | Peso |
|---|---|
| Schema SQL correto e dados de exemplo adequados | 15 % |
| Rotas a funcionar corretamente | 25 % |
| Consultas SQL corretas e seguras (sem SQL injection) | 20 % |
| Templates Jinja2 limpos e funcionais | 20 % |
| Tratamento de erros (404, etc.) | 10 % |
| Qualidade e legibilidade do código | 10 % |

---

## Notas

- Podes adicionar CSS ao `base.html` se quiseres melhorar o aspeto.
- Faz **commits** à medida que avances — a história de commits também é avaliada.
- Em caso de dúvida, assume um comportamento razoável e documenta a tua decisão num comentário.
