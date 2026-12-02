# Registro de Westeros

API REST para os meistres da Cidadela cadastrarem, consultarem, atualizarem e removerem personagens de Westeros, acabando com a bagunça dos pergaminhos.

Construída com **FastAPI**, **SQLModel** e **SQLite**.

## Tecnologias

- Python <versão>
- FastAPI
- SQLModel (SQLite)
- Uvicorn

## Como instalar e rodar

1. Clone o repositório e entre na pasta do projeto:

   ```bash
   git clone <https://github.com/gimenezb4tze/GC_IA_Dados_2026.git>
   cd atividade_CRUD
   ```

2. Crie e ative o ambiente virtual:

   ```bash
   python -m venv venv
   venv\Scripts\activate          # Windows
   source venv/bin/activate       # Linux/Mac
   ```

3. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

4. Rode a API:

   ```bash
   uvicorn main:app --reload
   ```

5. Acesse o Swagger:
   http://127.0.0.1:8000/docs

O banco `westeros.db` é criado automaticamente na primeira execução.

## Modelo do personagem

```json
{
  "nome": "Arya Stark",
  "casa": "Stark",
  "titulo": "Ninguém",
  "idade": 18,
  "vivo": true
}
```

## Endpoints

| Método | Rota                 | O que faz                                   | Status      |
|--------|----------------------|---------------------------------------------|-------------|
| POST   | `/personagens`       | Cadastra um personagem                      | 201         |
| GET    | `/personagens`       | Lista todos (filtro opcional `?casa=Stark`) | 200         |
| GET    | `/personagens/{id}`  | Busca um personagem                         | 200, 404    |
| PUT    | `/personagens/{id}`  | Atualiza um personagem                      | 200, 404    |
| DELETE | `/personagens/{id}`  | Remove um personagem                        | 204, 404    |

Dados inválidos (sem `nome` ou `casa`, ou `idade` negativa) retornam **422**.

## Evidências (prints do `/docs`)

### Create (POST /personagens)

Requisição enviada:
![Create - requisição](evidencias/CREATE_pt1.png)

Resposta recebida (201):
![Create - resposta](evidencias/CREATE_pt2.png)

### Read 

Listar todos (GET /personagens):
![Read - listar](evidencias/READ_listar.png)

Buscar por id (GET /personagens/{id}):
![Read - buscar por id](evidencias/READ_buscar_por_id.png)

### Update (PUT /personagens/{id})

Requisição enviada:
![Update - requisição](evidencias/UPDATE_pt1.png)

Resposta recebida (200):
![Update - resposta](evidencias/UPDATE_pt2.png)

### Delete (DELETE /personagens/{id})

![Delete](evidencias/DELETE.png)

## Sobre a Mhysa, personagem oficial do teste

Minha gata tem esse nome em homenagem à Daenerys, então tive que trazer ela pra esse exercício

**Mhysa, da Casa Gimenez**, "Melhor gatinha do mundo".

  ![Mhysa](evidencias/mhysa.png)

ps: foi extremamente difícil escolher apenas uma foto!



