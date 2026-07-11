from flask import Flask

app = Flask(__name__)

led = False

@app.get("/")
def inicio():
    estado = "Ligado" if led else "Desligado"

    return {
        "projeto": "Automoção Residencial",
        "led": estado
    }

@app.get("/Ligar")
def ligar():

    global led

    led = True

    return {"mensagem": "LED Ligado"}

@app.get("/Desligado")
def desligado():

    global led

    led = False

    return {"mensagem": "LED Desligado"}

@app.get("/status")
def status():

    return {
        "led": "ligado" if led else "Desligado"
    }

if __name__ == "__main__":
    app.run(debug=True)