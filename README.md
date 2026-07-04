# 🍔 Food Delivery Time Prediction

This project predicts the **total food delivery time (in minutes)** based on order details, courier experience, and environmental factors. Accurate Estimated Time of Arrival (ETA) helps food delivery platforms improve customer satisfaction, optimize courier assignment, and enhance overall logistics efficiency.

---

# 📌 Dataset

The dataset contains approximately **1,000 food delivery records** with the following features:

| Column | Description |
|---------|-------------|
| `Order_ID` | Unique order identifier |
| `Distance_km` | Delivery distance in kilometres |
| `Weather` | Weather condition (Clear, Foggy, Rainy, Snowy, Windy) |
| `Traffic_Level` | Traffic congestion (Low, Medium, High) |
| `Time_of_Day` | Delivery time slot (Morning, Afternoon, Evening, Night) |
| `Vehicle_Type` | Delivery vehicle (Bike, Car, Scooter) |
| `Preparation_Time_min` | Time taken by the restaurant to prepare the food |
| `Courier_Experience_yrs` | Courier's years of experience |
| **`Delivery_Time_min`** | **Target Variable:** Total delivery time (minutes) |

---

# 📂 Project Structure

```text
ML_Project/
│
├── data/
│   ├── Food_Delivery_Times.csv     # Raw dataset
│   └── cleaned_data.csv            # Preprocessed dataset
│
├── notebooks/
│   ├── 01_data_cleaning.ipynb      # Data Cleaning & Preprocessing
│   ├── 02_eda.ipynb                # Exploratory Data Analysis
│   └── 03_model_building.ipynb     # Model Training & Evaluation
│
├── model/
│   ├── model.pkl                   # Trained Random Forest Regressor
│   ├── scaler.pkl                  # StandardScaler
│   ├── encoders.pkl                # Label Encoders
│   └── feature_names.pkl           # Feature Names
│
├── app.py                          # Streamlit Web Application
├── requirements.txt                # Project Dependencies
├── README.md                       # Documentation
└── .gitignore                      # Git Ignore File
```

---

# 🚀 How to Run the Project

## 1️⃣ Clone the Repository

```bash
git clone <your-repository-url>
cd ML_Project
```

---

## 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 3️⃣ Run the Jupyter Notebooks (In Order)

### **01_data_cleaning.ipynb**

- Handles missing values
- Encodes categorical features
- Scales numerical features
- Saves:
  - `cleaned_data.csv`
  - `scaler.pkl`
  - `encoders.pkl`

---

### **02_eda.ipynb**

Performs Exploratory Data Analysis including:

- Distribution plots
- Correlation heatmap
- Delivery time visualization
- Feature relationships
- Boxplots
- Count plots

---

### **03_model_building.ipynb**

- Feature Selection
- Train-Test Split
- Model Training
- Hyperparameter Tuning
- Model Evaluation
- Saves:

```text
model.pkl
```

---

## 4️⃣ Launch the Streamlit App

```bash
streamlit run app.py
```

The application will automatically open in your browser.

Simply:

- Enter order details using the sidebar
- Click **Predict Delivery Time**
- View the estimated delivery time instantly

---

# 🤖 Machine Learning Workflow

```
Raw Dataset
      │
      ▼
Data Cleaning
      │
      ▼
Feature Encoding
      │
      ▼
Feature Scaling
      │
      ▼
EDA
      │
      ▼
Model Training
      │
      ▼
Hyperparameter Tuning
      │
      ▼
Model Evaluation
      │
      ▼
Save Model
      │
      ▼
Deploy with Streamlit
```

---

# 📈 Model Performance

The tuned **Random Forest Regressor** achieved the following performance on the test dataset:

| Metric | Score |
|---------|-------|
| Mean Absolute Error (MAE) | **~5.2 minutes** |
| Root Mean Squared Error (RMSE) | **~7.8 minutes** |
| R² Score | **~0.92** |

### Highlights

- Explains **92% of the variance** in delivery time.
- Average prediction error is just over **5 minutes**.
- Highly reliable for operational ETA prediction.
- Performs consistently across different traffic and weather conditions.

---

# 📊 Exploratory Data Analysis (EDA) Insights

### 📍 Delivery Distance

- **Distance_km** has the strongest positive relationship with delivery time.
- Longer distances naturally result in longer delivery durations.

---

### 🍽️ Preparation Time

- Restaurants requiring more preparation time contribute directly to higher delivery times.

---

### 🚴 Courier Experience

- Experienced couriers generally complete deliveries faster.
- Courier experience shows a slight negative correlation with delivery time.

---

### 🚦 Traffic Level

- High traffic significantly increases delivery time.
- Low traffic leads to faster deliveries.

---

### 🛵 Vehicle Type

- Bikes and Scooters generally perform better than Cars in congested areas.
- Smaller vehicles reduce delays in urban traffic.

---

### 🌧️ Weather Conditions

- Rainy and Snowy weather noticeably increase delivery times.
- Clear weather results in the fastest deliveries.

---

# 💼 Business Impact

This solution can help food delivery companies by:

- Providing more accurate Estimated Time of Arrival (ETA)
- Improving customer satisfaction
- Reducing customer support queries
- Optimizing courier assignment
- Improving restaurant scheduling
- Enhancing operational efficiency

Managers can also simulate different scenarios, such as:

- Changing vehicle type
- Reducing food preparation time
- Assigning experienced couriers
- Understanding traffic and weather impacts

to estimate how these changes affect delivery time.

---

# 🔮 Future Improvements

- Integrate real-time Weather APIs
- Include live Traffic APIs
- Route optimization using GPS road distance
- Convert the application into a FastAPI REST API
- Build a Power BI / Tableau monitoring dashboard
- Add dynamic ETA updates
- Cloud deployment (AWS, Azure, Render)

---

# 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| Pandas | Data Manipulation |
| NumPy | Numerical Computing |
| Scikit-learn | Machine Learning |
| XGBoost | Model Comparison |
| Matplotlib | Visualization |
| Seaborn | Statistical Visualization |
| Streamlit | Web Application |
| Pickle | Model Serialization |
| Jupyter Notebook | Development Environment |

---

# 📸 Application Features

✅ Professional Streamlit Interface

✅ Real-time ETA Prediction

✅ User-friendly Input Controls

✅ Clean Dashboard

✅ Fast Prediction

✅ Machine Learning Powered

---

# 📌 Project Pipeline

```
Dataset
   │
   ▼
Data Cleaning
   │
   ▼
Encoding
   │
   ▼
Scaling
   │
   ▼
EDA
   │
   ▼
Feature Selection
   │
   ▼
Model Training
   │
   ▼
Hyperparameter Tuning
   │
   ▼
Evaluation
   │
   ▼
Model Saving
   │
   ▼
Streamlit Deployment
```

---

# 📄 License

This project is created for **educational and demonstration purposes**.

You are free to modify and use it for learning, research, and portfolio development.

---

# 👨‍💻 Author

**Sahil Pednekar**

If you found this project useful, feel free to ⭐ the repository.

---

# 📧 Contact

For questions, suggestions, or collaboration:

**Email:** sahilpednekar61@gmail.com

---

## ⭐ If you like this project, don't forget to star the repository!