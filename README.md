# 🎓 Dropout Prediction and Prevention System

## 📌 Overview

The **Dropout Prediction and Prevention System** is an AI-powered web application designed to identify students at risk of dropping out and provide actionable insights to improve their academic journey.

This system not only predicts dropout risk using Machine Learning but also offers **personalized guidance, motivational support, and scholarship recommendations** to ensure student retention and success.

---

## 🚀 Key Features

* 🔍 **Dropout Risk Prediction**

  * Uses Machine Learning to classify students into:

    * 🟢 Low Risk
    * 🟡 Medium Risk
    * 🔴 High Risk

* 📊 **Interactive Dashboard**

  * Clean and modern UI with real-time updates
  * Visual insights using charts and metrics

* ⚡ **Dynamic Input System**

  * Live feedback based on student data
  * Immediate warnings for risk factors

* 🎓 **Scholarship Recommendation System**

  * Suggests scholarships based on:

    * Academic performance
    * Family income
    * Attendance

* 🧠 **Explainable AI**

  * Identifies key reasons behind dropout risk

* 💡 **Personalized Guidance**

  * Improvement strategies for medium/high-risk students
  * Motivation and growth suggestions for low-risk students

* 🎨 **Modern UI/UX**

  * Gradient background
  * Glassmorphism cards
  * Smooth hover animations

---

## 🛠️ Tech Stack

* **Frontend:** Streamlit
* **Backend:** Python
* **Machine Learning:** Scikit-learn
* **Data Processing:** Pandas, NumPy
* **Visualization:** Streamlit Charts

---

## 📁 Project Structure

```
edu_skills/
│
├── app/
│   └── app.py              # Streamlit UI
│
├── src/
│   ├── train_model.py      # Model training script
│   └── predict.py          # Prediction logic
│
├── models/
│   └── dropout_model.pkl   # Trained ML model
│
├── data/
│   └── student_data.csv    # Dataset
│
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/dropout-prediction-system.git
cd dropout-prediction-system
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Train the model

```bash
cd src
python train_model.py
```

### 4️⃣ Run the application

```bash
cd ..
python -m streamlit run app/app.py
```

---

## 📊 How It Works

1. User inputs student details:

   * Age
   * Gender
   * Attendance
   * Marks
   * Family Income
   * Parent Education
   * Distance to School

2. The ML model predicts dropout probability.

3. System provides:

   * Risk classification
   * Visual insights
   * Personalized recommendations
   * Scholarship opportunities

---

## 🎯 Use Cases

* Schools & Colleges
* Government Education Programs
* NGOs working in education
* Rural education support systems

---

## 🌍 Impact

This system aims to:

* Reduce student dropout rates
* Support underprivileged students
* Promote equal access to education
* Enable data-driven decision making

---

## 🔮 Future Enhancements

* 🔐 User Authentication System
* 🗄️ Student Database Integration
* 📄 Downloadable Reports (PDF)
* 🤖 AI Chatbot for Student Support
* 🌐 Deployment on Cloud

---

## 👨‍💻 Author

**Sudarsan Kothuri**
AI/ML & Frontend Developer

---

## 📌 Conclusion

This project goes beyond prediction by focusing on **prevention, motivation, and empowerment**, making it a complete solution for tackling student dropout challenges.

---

