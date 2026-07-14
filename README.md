# Automação Residencial com Python

Projeto desenvolvido em Python utilizando Flask para simular um sistema de automação residencial. A aplicação permite controlar o estado de um dispositivo (LED) por meio de requisições HTTP, demonstrando conceitos básicos de Internet das Coisas (IoT) e desenvolvimento de APIs.

## Funcionalidades

* Simulação de um LED residencial
* Ligar o dispositivo
* Desligar o dispositivo
* Consultar o estado atual
* API acessível pelo navegador

## Tecnologias utilizadas

* Python 3
* Flask

## Instalação

Instale as dependências do projeto:

```bash
python -m pip install -r requirements.txt
```

## Como executar

Inicie o servidor Flask:

```bash
python app.py
```

A aplicação ficará disponível em:

```text
http://127.0.0.1:5000
```

## Rotas disponíveis

| Método | Rota        | Descrição                      |
| ------ | ----------- | ------------------------------ |
| GET    | `/`         | Página inicial da API          |
| GET    | `/ligar`    | Liga o LED                     |
| GET    | `/desligar` | Desliga o LED                  |
| GET    | `/status`   | Consulta o estado atual do LED |

## Estrutura do projeto

```text
automacao-residencial-python/
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Melhorias futuras

* Controle de múltiplos dispositivos
* Integração com Raspberry Pi
* Controle de sensores de temperatura e umidade
* Interface web para gerenciamento
* Banco de dados para histórico de eventos
* Autenticação de usuários

## Objetivo do projeto

Este projeto foi desenvolvido para praticar conceitos de APIs REST, Flask e automação residencial. Embora utilize uma simulação em software, sua estrutura pode ser adaptada para controlar dispositivos físicos, como LEDs, relés e sensores conectados a um Raspberry Pi ou outro microcontrolador compatível.

## Autor

Mikael Márcio Macêdo Silva 
