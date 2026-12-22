# End-to-End ML Cloud Deployment using AWS SageMaker

An end-to-end Machine Learning deployment project that demonstrates how to train an Iris flower classification model, containerize it using Docker, and deploy it on Amazon SageMaker using AWS Elastic Container Registry (ECR).

## Project Overview

This project focuses on deploying a trained Machine Learning model as a cloud-based inference service.

The Iris dataset is used to build a classification model that predicts the flower species based on its measurements.

The project covers the complete deployment workflow, from model training and API development to Docker containerization and cloud deployment.

## Technologies Used

- **Python** – Programming language
- **Scikit-learn** – Machine Learning model training
- **Pandas** – Data processing
- **Joblib** – Model serialization
- **FastAPI** – API development and model serving
- **Docker** – Containerization
- **AWS ECR** – Docker image storage and management
- **Amazon SageMaker** – Cloud-based model deployment
- **AWS CLI** – AWS resource management

## Project Structure

```text
end-to-end-ml-cloud-deployment/
│
├── train_model.py
├── main.py
├── main_local.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── payload.json
├── out.json
│
├── model/
│   └── iris_model.joblib
│
├── model.tar.gz
│
└── README.md
```

## Project Workflow

1. **Model Training:** Train an Iris classification model using Scikit-learn.
2. **Model Serialization:** Save the trained model using Joblib.
3. **API Development:** Develop an inference application using FastAPI.
4. **Local Testing:** Test model predictions locally.
5. **Dockerization:** Create a Docker image containing the application and its dependencies.
6. **AWS ECR:** Build and push the Docker image to Amazon Elastic Container Registry.
7. **Amazon SageMaker:** Configure and deploy the model using a SageMaker endpoint.
8. **Model Inference:** Send prediction requests to the deployed endpoint and retrieve results.

## Model Information

The project uses the Iris dataset, which contains measurements of three Iris flower species.

**Input Features:**
- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

**Prediction Output:**

The model predicts the Iris flower species based on the input measurements.

## Running the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/Farzanayasmin22/end-to-end-ml-cloud-deployment.git
```

### 2. Navigate to the project directory

```bash
cd end-to-end-ml-cloud-deployment
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Train the model

```bash
python train_model.py
```

## Docker Deployment

### 1. Build the Docker image

```bash
docker build -t iris-model .
```

### 2. Run the Docker container

```bash
docker run -p 8080:8080 iris-model
```

The container listens on port **8080**, following the Amazon SageMaker custom inference container requirements.

## AWS Deployment

The trained model application is containerized using Docker and deployed through AWS services.

### Amazon ECR

- Create an ECR repository.
- Authenticate Docker with AWS ECR.
- Build and tag the Docker image.
- Push the Docker image to the ECR repository.

### Amazon SageMaker

- Configure the SageMaker model using the container image.
- Create a SageMaker endpoint configuration.
- Deploy the model endpoint.
- Send inference requests to the deployed endpoint.

## SageMaker Inference Endpoints

The custom inference container implements two important endpoints:

- **/ping** – Handles health checks to verify whether the container is ready to serve predictions.
- **/invocations** – Receives inference requests and returns model predictions.

## API Testing

The deployed SageMaker endpoint can be tested using the AWS CLI.

Example:

```powershell
aws sagemaker-runtime invoke-endpoint `
    --endpoint-name YOUR_ENDPOINT_NAME `
    --content-type application/json `
    --body fileb://payload.json `
    out.json `
    --region YOUR_AWS_REGION
```

The prediction response is saved in `out.json`.

## Key Learning Outcomes

- Training and saving Machine Learning models.
- Building inference APIs using FastAPI.
- Containerizing ML applications using Docker.
- Building and managing Docker images with AWS ECR.
- Deploying custom ML inference containers using Amazon SageMaker.
- Understanding SageMaker health checks and inference endpoints.
- Testing deployed model endpoints using AWS CLI.
- Understanding the end-to-end Machine Learning deployment lifecycle.

## Author

**Farsana Yasmin**

Machine Learning Enthusiast | Aspiring Data Scientist

[LinkedIn](https://www.linkedin.com/in/farsana-yasmin/) | [GitHub](https://github.com/Farzanayasmin22)

---

*This project was developed as part of my continuous learning journey in Machine Learning, Cloud Computing, and MLOps.*
