# 🚀 Real-Time Log Processing Pipeline

A real-time, scalable log processing pipeline built using **Apache Kafka**, **Spark Structured Streaming**, **AWS S3**, **Amazon Redshift**, and **Grafana**.  
The system ingests logs from multiple services, processes them with sub-second latency, stores raw and aggregated data, and visualizes metrics in real time.

---

## 📌 Project Overview

Modern applications generate massive volumes of logs that need real-time monitoring and analytics.  
This project demonstrates how to build a **production-style streaming pipeline** to:

- Ingest logs in real time
- Perform filtering, aggregation, and alerting
- Store raw logs efficiently
- Enable analytics and visualization

---

## 🏗️ Architecture

**Flow:**


**Key Characteristics:**
- Low-latency streaming (sub-second)
- Fault-tolerant and scalable
- Cloud-ready architecture

---

## 🧰 Tech Stack

| Layer | Technology |
|-----|-----------|
| Log Ingestion | Apache Kafka |
| Stream Processing | Spark Structured Streaming |
| Raw Storage | Amazon S3 (Parquet, partitioned) |
| Analytics | Amazon Redshift |
| Visualization | Grafana |
| Language | Python |
| Deployment | Docker, AWS |

---

---

## ▶️ How to Run the Project

### 1️⃣ Start Kafka (Docker)
```bash
cd docker
docker-compose up -d

## 📁 Project Structure

