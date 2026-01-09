# Flask Docker Example

A simple Flask application running inside a Docker container. This app exposes three endpoints:  

- `/` → Returns `"Hello World!"`  
- `/health` → Returns `"OK"`  
- `/get_total` → Returns the sum of numbers from 1 to 100  

The project demonstrates how to containerize a Python Flask application using Docker.

---

## Table of Contents

1. [Prerequisites](#prerequisites)  
2. [Project Structure](#project-structure)  
3. [Build Docker Image](#build-docker-image)  
4. [Run Docker Container](#run-docker-container)  
5. [Access the Application](#access-the-application)  
6. [Endpoints](#endpoints)  
7. [Clean Up](#clean-up)  

---

## Prerequisites

Before you begin, make sure you have the following installed on your system:

- [Docker Desktop](https://www.docker.com/products/docker-desktop/)  
- Python 3 (optional, for local testing)  

---

## Project Structure

```plaintext
flask-docker-app/
│
├── Dockerfile
├── main.py
└── README.md

```


## Build Docker Image

 
## Open your terminal and navigate to the project directory:

```
cd flask-docker-app

```
## Build the Docker image using the following command:

```
docker build -t flask-app:latest .

```

### -t flask-app:latest → Tags the image with the name flask-app and tag latest

### . → Uses the current directory as the build context

### You should see output showing Ubuntu being pulled, Python installed, and Flask being set up.

```
Run Docker Container

```
Once the image is built, run a container from it:

```
docker run -d -p 8080:8080 --name flask-container flask-app:latest

```

## 3 -d → Runs the container in detached mode

### -p 8080:8080 → Maps port 8080 on your host to port 8080 in the container

### --name flask-container → Names the running container flask-container

### Check running containers:

```
docker ps

```

## Inside the container 
```
apt update && apt install -y curl  
pip3 install flask

```

Access the Application

Open a browser or use curl to access the app:

## Home page:
```
https://localhost:8080/
or curl localhost:8080/

```

## Health check:

```
https://localhost:8080/health
or curl localhost:8080/health

```
## Get total of numbers 1–100:

```
https://localhost:8080/get_total 
or curl localhost:8080/get_total 
  
```
## Endpoints

```text
Endpoint	Method	Description
/	GET	Returns "Hello World!"

/health	GET	Returns "OK" (health check endpoint)

/get_total	GET	Returns the sum of numbers 1–100
```
## Clean Up

### Stop and remove the container when done:

```
docker stop flask-container
docker rm flask-container
```

## Remove the Docker image if no longer needed:

```
docker rmi flask-app:latest

```
 