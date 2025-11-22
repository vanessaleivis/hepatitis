from flask import Flask, request, jsonify
from models.hepatitis import prediccion

app = Flask(__name__)

@app.route("/api/hepatitis", methods=["POST"])
def calcular_prediccion_endpoint():

    if not request.is_json:
        return jsonify({"error": "El contenido debe ser JSON"}), 400

    data = request.get_json()

    campos_requeridos = ["Age",
    "Sex_encoded",
    "Estado Civil_encoded",
    "Ciudad_encoded",
    "Steroid",
    "Antivirals",	
    "Fatigue",
    "Malaise",
    "Anorexia",
    "Liver Big",
    "Liver Firm",
    "Spleen Palpable",
    "Spiders",
    "Ascites",
    "Varices",	
    "Bilirubin",
    "Alk Phosphate",
    "Sgot",
    "Albumin",
    "Protime",
    "Histology"
    ]
    for campo in campos_requeridos:
        if campo not in data:
            return jsonify({"error": f"Falta el campo '{campo}' en el JSON"}), 400

    try:
        # 3. Convertir a float
        Age = float (data["Age"])
        Sex_encoded = float(data["Sex_encoded"])
        Estado_Civil_encoded = float(["Estado_Civil_encoded"])
        Ciudad_encoded = float(data["Ciudad_encoded"])
        Steroid = float(data["Steroid"])
        Antivirals = float(data["Antivirals"])	
        Fatigue = float(data["Fatigue"])
        Malaise = float(data["Malaise"])
        Anorexia = float(data["Anorexia"])
        Liver_Big = float(data["Liver_Big"])
        Liver_Firm = float(data["Liver_Firm"])
        Spleen_Palpable = float(data["Spleen_Palpable"])
        Spiders = float(data["Spiders"])
        Ascites = float(data["Ascites"])
        Varices	= float(data["Varices"])
        Bilirubin = float(data["Bilirubin"])
        Alk_Phosphate = float(data["Alk_Phosphate"])
        Sgot = float(data["Sgot"])
        Albumin = float(data["Albumin"])
        Protime = float(data["Protime"])
        Histology =  float(data["Histology"])

        # 4. Validaciones simples (opcional)
        if Age <=  0:
            return jsonify({"error": "Todos los valores deben ser mayores que cero"}), 400

        # 5. Llamar al modelo
        resultado = prediccion = (Age, Sex_encoded, Estado_Civil_encoded, Ciudad_encoded, Steroid,
        Antivirals,	Fatigue, Malaise, Anorexia, Liver_Big, Liver_Firm, Spleen_Palpable, Spiders, Ascites,
        Varices, Bilirubin, Alk_Phosphate, Sgot, Albumin, Protime, Histology)

        # 6. Responder en formato JSON
        
        return ({
            "entrada": data,
            "resultado_modelo" : resultado
        }), 200

    except ValueError:
        return jsonify({"error": "Todos los valores deben ser numéricos"}), 400


# Endpoint de prueba simple (GET)
@app.route("/api/hepatitis/ejemplo", methods=["GET"])
def ejemplo():

    # Responder con un ejemplo de JSON
    ejemplo_data = {
    "modelo": "Modelo de Hepatitis",
    "random_state": 42,
    "max_iter": 1000,
    "metricas_train": {
        "accuracy": 1.0,
        "precision": 1.0,
        "recall": 1.0,
        "f1": 1.0
    },
    "metricas_test": {
        "accuracy": 1.0,
        "precision": 1.0,
        "recall": 1.0,
        "f1": 1.0
    },
    "n_features": 21,
    "features": [
        "Age",
        "Sex",
        "Estado_Civil",
        "Ciudad",
        "Steroid",
        "Antivirals",
        "Fatigue",
        "Malaise",
        "Anorexia",
        "Liver_Big",
        "Liver_Firm",
        "Spleen_Palpable",
        "Spiders",
        "Ascites",
        "Varices",
        "Bilirubin",
        "Alk_Phosphate",
        "Sgot",
        "Albumin",
        "Protime",
        "Histology"
    ]
}
    return jsonify(ejemplo_data), 200


if __name__ == "__main__":
    app.run(True)
    
   