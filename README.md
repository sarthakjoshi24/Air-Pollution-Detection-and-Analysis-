# 🌫️ **AirSafe – Air Pollution Detection & AQI Health Advisory System**

**AirSafe** is a Machine Learning–powered web application that predicts **Air Quality Index (AQI)** using pollutant values and provides **health recommendations** based on AQI ranges.
The project includes:

* A **Random Forest Regressor** ML model
* A **Flask backend API**
* A **clean HTML/CSS/JS frontend**
* AQI health precautions, charts, and interactive UI

## 🔥 **Features**

### 🧠 Machine Learning (Backend)

* Predicts AQI using:

  * PM2.5
  * PM10
  * NO₂
  * SO₂
  * CO
  * Ozone
* Uses **Random Forest Regressor**
* Data normalized using **StandardScaler**
* Pretrained model stored as `.pkl` files

---

### 🌐 Frontend (HTML/CSS/JavaScript)

* Modern, visually enhanced UI
* Air pollutant input form
* Dynamic AQI result page
* Health precautions based on AQI ranges
* Interactive example values
* Responsive design
* Chart.js graphs (optional)

---

### 🚀 API Integration

* Frontend communicates with backend through:

```http
POST /predict
Content-Type: application/json
```

Example request:

```json
{
  "pm25": 85,
  "pm10": 120,
  "no2": 30,
  "so2": 10,
  "co": 0.7,
  "ozone": 40
}
```

Example response:

```json
{
  "aqi": 126.4
}
```

---

## 📁 **Folder Structure**

```
AirSafe/
│
├── backend/
│   ├── api.py                # Flask API server
│   ├── rf_aqi_model.pkl      # Trained ML model
│   ├── scaler.pkl            # StandardScaler object
│   └── requirements.txt
│
├── frontend/
│   ├── front.html
│   ├── air-detection.html
│   ├── result.html
│   ├── health-tips.html
│   ├── aqi-info.html
│   ├── contact.html
│   └── assets/
│       └── images, css, js...
│
├── data/
│   └── data.csv              # Training data
│
└── README.md
```

---

## ⚙️ **How It Works**

### 1️⃣ **Model Training**

* Dataset is preprocessed
* Categorical → numerical conversion
* Features scaled using **StandardScaler**
* Random Forest model trained
* Model & scaler saved as `.pkl`

### 2️⃣ **Backend Prediction Flow**

```
User Input → Frontend → POST Request → Flask Model → AQI Prediction → Frontend Display
```

### 3️⃣ **Frontend**

* Takes user input
* Sends JSON to Flask
* Displays AQI, category, and health tips

## 🧰 **Tech Stack**

### ⭐ Machine Learning

* Python
* Scikit-learn
* Pandas
* NumPy

### ⭐ Backend

* Flask
* Flask-CORS

### ⭐ Frontend

* HTML
* CSS
* JavaScript
* Chart.js



## 🌈 **AQI Categories and Meaning**

| AQI Range | Status                         | Meaning                             |
| --------- | ------------------------------ | ----------------------------------- |
| 0–50      | Good                           | Air quality is clean                |
| 51–100    | Moderate                       | Acceptable; minor risk              |
| 101–150   | Unhealthy for Sensitive Groups | Kids, elderly should avoid exertion |
| 151–200   | Unhealthy                      | Everyone may experience symptoms    |
| 201–300   | Very Unhealthy                 | Health warnings issued              |
| 301+      | Hazardous                      | Emergency conditions                |


## 🩺 **Health Tips (Auto-generated)**

Example:

**AQI 175 → Unhealthy**

* Reduce outdoor activities
* Wear an N95 mask
* Use indoor air purifiers

## 🖼️ **Screenshots (Add Your Images)**

<img width="1920" height="1080" alt="Screenshot 2025-12-07 201334" src="https://github.com/user-attachments/assets/180e8c87-7758-4ee2-bc2d-a131427cdea7" />
<img width="1920" height="1080" alt="Screenshot 2025-12-07 201545" src="https://github.com/user-attachments/assets/b2b5da53-bfd4-4997-99a7-35204ce4ab8c" />
<img width="1920" height="1080" alt="Screenshot 2025-12-07 201624" src="https://github.com/user-attachments/assets/ea33a73b-2e04-4055-b694-b5845dc43649" />


## 📝 **License**

This project is open-source and free to use.

---



