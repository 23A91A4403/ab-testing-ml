# A/B Testing Framework for Machine Learning Models

## Overview

This project implements a production-style A/B testing framework to compare the performance of two machine learning model variants using live request traffic. The system routes incoming prediction requests to different model variants, logs all experiment data, performs statistical analysis, and presents results through an interactive dashboard.

The goal of this project is to demonstrate how machine learning models can be evaluated in a realistic, production-like environment using data-driven decision making.

---

## Key Features

* FastAPI-based REST prediction service
* Two pre-trained model variants (Model A and Model B)
* 50/50 traffic splitting between models
* SQLite database for persistent logging
* Statistical analysis using a t-test
* Interactive Streamlit dashboard
* Docker containerization with Docker Compose
* Automated unit tests using Pytest

---

## Technology Stack

* **Language:** Python
* **API Framework:** FastAPI
* **Machine Learning:** Scikit-learn
* **Database:** SQLite
* **Analysis:** Pandas, SciPy
* **Dashboard:** Streamlit
* **Containerization:** Docker, Docker Compose
* **Testing:** Pytest

---

## How the System Works

1. A user sends a request to the prediction API.
2. The system randomly routes the request to either Model A or Model B.
3. The selected model generates a prediction.
4. The system logs:

   * Request ID
   * Timestamp
   * Model variant
   * Input features
   * Prediction
   * Latency
5. The analysis script reads the logged data and compares model performance.
6. A statistical test determines whether the performance difference is significant.
7. Results are displayed in a dashboard.

---

## Running the Project

### Step 1: Build and start the services

Run the following command in the project root:

```
docker-compose up --build
```

---

### Step 2: Send prediction requests

Open your browser and go to:

```
http://localhost:8000/docs
```

Use the `/predict` endpoint and send multiple requests to generate experiment data.

---

### Step 3: Run the analysis

After generating enough requests, run:

```
python analysis/run_analysis.py
```

This will compute metrics and statistical significance.

---

### Step 4: Launch the dashboard

Start the Streamlit dashboard:

```
streamlit run analysis/dashboard.py
```

Open in browser:

```
http://localhost:8501
```

---

## Running Automated Tests

To verify the API functionality, run:

```
pytest
```

You should see:

```
1 passed
```

---

## submission.yml Commands

The project includes a `submission.yml` file with the following stages:

* **setup:** Builds Docker images
* **deploy:** Starts the services
* **test:** Runs automated tests
* **analyze:** Runs analysis script

---

## Expected Outcome

After running the system:

* Requests are split between Model A and Model B
* Data is logged to the database
* Analysis compares both models
* Dashboard shows performance and statistical results

---


