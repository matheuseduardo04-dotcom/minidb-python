# Mini Banco de Dados Chave-Valor (estilo SQLite)

![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.1-lightgrey?logo=flask&logoColor=black)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-funcional-success)

Mini banco de dados chave-valor escrito em Python, com persistência em arquivo binário próprio. Inspirado em como o SQLite funciona: um único arquivo no disco com cabeçalho de identificação e registros codificados em bytes.

Acompanha duas interfaces de uso: uma CLI interativa e uma página web feita com Flask.

## Demonstração

![Interface web do MiniDB](screenshots/web.png)

## Funcionalidades

- Operações CRUD: inserir, buscar, atualizar, remover
- Persistência em arquivo binário com formato próprio (`MINIDB01`)
- Controle manual de gravação (`SAVE` / `DISCARD`) na CLI
- Auto-save na interface web
- Indicador visual de alterações pendentes (asterisco azul no prompt)
- Recarga manual do disco (`RELOAD`) para sincronizar entre interfaces

## Estrutura do projeto

```
MiniBancoDeDados/
├── minidb.py          # Engine: classe Database (formato binário)
├── cli.py             # Interface de linha de comando (REPL)
├── app.py             # Servidor Flask (interface web)
├── templates/
│   └── index.html     # Página HTML
├── screenshots/
│   └── web.png        # Captura da interface web
├── dados.db           # Arquivo de dados (gerado automaticamente)
└── README.md
```

## Requisitos

- Python 3.8+
- Flask (apenas para a interface web)

Instalação do Flask:

```bash
pip install flask
```

## Como rodar

### Interface de linha de comando (CLI)

```bash
python3 cli.py
```

Aparece o prompt `minidb>`. Quando há alterações não salvas, o prompt vira `minidb*>` (com asterisco azul).

### Interface web

```bash
python3 app.py
```

Acesse no navegador: http://127.0.0.1:5000

## Comandos da CLI

| Comando | Descrição |
|---|---|
| `SET <chave> <valor>` | Insere ou atualiza um par |
| `GET <chave>` | Mostra o valor de uma chave |
| `DEL <chave>` | Remove uma chave |
| `LIST` | Lista todos os pares |
| `CLEAR` | Apaga todos os dados |
| `SAVE` | Grava as alterações no disco |
| `DISCARD` | Desfaz alterações locais não salvas |
| `RELOAD` | Recarrega do disco (use após mudanças externas) |
| `HELP` | Mostra a ajuda |
| `EXIT` | Sai do programa |

## Formato binário do arquivo

O `dados.db` é um arquivo binário com a seguinte estrutura:

```
Bytes  | Conteúdo
-------+------------------------------------
0–7    | "MINIDB01"  (assinatura/magic number)
8–11   | nº de registros (uint32, big-endian)
       | Para cada registro:
       |   2 bytes  → tamanho da chave (uint16)
       |   N bytes  → chave (UTF-8)
       |   4 bytes  → tamanho do valor (uint32)
       |   M bytes  → valor (UTF-8)
```

A leitura/escrita é feita com o módulo `struct` do Python.

## Importante: uso simultâneo

Como CLI e Web são programas separados, cada um carrega o `dados.db` em memória ao iniciar. Se você editar pelo navegador enquanto a CLI está aberta, ela não vê automaticamente — use o comando `RELOAD` para sincronizar.

Regra prática: use **uma interface por vez**, ou recarregue manualmente ao trocar.

## Próximos passos

Ideias para evoluir o projeto:

- [ ] **Chaves com espaço entre aspas** — `SET "linguagem preferida" Python`
- [ ] **Tipos diferentes** — suporte a inteiros, listas, booleanos (hoje tudo vira string)
- [ ] **Comandos `KEYS` e `EXISTS`** — listar só as chaves e testar existência
- [ ] **Histórico de comandos** — seta pra cima na CLI usando módulo `readline`
- [ ] **Múltiplos bancos** — `USE outro.db` para alternar entre arquivos
- [ ] **Exportar/importar JSON** — botões na interface web para backup
- [ ] **TTL (expiração)** — chaves que somem automaticamente após N segundos
- [ ] **API REST** — expor as operações via JSON para outros apps consumirem

## Tecnologias

- Python 3
- Flask (interface web)
- Módulo `struct` (serialização binária)
- Jinja2 (templates HTML)
- HTML + CSS inline (sem frameworks)

## Autor

**Matheus Eduardo**

[![GitHub](https://img.shields.io/badge/GitHub-matheuseduardo04--dotcom-181717?logo=github)](https://github.com/matheuseduardo04-dotcom)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-matheuseduardo04-0A66C2?logo=linkedin)](https://www.linkedin.com/in/matheuseduardo04)

---

Projeto desenvolvido como estudo de estruturas de dados, serialização binária e desenvolvimento full-stack com Python.
