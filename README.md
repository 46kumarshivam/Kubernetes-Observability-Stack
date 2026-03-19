## &#x20;Kubernetes Observability Stack


<img width="1536" height="1024" alt="cd4cc385-a657-4dc1-b8f5-cf2bcd67edf3" src="https://github.com/user-attachments/assets/f3b7ae35-00db-47ad-9ba9-4f1873571072" />

## &#x20;Overview

## Built a Kubernetes-based monitoring system using Prometheus and Grafana to collect, visualize, and monitor application and cluster metrics with real-time dashboards and alerting.



#### &#x20;Tech Stack

##### \- Kubernetes (Minikube / Kind)

##### \- Prometheus

##### \- Grafana

##### \- Helm

##### \- Docker



##### &#x20;Features

##### \- Metrics collection using Prometheus

##### \- Real-time visualization using Grafana dashboards

##### \- Kubernetes cluster monitoring

##### \- Application-level observability

##### \- Alerting support via Alertmanager



##### &#x20;Architecture

##### \- Application deployed on Kubernetes

##### \- Prometheus scrapes metrics from services

##### \- Grafana visualizes the metrics

##### \- Alertmanager handles alerts



##### &#x20;How to Run

##### 1\. Deploy Kubernetes cluster (Minikube/Kind)

##### 2\. Install monitoring stack using Helm

##### 3\. Deploy application manifests

##### 4\. Port-forward services:

##### &#x20;  - Grafana: `kubectl port-forward svc/monitoring-grafana 3000:80`

##### &#x20;  - Prometheus: `kubectl port-forward svc/monitoring-kube-prometheus-prometheus 9090`

##### 5\. Access:

##### &#x20;  - Grafana: http://localhost:3000

##### &#x20;  - Prometheus: http://localhost:9090



&#x20;Author

shivam kumar

