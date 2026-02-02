# 🏠 Flat Price Prediction System

An end-to-end **machine learning system** for predicting flat prices using structured housing data.  
This project includes **feature engineering, CatBoost regression modeling, a FastAPI backend, a Streamlit UI**, and **Docker-based deployment**.

---

## 🚀 Features

- Advanced **feature engineering** (ratios, age, flags, log transforms)
- **CatBoost Regressor** with strong Kaggle leaderboard performance
- **FastAPI** backend for inference
- **Streamlit** UI for interactive predictions
- **Docker & Docker Compose** for reproducible deployment
- Fully consistent pipeline from training → inference → production

---

## 🐍 Python Version Requirement (STRICT)

⚠️ **Python 3.13.5 is mandatory**

All components **must use the same Python version** to avoid:
- Model deserialization errors (`joblib`)
- Binary incompatibilities (CatBoost / NumPy / SciPy)
- Runtime failures in Docker or production

Applies to:
- Backend
- Frontend
- Notebooks
- Docker containers

---

## 🧠 Model Information

- **Algorithm:** CatBoost Regressor  
- **Target Variable:** `log1p(price)`  
- **Evaluation Metric:** RMSE (original price scale)

---

## 📁 Project Structure

```text
ci_flat_price_prediction/
|-- data/ <--- datasets for analysis and model train and test
├── src/
│   ├── controller.py
│   ├── ui.py
│   ├── entity.py
│   ├── utils.py
│   └── models/
│       ├── catboost_pipeline.pkl
│       └── final_features.pkl
├── requirements.txt
├── Dockerfile.backend
├── Dockerfile.frontend
├── docker-compose.yml
└── README.md
```

---

## ⚙️ Local Run (Without Docker)

### Backend
```bash
uvicorn src.controller:app --host 0.0.0.0 --port 8001
```
### Frontend
```bash
streamlit run src/ui.py --server.port=8501 --server.address=localhost
```
---

## ⚙️ Local Run (with Docker)
### Docker Run
```bash
docker-compose up --build
```
### Backend
```bash
http://localhost:8001
```
### Frontend
```bash
http://localhost:8501
```
---

## API Example
### POST /predict
```json
{
  "kitchen_area": 12.5,
  "bath_area": 6.0,
  "other_area": 4.0,
  "extra_area": 2.0,
  "ceil_height": 2.8,
  "total_area": 65.0,
  "extra_area_count": 1,
  "year": 2010,
  "floor_max": 10,
  "floor": 4,
  "bath_count": 1,
  "rooms_count": 3,
  "gas": 1,
  "hot_water": 1,
  "central_heating": 1,
  "extra_area_type_name": 1,
  "district_name": "Moskovskij"
}
```
### Response
```json
{
  "predicted_price": 18234328.0
}
```