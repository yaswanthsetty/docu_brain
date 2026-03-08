# Kubernetes Manifests Documentation

## Overview

This directory contains Kubernetes manifests for deploying Docu-Brain on any Kubernetes cluster (EKS, GKE, AKS, on-prem).

## Architecture

```
┌─────────────────────────────────────────────┐
│           Kubernetes Cluster                │
│                                             │
│  ┌───────────────────────────────────────┐ │
│  │      docu-brain Namespace             │ │
│  │                                       │ │
│  │  ┌──────────────┐  ┌──────────────┐  │ │
│  │  │   Ingress    │  │   Service    │  │ │
│  │  │   (ALB)      │→ │   (Backend)  │  │ │
│  │  └──────────────┘  └──────────────┘  │ │
│  │          ↓                             │ │
│  │  ┌──────────────────────────────────┐ │ │
│  │  │  Backend Pods (2+ replicas)      │ │ │
│  │  │  - FastAPI                       │ │ │
│  │  │  - HPA enabled                   │ │ │
│  │  └──────────────────────────────────┘ │ │
│  │          ↓             ↓               │ │
│  │  ┌─────────────┐  ┌─────────────┐    │ │
│  │  │   Ollama    │  │   Qdrant    │    │ │
│  │  │   (GPU)     │  │  (Vector DB)│    │ │
│  │  │  +PVC 30Gi  │  │  +PVC 50Gi  │    │ │
│  │  └─────────────┘  └─────────────┘    │ │
│  └───────────────────────────────────────┘ │
└─────────────────────────────────────────────┘
```

## Components

| File | Description |
|------|-------------|
| `namespace.yaml` | Creates docu-brain namespace |
| `configmap.yaml` | Non-sensitive configuration |
| `secrets.yaml` | Sensitive credentials (template) |
| `pvc.yaml` | Persistent volumes for Qdrant & Ollama |
| `qdrant-deployment.yaml` | Vector database deployment |
| `ollama-deployment.yaml` | LLM service with GPU support |
| `backend-deployment.yaml` | FastAPI backend with HPA |
| `ingress.yaml` | External access configuration |

## Deployment

### Prerequisites

1. **Kubernetes cluster** (v1.24+)
2. **kubectl** configured
3. **Ingress controller** (AWS LB Controller or nginx)
4. **Metrics server** (for HPA)
5. **GPU nodes** (optional, for Ollama)

### Quick Start

```bash
# 1. Apply in order
kubectl apply -f namespace.yaml
kubectl apply -f configmap.yaml
kubectl apply -f secrets.yaml
kubectl apply -f pvc.yaml

# 2. Deploy services
kubectl apply -f qdrant-deployment.yaml
kubectl apply -f ollama-deployment.yaml
kubectl apply -f backend-deployment.yaml

# 3. Expose via ingress
kubectl apply -f ingress.yaml

# 4. Verify deployment
kubectl get pods -n docu-brain
kubectl get svc -n docu-brain
kubectl get ingress -n docu-brain
```

### Step-by-Step Deployment

#### 1. Create Namespace

```bash
kubectl apply -f namespace.yaml
```

#### 2. Configure Settings

Update image in `backend-deployment.yaml`:
```yaml
image: ghcr.io/your-username/docu-brain:v1.0.0
```

Update domain in `ingress.yaml`:
```yaml
host: api.docu-brain.example.com
```

#### 3. Create Secrets

```bash
# Create secrets from literals
kubectl create secret generic docu-brain-secrets \
  --from-literal=api-key=your-secret-key \
  --namespace=docu-brain

# Or apply the template
kubectl apply -f secrets.yaml
```

#### 4. Create Persistent Volumes

```bash
kubectl apply -f pvc.yaml

# Verify PVCs are bound
kubectl get pvc -n docu-brain
```

#### 5. Deploy Database & LLM

```bash
# Deploy Qdrant
kubectl apply -f qdrant-deployment.yaml

# Wait for Qdrant to be ready
kubectl wait --for=condition=ready pod -l component=qdrant -n docu-brain --timeout=180s

# Deploy Ollama
kubectl apply -f ollama-deployment.yaml

# Monitor Ollama startup (models download takes time)
kubectl logs -f -n docu-brain -l component=ollama -c model-downloader
```

#### 6. Deploy Backend

```bash
kubectl apply -f backend-deployment.yaml

# Check deployment status
kubectl get deployment docu-brain-backend -n docu-brain
kubectl get hpa -n docu-brain
```

#### 7. Expose via Ingress

```bash
# Apply ingress
kubectl apply -f ingress.yaml

# Get ingress address
kubectl get ingress docu-brain-ingress -n docu-brain
```

## Configuration

### Resource Requests/Limits

| Component | CPU Request | Memory Request | CPU Limit | Memory Limit |
|-----------|-------------|----------------|-----------|--------------|
| Backend | 500m | 512Mi | 1000m | 1Gi |
| Ollama | 2000m | 4Gi | 4000m | 8Gi |
| Qdrant | 500m | 512Mi | 2000m | 2Gi |

### Storage

