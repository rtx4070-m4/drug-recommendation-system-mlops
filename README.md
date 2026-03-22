# 💊 Drug Recommendation System (FAANG-Level MLOps Project)

> 🚀 Production-grade, scalable drug recommendation system using **Matrix Factorization + Deep Learning**, deployed with **Kubernetes (EKS)** and powered by **real-time streaming + MLOps architecture**

---

## 📌 Overview

This project implements a **personalized drug recommendation system** inspired by Netflix-style recommendation engines, tailored for healthcare use cases.

It combines:

* 🧠 **Collaborative Filtering (ALS / Matrix Factorization)**
* 🤖 **Hybrid Deep Learning Models**
* ⚡ **Real-Time Streaming (Kafka)**
* ☁️ **Cloud Deployment (AWS + Kubernetes)**
* ⚙️ **MLOps Pipeline + Scalable Microservices**

---

## 🧱 System Architecture

```
Frontend (React + S3 + CloudFront)
            │
            ▼
     API Gateway / Load Balancer
            │
            ▼
   FastAPI Backend (EKS Pods)
            │
   ┌────────┼────────┐
   ▼        ▼        ▼
Redis     Kafka    Model Server
(Cache)  (Streaming) (ML Inference)
   │
   ▼
PostgreSQL (RDS)
```

---

## 🧠 Core Features

### 🔹 Recommendation Engine

* Matrix Factorization (ALS)
* Latent factor embeddings
* Top-N personalized recommendations

### 🔹 Hybrid ML Model

* Deep learning embeddings (PyTorch)
* Combines user + drug features

### 🔹 Real-Time System

* Kafka-based event streaming
* Continuous learning pipeline

### 🔹 Low Latency

* Redis caching for fast inference

### 🔹 Explainability

* Human-readable recommendation reasoning

---

## 📊 ML Techniques Used

* Matrix Factorization (ALS)
* Embedding-based Deep Learning
* Feature Engineering (EHR simulation)
* Evaluation Metrics:

  * RMSE
  * Precision@K
  * Recall@K

---

## ⚙️ Tech Stack

| Layer      | Technology                  |
| ---------- | --------------------------- |
| ML Engine  | Python, NumPy, PyTorch      |
| Backend    | FastAPI                     |
| Frontend   | React.js                    |
| Database   | PostgreSQL (RDS)            |
| Cache      | Redis                       |
| Streaming  | Kafka                       |
| Deployment | Docker + Kubernetes (EKS)   |
| Cloud      | AWS (S3, ECR, ECS/EKS, RDS) |

---

## 🚀 Getting Started (Local Setup)

### 1️⃣ Clone Repository

```bash
git clone https://github.com/rtx4070-m4/drug-recommendation-system-mlops.git
cd drug-recommendation-system-mlops
```

### 2️⃣ Train Model

```bash
cd ml
python train.py
```

### 3️⃣ Run Backend

```bash
uvicorn backend.app:app --reload
```

### 4️⃣ Run Frontend

```bash
cd frontend
npm install
npm start
```

---

## ☸️ Kubernetes Deployment

```bash
kubectl apply -f k8s/
```

---

## 📦 Docker Deployment

```bash
docker-compose up --build
```

---

## 🔁 CI/CD Pipeline

* GitHub Actions for automated build & testing
* Docker image push to AWS ECR
* Deployment to EKS

---

## 📈 Advanced Features

* ✅ Cold-start problem handling
* ✅ A/B testing simulation
* ✅ Bias & fairness analysis
* ✅ Feature store design
* ✅ Scalable microservices

---

## 🧠 System Design Highlights (Interview Ready)

* Designed a **distributed recommendation system**
* Implemented **low-latency inference using Redis**
* Built **event-driven architecture using Kafka**
* Deployed using **Kubernetes with autoscaling**
* Ensured **scalability, reliability, and modularity**

---

## 📄 Research Contribution

This project demonstrates how hybrid recommendation systems can improve personalized healthcare decisions using:

* Latent factor modeling
* Neural embeddings
* Real-time feedback loops

---

## 💼 Resume Impact

> Built a scalable drug recommendation system using ALS and deep learning, deployed on Kubernetes (EKS) with real-time Kafka streaming and Redis caching, enabling low-latency personalized recommendations.

---

## 🏆 Key Highlights

* 🚀 FAANG-level system design
* ☁️ Cloud-native architecture
* ⚡ Real-time ML system
* 🧠 Strong ML + Backend integration

---

## 👨‍💻 Author

**Tanuj Chaudhary**

---

## ⭐ If you like this project

Give it a ⭐ on GitHub and feel free to contribute!

---
