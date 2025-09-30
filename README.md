# Stripe – AI Data Architecture (Demo)

Ce repo illustre un projet de conception et déploiement d’architecture de données pour l’IA, basé sur le **cas Stripe** (BOC2).

Objectifs :
- Intégrer OLTP (PostgreSQL simulé), OLAP (Snowflake simulé avec dbt), et NoSQL (MongoDB simulé).
- Construire un pipeline ETL/ELT orchestré par **Airflow** et **dbt**.
- Entraîner et déployer un modèle de fraude avec **MLflow** + **FastAPI**.
- Fournir une API temps réel retournant un `fraud_score` et une décision métier.

---

## 🏗️ Architecture

- **OLTP** : PostgreSQL (simulé par CSV dans Airflow).  
- **OLAP** : Snowflake (simulé par dbt local).  
- **NoSQL** : MongoDB (simulé, stockage des features et scores).  
- **Orchestration** : Airflow + dbt.  
- **ML** : MLflow (tracking & modèle) + FastAPI (API scoring).  

---

## 🚀 Installation

```bash
cd infra
docker-compose up -d
