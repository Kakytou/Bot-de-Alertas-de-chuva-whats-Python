# Bot de Alertas de Chuva via WhatsApp

## Descrição
Esse projeto é um **bot em Python** que verifica a previsão do tempo para uma localização específica nesse código foi em São Paulo, e envia mensagens automáticas pelo **WhatsApp**, alertando se vai chover nas próximas 8 horas.  

O bot utiliza a **API Open-Meteo** para consultar a probabilidade de chuva e a quantidade de precipitação, e envia mensagens instantâneas usando a biblioteca **pywhatkit**. É possível agendar o bot para rodar em horários específicos todos os dias, nesse projeto está definido para as 08:00 e 16:05.

## Funcionalidades
- Consulta a previsão de chuva nas próximas 8 horas.  
- Envia mensagens pelo WhatsApp alertando se irá chover ou não.  
- Agendamento automático para rodar em horários definidos (por padrão: 08:00 e 16:05).  

## Tecnologias
- Python
- VSCode
- Bibliotecas Python:
  - `requests` → para consumir a API Open-Meteo  
  - `pywhatkit` → para enviar mensagens via WhatsApp  
  - `schedule` → para agendamento automático das verificações  
  - `datetime` → para manipulação de datas e horários  
- API utilizada: [Open-Meteo](https://open-meteo.com/)  
