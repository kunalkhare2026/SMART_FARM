import streamlit as st
import requests
from datetime import datetime

st.set_page_config(
    page_title="SMART FARM",
    page_icon="🌾",
    layout="wide"
)

st.title("🌾 SMART FARM")
st.subheader("Smart Farmer Weather & Crop Advisory")
st.write("शेतकऱ्यांसाठी हवामान माहिती आणि पीक सल्ला")

st.divider()

city = st.text_input(
    "गावाचे किंवा शहराचे नाव लिहा:",
    value="Chandwad"
)
# VILLAGE AND DISTRICT
st.subheader("📍 शेतकऱ्याची माहिती")



districts = [
    "नाशिक", "पुणे", "अहमदनगर", "धुळे", "जळगाव",
    "नंदुरबार", "छत्रपती संभाजीनगर", "जालना",
    "बीड", "लातूर", "धाराशिव", "नांदेड",
    "परभणी", "हिंगोली", "अमरावती", "अकोला",
    "वाशिम", "बुलढाणा", "यवतमाळ", "नागपूर",
    "वर्धा", "भंडारा", "गोंदिया", "चंद्रपूर",
    "गडचिरोली", "मुंबई शहर", "मुंबई उपनगर",
    "ठाणे", "पालघर", "रायगड", "रत्नागिरी",
    "सिंधुदुर्ग", "सांगली", "सातारा", "कोल्हापूर",
    "सोलापूर"
]

district = st.selectbox("जिल्हा निवडा:", districts)
# VILLAGE NAMES - CHANDWAD TALUKA

villages = [
    "चांदवड",
    "नांदूरटेक",
    "रायपूर",
    "दुगाव",
    "गणूर",
    "तळेगाव रोही",
    "साळसाणे",
    "वडबारे",
    "पाथरशेंबे",
    "वाकी खुर्द",
    "वाकी बुद्रुक",
    "मंगरूळ",
    "शिरूर",
    "दरेगाव",
    "कळमदरे",
    "निंबाळे"
]

village = st.selectbox(
    "🏡 गावाचे नाव निवडा:",
    villages
)

city = village + ", Nashik, Maharashtra"
# ALL CROP NAMES
crops = {
    "गहू": "गव्हाची काळजी घ्या.",
    "तांदूळ": "भातशेतीची काळजी घ्या.",
    "ज्वारी": "ज्वारीची निगा राखा.",
    "बाजरी": "बाजरीची निगा राखा.",
    "मका": "मक्याची काळजी घ्या.",
    "नाचणी": "नाचणीची निगा राखा.",
    "वरई": "वरईची काळजी घ्या.",
    "कापूस": "कापसाची नियमित तपासणी करा.",
    "ऊस": "उसाचे योग्य व्यवस्थापन करा.",
    "सोयाबीन": "सोयाबीनची काळजी घ्या.",
    "तूर": "तुरीची निगा राखा.",
    "हरभरा": "हरभऱ्याची काळजी घ्या.",
    "मूग": "मुगाची निगा राखा.",
    "उडीद": "उडदाची निगा राखा.",
    "भुईमूग": "भुईमुगाची काळजी घ्या.",
    "तीळ": "तिळाची निगा राखा.",
    "सूर्यफूल": "सूर्यफुलाची काळजी घ्या.",
    "मोहरी": "मोहरीची निगा राखा.",
    "करडई": "करडईची काळजी घ्या.",
    "एरंडी": "एरंडीची निगा राखा.",
    "लसूण": "लसणाची काळजी घ्या.",
    "कांदा": "कांद्याची काळजी घ्या.",
    "बटाटा": "बटाट्याची निगा राखा.",
    "टोमॅटो": "टोमॅटोची काळजी घ्या.",
    "मिरची": "मिरचीची निगा राखा.",
    "वांगी": "वांग्याची काळजी घ्या.",
    "भेंडी": "भेंडीची निगा राखा.",
    "कोबी": "कोबीची काळजी घ्या.",
    "फ्लॉवर": "फ्लॉवरची निगा राखा.",
    "दोडका": "दोडक्याची काळजी घ्या.",
    "कारले": "कारल्याची निगा राखा.",
    "काकडी": "काकडीची काळजी घ्या.",
    "भोपळा": "भोपळ्याची निगा राखा.",
    "दुधी भोपळा": "दुधी भोपळ्याची काळजी घ्या.",
    "गवार": "गवारीची निगा राखा.",
    "पालक": "पालकाची काळजी घ्या.",
    "मेथी": "मेथीची निगा राखा.",
    "शेपू": "शेपुची काळजी घ्या.",
    "गाजर": "गाजराची निगा राखा.",
    "मुळा": "मुळ्याची काळजी घ्या.",
    "बीट": "बीटची काळजी घ्या.",
    "द्राक्षे": "द्राक्षबागेची काळजी घ्या.",
    "डाळिंब": "डाळिंबाची निगा राखा.",
    "आंबा": "आंब्याच्या बागेची काळजी घ्या.",
    "केळी": "केळीची निगा राखा.",
    "संत्रे": "संत्र्याच्या बागेची काळजी घ्या.",
    "मोसंबी": "मोसंबीची काळजी घ्या.",
    "पेरू": "पेरूची निगा राखा.",
    "पपई": "पपईची काळजी घ्या.",
    "चिकू": "चिकूच्या झाडांची काळजी घ्या.",
    "सीताफळ": "सीताफळाची निगा राखा.",
    "टरबूज": "टरबुजाची काळजी घ्या.",
    "खरबूज": "खरबुजाची काळजी घ्या.",
    "नारळ": "नारळाच्या झाडांची काळजी घ्या.",
    "काजू": "काजूच्या झाडांची काळजी घ्या.",
    "हळद": "हळदीची निगा राखा.",
    "आले": "आल्याची काळजी घ्या.",
    "लिंबू": "लिंबाच्या झाडांची काळजी घ्या."
}

