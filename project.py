from flask import Flask, render_template, request
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor
from datetime import datetime

app = Flask(__name__)

# ------------------------------
# Load dataset & train model
# ------------------------------
df = pd.read_csv("data.csv")

# Data cleaning (fill missing, remove negatives)
pollutants = ['PM2.5','PM10','NO2','SO2','CO','Ozone']
for col in pollutants:
    df[col] = df[col].fillna(df[col].median())
df['Holidays_Count'] = df['Holidays_Count'].fillna(df['Holidays_Count'].median())
df['Days'] = df['Days'].fillna(df['Days'].median())
df = df.dropna(subset=['AQI'])
for col in pollutants + ['AQI']:
    df = df[df[col] >= 0]

# Date features
df['Date_Combined'] = pd.to_datetime(df[['Year','Month','Date']])
df['DayOfYear'] = df['Date_Combined'].dt.dayofyear
df['Month'] = df['Date_Combined'].dt.month
df['Year'] = df['Date_Combined'].dt.year

# Features and target
features = ['Holidays_Count','Days','PM2.5','PM10','NO2','SO2','CO','Ozone','DayOfYear','Month','Year']
X = df[features]
y = df['AQI']

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

model = RandomForestRegressor(n_estimators=200, random_state=42)
model.fit(X_scaled, y)

# AQI category function
def aqi_category(aqi):
    if aqi <= 50:
        return "Good", "green", "Safe to go outside."
    elif aqi <= 100:
        return "Moderate", "#b59000", "Sensitive groups limit outdoor activity."
    elif aqi <= 150:
        return "Unhealthy for Sensitive Groups", "orange", "Sensitive groups should reduce outdoor activity."
    elif aqi <= 200:
        return "Unhealthy", "red", "Everyone may experience health effects. Limit outdoor exposure."
    elif aqi <= 300:
        return "Very Unhealthy", "purple", "Health alert! Stay indoors."
    else:
        return "Hazardous", "maroon", "Emergency! Stay indoors, wear mask and use air purifiers."

# ------------------------------
# Routes
# ------------------------------
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        # Get user input
        date_str = request.form['date']
        date = datetime.strptime(date_str, "%Y-%m-%d")
        holidays_count = float(request.form['holidays_count'])
        days = int(request.form['days'])
        pm25 = float(request.form['pm25'])
        pm10 = float(request.form['PM10'])
        no2 = float(request.form['NO2'])
        so2 = float(request.form['SO2'])
        co = float(request.form['CO'])
        ozone = float(request.form['Ozone'])

        day_of_year = date.timetuple().tm_yday
        month = date.month
        year = date.year

        user_input = pd.DataFrame([{
            'Holidays_Count': holidays_count,
            'Days': days,
            'PM2.5': pm25,
            'PM10': pm10,
            'NO2': no2,
            'SO2': so2,
            'CO': co,
            'Ozone': ozone,
            'DayOfYear': day_of_year,
            'Month': month,
            'Year': year
        }])

        input_scaled = scaler.transform(user_input)
        predicted_aqi = model.predict(input_scaled)[0]
        level, color, suggestion = aqi_category(predicted_aqi)

        return render_template(
            "result.html",
            date=date_str,
            holidays_count=holidays_count,
            days=days,
            pm25=pm25,
            pm10=pm10,
            no2=no2,
            so2=so2,
            co=co,
            ozone=ozone,
            aqi=round(predicted_aqi, 2),
            level=level,
            color=color,
            suggestion=suggestion
        )

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
