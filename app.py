from flask import Flask, jsonify
import pandas as pd
import os

app = Flask(__name__)

datos = [
    {
        "dni": "70631403",
        "nombre": "LEONARDO FAVIO OLORTEGUI PADILLA",
        "miembro_mesa": False,
        "ubicacion": "LIMA / LIMA / ATE",
        "local": "IE 1228 LEONCIO PRADO GUTIERREZ- SECUNDARIA",
        "direccion": "CALLE LOS BOSQUEZ S/N ASOCIACIÓN VIRGEN DEL CARMEN"
    },
    {
        "dni": "10526358",
        "nombre": "GUSTAVO ANTONIO ARMEY TEJADA",
        "miembro_mesa": False,
        "ubicacion": "LIMA / LIMA / VILLA MARIA DEL TRIUNFO",
        "local": "IEP LA CATOLICA",
        "direccion": "JR IQUITOS 253"
    },
    {
        "dni": "70631303",
        "nombre": "ALFREDO FABRIZZIO NAVARRO TEJEDA",
        "miembro_mesa": False,
        "ubicacion": "LIMA / LIMA / ATE",
        "local": "IEP SACO OLIVEROS DE ATE",
        "direccion": "PASAJE SORIA 190"
    },
    {
        "dni": "60759836",
        "nombre": "DIEGO ALEXIS CCAIHUARI TINTAYA",
        "miembro_mesa": False,
        "ubicacion": "LIMA / LIMA / SAN JUAN DE MIRAFLORES",
        "local": "IE 7035 LEONCIO PRADO",
        "direccion": "JR PUNO MZ P LOTE 10"
    }
]

@app.route("/")
def home():
    df = pd.DataFrame(datos)

    # Ruta absoluta (mejor práctica)
    ruta = os.path.join(os.getcwd(), "resultado.xlsx")
    df.to_excel(ruta, index=False)

    return jsonify({
        "mensaje": "Consulta procesada correctamente",
        "archivo": ruta,
        "total": len(datos)
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)