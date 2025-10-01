# mongodb-eduhub-project

Projeto: Banco de dados MongoDB para plataforma e-learning **EduHub**

## Estrutura
- notebooks/eduhub_mongodb_project.ipynb
- fonte/eduhub_queries.py
- dados/sample_data.json
- dados/schema_validation.json
- documentos/analise_de_desempenho.md

## Requisitos
- MongoDB v8.0+
- Python 3.9+
- Bibliotecas: pymongo, pandas

## Configuração
1. Clone o repositório.
2. Inicie o MongoDB localmente ou configure MONGO_URI para sua instância Atlas.
3. Instale dependências: `pip install pymongo pandas`
4. Execute `python generate_sample_data.py` para popular dados de amostra.
5. Abra `notebooks/eduhub_mongodb_project.ipynb` e execute todas as células.

## Entregáveis
- Notebook com resultados executados
- eduhub_queries.py com funções reutilizáveis
- sample_data.json com dados de amostra
- análise_de_desempenho.md (explicar índices, explain() e melhorias)
