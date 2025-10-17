import pywhatkit
import requests
import time
import schedule
import datetime

def verificar_chuva():
    url = "https://api.open-meteo.com/v1/forecast?latitude=-23.5475&longitude=-46.6361&hourly=precipitation_probability,rain"

    response = requests.get(url)
    data = response.json()

    telefone = "+XXXXXXXXXXXXX"

    prob_chuva = data["hourly"]["precipitation_probability"][:8]
    chuva = data["hourly"]["rain"][:8]

    def VaiChover():
        for prchuva, chu in zip(prob_chuva,chuva):
            if prchuva > 50 or chu > 0:
                return True
        return False
    
    horaAtual = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
    if VaiChover():
        pywhatkit.sendwhatmsg_instantly(telefone, f"Previsão {horaAtual}: IRÁ chover nas próximas 8 horas, prepare o guarda chuva.", 15, True, 5)
    else:
        pywhatkit.sendwhatmsg_instantly(telefone, f"Previsão {horaAtual}: NÃO irá chover nas próximas 8 horas", 15, True, 5)

schedule.every().day.at("08:00").do(verificar_chuva)
schedule.every().day.at("16:05").do(verificar_chuva)

while True:
    schedule.run_pending()
    time.sleep(60)
