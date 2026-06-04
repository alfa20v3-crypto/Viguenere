from flask import Flask, render_template, request

app = Flask(__name__)

def generar_clave(texto, clave):
    clave = clave.upper()
    resultado = ""
    j = 0

    for char in texto:
        if char.isalpha():
            resultado += clave[j % len(clave)]
            j += 1
        else:
            resultado += char

    return resultado

def cifrar_vigenere(texto, clave):
    texto = texto.upper()
    clave_extendida = generar_clave(texto, clave)

    resultado = ""

    for t, k in zip(texto, clave_extendida):
        if t.isalpha():
            valor = (ord(t) - ord('A') + ord(k) - ord('A')) % 26
            resultado += chr(valor + ord('A'))
        else:
            resultado += t

    return resultado

def descifrar_vigenere(texto, clave):
    texto = texto.upper()
    clave_extendida = generar_clave(texto, clave)

    resultado = ""

    for t, k in zip(texto, clave_extendida):
        if t.isalpha():
            valor = (ord(t) - ord('A') - (ord(k) - ord('A'))) % 26
            resultado += chr(valor + ord('A'))
        else:
            resultado += t

    return resultado

@app.route("/", methods=["GET", "POST"])
def inicio():
    resultado = ""

    if request.method == "POST":
        texto = request.form["texto"]
        clave = request.form["clave"]
        accion = request.form["accion"]

        if accion == "cifrar":
            resultado = cifrar_vigenere(texto, clave)
        else:
            resultado = descifrar_vigenere(texto, clave)

    return render_template("index.html", resultado=resultado)

if __name__ == "__main__":
    app.run(debug=True)