crop = st.selectbox(
    "🌱 तुमचे पीक निवडा:",
    list(crops.keys())
)
if st.button("🌦️ हवामान माहिती मिळवा"):

    try:
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"
        geo_params = {
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json"
        }

        geo = requests.get(
            geo_url, params=geo_params, timeout=15
        )
        geo.raise_for_status()
        places = geo.json().get("results", [])

        if not places:
            st.error("गाव सापडले नाही. नाव तपासा.")
        else:
            place = places[0]
            lat = place["latitude"]
            lon = place["longitude"]

            weather_url = "https://api.open-meteo.com/v1/forecast"
            weather_params = {
                "latitude": lat,
                "longitude": lon,
                "current": (
                    "temperature_2m,relative_humidity_2m,"
                    "wind_speed_10m,weather_code"
                ),
                "daily": (
                    "temperature_2m_max,temperature_2m_min,"
                    "precipitation_probability_max"
                ),
                "forecast_days": 5,
                "timezone": "auto"
            }

            response = requests.get(
                weather_url, params=weather_params, timeout=15
            )
            response.raise_for_status()
            data = response.json()

            st.success(
                f"हवामान माहिती: {place['name']}, "
                f"{place.get('admin1', '')}"
            )

            current = data["current"]
            st.subheader("🌤️ सध्याचे हवामान")

            c1, c2, c3 = st.columns(3)
            c1.metric(
                "तापमान",
                f"{current['temperature_2m']} °C"
            )
            c2.metric(
                "आर्द्रता",
                f"{current['relative_humidity_2m']} %"
            )
            c3.metric(
                "वाऱ्याचा वेग",
                f"{current['wind_speed_10m']} km/h"
            )

            st.subheader("📅 पुढील 5 दिवसांचा अंदाज")
            daily = data["daily"]

            for i, day in enumerate(daily["time"]):
                date = datetime.strptime(day, "%Y-%m-%d")
                st.write(
                    f"**{date.strftime('%d-%m-%Y')}** | "
                    f"किमान तापमान: "
                    f"{daily['temperature_2m_min'][i]} °C | "
                    f"कमाल तापमान: "
                    f"{daily['temperature_2m_max'][i]} °C | "
                    f"पावसाची शक्यता: "
                    f"{daily['precipitation_probability_max'][i]} %"
                )

            st.divider()
            st.subheader(f"🌱 {crop} साठी सामान्य सल्ला")
            st.info(crops[crop])

            st.caption(
                "टीप: हा सामान्य शैक्षणिक सल्ला आहे. "
                "स्थानिक कृषी अधिकारी किंवा कृषी तज्ज्ञांचा "
                "सल्ला घेऊनच शेतीविषयक निर्णय घ्या."
            )

    except requests.RequestException as error:
        st.error(f"इंटरनेट किंवा हवामान सेवा समस्या: {error}")
    except (KeyError, ValueError, IndexError):
        st.error("माहिती मिळवताना अडचण आली. पुन्हा प्रयत्न करा.")

st.divider()
st.caption("SMART FARM | COPA Project")
st.caption("Developed by: Kunal Khare")
st.caption("M.S.J Industrial Training Institute, Chandwad")