| Component | Size | Storage Class |
|-----------|------|---------------|
| Qdrant | 50Gi | gp3 (AWS) |
| Ollama | 30Gi | gp3 (AWS) |

### Autoscaling

Backend HPA configuration:
- Min replicas: 2
- Max replicas: 10
- Target CPU: 70%
- Target Memory: 80%

## GPU Support

### Enable GPU for Ollama

Requires:
1. GPU nodes with NVIDIA drivers
2. NVIDIA device plugin

```bash
# Install NVIDIA device plugin
kubectl apply -f https://raw.githubusercontent.com/NVIDIA/k8s-device-plugin/v0.14.0/nvidia-device-plugin.yml

# Verify GPU availability
kubectl get nodes -o json | jq '.items[].status.allocatable'
```

The Ollama deployment includes:
- `nvidia.com/gpu: 1` resource request
- Node selector: `nvidia-gpu: "true"`
- Toleration for GPU taint

### Disable GPU

If GPU nodes unavailable, modify `ollama-deployment.yaml`:

```yaml
# Remove these sections:
nodeSelector: {}
tolerations: []
resources:
  requests:
    nvidia.com/gpu: 0  # Set to 0
```

## Monitoring

### Check Pod Status

```bash
# All pods
kubectl get pods -n docu-brain -w

# Specific component
kubectl get pods -n docu-brain -l component=backend

# Pod logs
kubectl logs -f -n docu-brain <pod-name>

# Exec into pod
kubectl exec -it -n docu-brain <pod-name> -- /bin/bash
```

### Check Services

```bash
# Services
kubectl get svc -n docu-brain

# Endpoints
kubectl get endpoints -n docu-brain
```

### Test Backend Health

```bash
# Port-forward for testing
kubectl port-forward -n docu-brain svc/docu-brain-backend-service 8000:8000

# Test in another terminal
curl http://localhost:8000/health
```

## Troubleshooting

### Issue: Pods stuck in Pending

**Cause**: Insufficient resources or PVC not bound

**Solution**:
```bash
# Check pod events
kubectl describe pod <pod-name> -n docu-brain

# Check PVC status
kubectl get pvc -n docu-brain

# Check node resources
kubectl top nodes
```

### Issue: Ollama models not downloading

**Cause**: Init container timeout or network issues

**Solution**:
```bash
# Check init container logs
kubectl logs -n docu-brain <ollama-pod> -c model-downloader

# Increase timeout in deployment:
# initialDelaySeconds: 120  # Increase if needed
```

### Issue: Backend can't connect to Qdrant/Ollama

**Cause**: Services not ready or DNS issues

**Solution**:
```bash
# Verify services are running
kubectl get svc -n docu-brain

# Test DNS resolution from backend pod
kubectl exec -it -n docu-brain <backend-pod> -- nslookup qdrant-service
kubectl exec -it -n docu-brain <backend-pod> -- nslookup ollama-service

# Check backend logs
kubectl logs -n docu-brain <backend-pod>
```

### Issue: Ingress not working

**Cause**: Ingress controller not installed or misconfigured

**Solution**:
```bash
# Check ingress controller
kubectl get pods -n kube-system | grep -E 'ingress|alb'

# Check ingress status
kubectl describe ingress docu-brain-ingress -n docu-brain

# For AWS ALB, check AWS console for load balancer creation
```

## Scaling

### Manual Scaling

```bash
# Scale backend
kubectl scale deployment docu-brain-backend --replicas=5 -n docu-brain

# Note: Ollama and Qdrant should remain single replica
```

### Autoscaling

Backend autoscales automatically via HPA based on:
- CPU utilization (70%)
- Memory utilization (80%)

Monitor HPA:
```bash
kubectl get hpa -n docu-brain -w
```

## Cleanup

### Delete Specific Resources

```bash
kubectl delete -f ingress.yaml
kubectl delete -f backend-deployment.yaml
kubectl delete -f ollama-deployment.yaml
kubectl delete -f qdrant-deployment.yaml
```

### Delete Everything

```bash
kubectl delete namespace docu-brain
```

⚠️ **Warning**: This deletes all resources including PVCs and data.

## Production Considerations

1. **Secrets Management**: Use external secret management
   - AWS Secrets Manager + External Secrets Operator
   - HashiCorp Vault
   - Sealed Secrets

2. **Monitoring**: Deploy observability stack
   - Prometheus + Grafana
   - CloudWatch Container Insights (AWS)

3. **Logging**: Centralized log aggregation
   - ELK Stack
   - Fluentd/Fluent Bit → CloudWatch/Elasticsearch

4. **Backup**: Regular PVC snapshots
   - Velero for cluster backups
   - EBS snapshots (AWS)

5. **Security**:
   - Enable Pod Security Standards
   - Network Policies
   - Regular image scanning
   - RBAC for service accounts

6. **High Availability**:
   - Multi-AZ deployment
   - Pod Disruption Budgets
   - Regional failover planning

## Next Steps

1. Configure custom domain and SSL/TLS
2. Set up monitoring and alerting
3. Implement GitOps with ArgoCD/Flux
4. Configure backup strategy
5. Tune resource requests/limits based on load
