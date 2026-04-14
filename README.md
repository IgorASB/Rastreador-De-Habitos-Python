# 📋 Rastreador de Hábitos

Aplicação de linha de comando (CLI) escrita em Python para criar e acompanhar seus hábitos diários. Os dados são salvos localmente em um arquivo JSON, permitindo persistência entre sessões.

---

## ✨ Funcionalidades

- ✅ **Criar hábitos** com nome personalizado
- 📅 **Registrar conclusão** do hábito no dia atual (sem duplicatas)
- 📊 **Listar todos os hábitos** com o total de dias concluídos
- 💾 **Persistência automática** via arquivo `habitos.json`
- 🛡️ **Tratamento de erros** para leitura/escrita de arquivo e entradas inválidas

---

## 🚀 Como usar

### Pré-requisitos

- Python 3.10 ou superior

### Executando

```bash
# Clone o repositório
git clone https://github.com/IgorASB/rastreador-de-habitos-python.git

# Acesse a pasta
cd rastreador-de-habitos-python

# Execute o programa
python rastreador-de-habitos.py
```

### Menu principal

```
=== RASTREADOR DE HÁBITOS ===
1 - Listar hábitos
2 - Criar novo hábito
3 - Registrar hábito hoje
0 - Sair
```

---

## 🗂️ Estrutura do projeto

```
rastreador-de-habitos-python/
├── rastreador-de-habitos.py   # Código principal
├── habitos.json               # Arquivo de dados (gerado automaticamente)
└── README.md
```

---

## 🧱 Arquitetura

O projeto utiliza **orientação a objetos** e **dataclasses** do Python:

| Classe               | Responsabilidade                                                  |
|----------------------|-------------------------------------------------------------------|
| `Habito`             | Representa um hábito com nome e lista de datas concluídas         |
| `RastreadorHabitos`  | Gerencia o conjunto de hábitos, persistência e o menu interativo  |

Os dados são armazenados em `habitos.json` no seguinte formato:

```json
{
  "Leitura": {
    "nome": "Leitura",
    "dias_concluidos": ["2026-04-13", "2026-04-14"]
  }
}
```

---

## 🛠️ Tecnologias

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)
![JSON](https://img.shields.io/badge/Armazenamento-JSON-orange?style=flat)
![CLI](https://img.shields.io/badge/Interface-CLI-black?style=flat)

---

## 👤 Autor

**Igor** — [@IgorASB](https://github.com/IgorASB)
