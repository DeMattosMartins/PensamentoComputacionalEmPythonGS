# Future Skills Lab — Orientação de Carreiras (Python)

Projeto para a disciplina *Pensamento Computacional e Automação com Python* — sistema orientado a objetos que organiza perfis profissionais e gera recomendações de carreiras e trilhas de aprendizado.

## Estrutura de arquivos
- `models.py` — modelos: `Perfil`, `Competencia`, `CareerRecommender`
- `database.py` — salva/carrega perfis em `profiles.json`
- `main.py` — interface CLI para cadastro, listagem e recomendações
- `profiles.json` — arquivo gerado com os perfis (não versionado inicialmente)
- `ENTREGA.txt` — arquivo com nome e RM (coloque seus dados antes de enviar)

## Como executar (ambiente local)
1. Tenha Python 3.8+ instalado.
2. Clone este repositório (ou copie os arquivos).
3. No terminal, execute:
```bash
python3 main.py
```
4. Use o menu para cadastrar perfis, gerar recomendações ou criar a demo com 3 perfis.

## Funcionamento
- O `CareerRecommender` avalia um perfil comparando os níveis de competências com um mapa pré-definido de carreiras e devolve um score médio por carreira (0-100).
- A partir do score, são exibidas as 3 melhores carreiras e trilhas sugeridas.

## Critérios atendidos (conforme enunciado)
- Uso de classes e módulos — `models.py`, `database.py` e `main.py`.
- Estruturas de dados: listas e dicionários (internamente).
- CLI simples para interação.
- Documentação básica neste README.

```
Integrantes:

Mateus de Mattos Martins - RM564654
Gabriel dos Anjos Rocha de Santana - RM565532
João Pedro de Souza Ferreira - RM563869
```

## Observações e melhorias futuras
- Adicionar UI web com Flask/Streamlit.
- Aprimorar algoritmo de recomendação com pesos, normalização e mais dados.
- Testes unitários e CI (GitHub Actions).
