# NLP-Based Transaction Categorization & Information Extraction System

## 📌 Project Title
**NLP-Based Transaction Categorization and Information Extraction System**

---

## 👥 Group Members
| Roll Number |
|------------|
| 22K-4021 |
| 22K-4126 |
| 22K-8710 |

---

## 📖 Project Overview
This project is an **NLP-driven financial transaction analysis system** designed to automatically process unstructured transaction narrations (such as bank SMS alerts or payment descriptions) and extract meaningful information.

The system performs:
- **Transaction classification** (e.g., Food, Shopping, Travel)
- **Vendor detection**
- **Amount extraction**
- **City detection**
- **Branch detection**
- **Payment method identification** (POS, IBFT, Raast, ATM, Wallet)
- **Sender and receiver account detection**

A **FastAPI backend** handles NLP processing and machine learning inference, while a **simple HTML/CSS/JavaScript frontend** allows users to input transaction text and view results instantly.

---

## 🎯 Objectives
- Apply NLP techniques to real-world financial text
- Build a machine learning–based transaction classifier
- Extract key entities using rule-based methods
- Provide a REST API for transaction analysis
- Develop a simple frontend for testing and demonstration

---

## 🧠 Key Features
- Text preprocessing (cleaning, normalization)
- TF-IDF based feature extraction
- Supervised ML classification
- Regex-based entity extraction
- FastAPI REST API
- Lightweight frontend interface
- Modular and scalable architecture

---

## 🗂️ Project Structure
```

NLP-based-transaction/
│
├── app/
│   ├── **init**.py
│   ├── preprocess.py          # Text cleaning & normalization
│   ├── rules.py               # Rule-based entity extraction
│   ├── predict_pipeline.py    # Model inference logic
│   ├── train_classifier.py    # Model training script
│   ├── data_gen.py             # Synthetic data generation
│   └── serve_api.py            # FastAPI backend server
│
├── frontend/
│   ├── index.html              # Frontend UI
│   ├── app.js                  # Frontend logic
│   └── style.css               # Styling
│
├── dataset.csv                 # Training dataset
├── synthetic_narrations.csv    # Generated transaction text
├── model.pkl                   # Trained ML model
├── vectorizer.pkl              # TF-IDF vectorizer
├── requirements.txt            # Dependencies
└── README.md

````

---

## ⚙️ Technologies Used
- **Python 3**
- **FastAPI**
- **Scikit-learn**
- **Regex**
- **HTML, CSS, JavaScript**
- **Uvicorn**

---

## 🧪 Methodology

### 1️⃣ Data Preprocessing
- Convert text to lowercase
- Remove unnecessary symbols
- Normalize transaction narrations

### 2️⃣ Feature Extraction
- TF-IDF vectorization for text features

### 3️⃣ Machine Learning Model
- Supervised classification model trained on transaction data
- Predicts transaction category and vendor

### 4️⃣ Rule-Based Extraction
Regex-based rules are used to extract:
- Amount
- Date
- City
- Branch
- Payment method
- Sender and receiver accounts

### 5️⃣ API Layer
FastAPI exposes the model and extraction logic via REST endpoints.

### 6️⃣ Frontend
A simple web interface allows users to input transaction text and view structured output.

---

## 🚀 How to Run the Project

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt
````

---

### 2️⃣ Run Backend Server

From the **project root directory**:

```bash
python -m app.serve_api
```

The backend will start at:

```
http://127.0.0.1:8000
```

---

### 3️⃣ Run Frontend

Open the following file directly in a browser:

```
frontend/index.html
```

---

## 🔁 API Usage

### Endpoint

**POST** `/predict`

### Request Body

```json
{
  "text": "KFC Branch Karachi 1200 PKR paid via POS"
}
```

### Sample Response

```json
{
  "clean_text": "kfc branch karachi 1200 pkr paid via pos",
  "vendor": "KFC",
  "category": "Food",
  "amount": "1200",
  "city": "karachi",
  "branch": "Branch Karachi",
  "payment_method": "POS",
  "account_from": null,
  "account_to": null
}
```

---

## 🧾 Example Inputs

* `KFC Branch Karachi 1200 PKR`
* `ATM withdrawal 5000 PKR Lahore`
* `IBFT transfer to Ali from HBL account`

---

## ⚠️ Limitations

* Rule-based extraction may fail on unseen text formats
* Limited predefined city and vendor lists
* Accuracy depends on training data quality

---

## 🔮 Future Enhancements

* Deep learning models (LSTM / Transformers)
* Database integration
* User authentication
* Dashboard and analytics
* Multi-language transaction support

---

## 📜 License

This project is developed **strictly for academic purposes**.

---

## 🙏 Acknowledgements

* FastAPI Documentation
* Scikit-learn Documentation
* NLP research resources

```


