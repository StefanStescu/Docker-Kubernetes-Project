# Docker and Kubernetes Homework

This project demonstrates deploying a simple **Flask Hello World** application using **Docker** and **Kubernetes (via Rancher Desktop)**.

---

## 🚀 Project Structure

```
docker-homework/
│
├── app.py             # Flask Hello World app
├── requirements.txt   # Python dependencies
├── Dockerfile         # Docker image build instructions
├── deployment.yaml    # Kubernetes Deployment manifest
└── service.yaml       # Kubernetes Service manifest
```

---

## 🐳 Docker Setup

### 1. Build the Docker Image

```bash
docker build -t flask-hello-world .
```

### 2. Run the Container

```bash
docker run -d -p 5000:5000 flask-hello-world
```

### 3. Test in Browser

Visit: [http://localhost:5000](http://localhost:5000)  
Expected output:

```
Hello, World from Flask in Docker!
```

---

## ☸️ Kubernetes Setup (Rancher Desktop)

### 1. Apply the Deployment

```bash
kubectl apply -f deployment.yaml
```

### 2. Apply the Service

```bash
kubectl apply -f service.yaml
```

### 3. Verify Resources

```bash
kubectl get pods
kubectl get svc
```

### 4. Port Forward to Access App

```bash
kubectl port-forward svc/flask-service 8080:80
```

Now open [http://localhost:8080](http://localhost:8080).  
Expected output:

```
Hello, World from Flask in Docker!
```

---

## ✅ Homework Checklist

- [x] Installed Docker via Rancher Desktop
- [x] Wrote Flask Hello World app
- [x] Created Dockerfile and built image
- [x] Ran container and confirmed working
- [x] Wrote Kubernetes manifests (deployment + service)
- [x] Deployed to local Kubernetes cluster
- [x] Verified access via port-forward

---

## 📸 Suggested Screenshots for Submission

- `docker build` output
- Browser at `http://localhost:5000`
- `kubectl get pods` + `kubectl get svc` output
- Browser at `http://localhost:8080`

---

🎉 Congratulations! You have completed the Docker + Kubernetes homework successfully.
