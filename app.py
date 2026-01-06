from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import swisseph as swe
import datetime, json
from pdf_generator import generate_pdf

app = Flask(__name__)
CORS(app)

swe.set_sid_mode(swe.SIDM_LAHIRI)

with open("cities.json") as f:
    CITIES = json.load(f)

RASHIS = ["मेष","वृषभ","मिथुन","कर्क","सिंह","कन्या",
          "तुला","वृश्चिक","धनु","मकर","कुंभ","मीन"]

NAKSHATRAS = [
    "अश्विनी","भरणी","कृत्तिका","रोहिणी","मृगशिरा","आर्द्रा",
    "पुनर्वसु","पुष्य","आश्लेषा","मघा","पूर्वा फाल्गुनी",
    "उत्तर फाल्गुनी","हस्त","चित्रा","स्वाति","विशाखा",
    "अनुराधा","ज्येष्ठा","मूल","पूर्वाषाढ़ा","उत्तराषाढ़ा",
    "श्रवण","धनिष्ठा","शतभिषा","पूर्वा भाद्रपदा",
    "उत्तर भाद्रपदा","रेवती"
]

@app.route("/kundli")
def kundli():
    name = request.args.get("name")
    dob = request.args.get("dob")
    time = request.args.get("time")
    city = request.args.get("city")

    lat = CITIES[city]["lat"]
    lon = CITIES[city]["lon"]

    dt = datetime.datetime.strptime(dob + " " + time, "%Y-%m-%d %H:%M")
    jd = swe.julday(dt.year, dt.month, dt.day, dt.hour + dt.minute/60)

    houses, ascmc = swe.houses(jd, lat, lon)
    lagna = RASHIS[int(ascmc[0] / 30)]

    moon = swe.calc_ut(jd, swe.MOON)[0][0]
    nakshatra = NAKSHATRAS[int(moon / 13.3333)]

    result = {
        "Name": name,
        "City": city,
        "Lagna": lagna,
        "Nakshatra": nakshatra
    }

    return jsonify(result)

@app.route("/kundli/pdf")
def kundli_pdf():
    data = request.args.to_dict()
    file = generate_pdf(data)
    return send_file(file, as_attachment=True)

if __name__ == "__main__":
    app.run()