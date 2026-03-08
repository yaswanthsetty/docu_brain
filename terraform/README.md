# Terraform Infrastructure Documentation

## Overview

This Terraform configuration deploys the complete infrastructure for Docu-Brain on AWS, including:

- **VPC** with public/private subnets across multiple AZs
- **EKS cluster** for Kubernetes orchestration
- **Node groups** (general purpose + optional GPU)
- **VPC endpoints** for cost optimization
- **Security groups** and IAM roles
- **Encryption** via KMS

## Prerequisites

1. **AWS CLI** configured with appropriate credentials
2. **Terraform** >= 1.6.0
3. **kubectl** for Kubernetes management
4. **AWS account** with sufficient permissions

## Quick Start

### 1. Initialize Terraform

```bash
cd terraform
terraform init
```

### 2. Configure Variables

```bash
cp terraform.tfvars.example terraform.tfvars
# Edit terraform.tfvars with your values
```

### 3. Plan Infrastructure

```bash
terraform plan -out=tfplan
```

### 4. Apply Infrastructure

```bash
terraform apply tfplan
```

This will create:
- VPC with networking
- EKS cluster (takes ~15-20 minutes)
- Node groups
- Supporting resources

### 5. Configure kubectl

```bash
aws eks update-kubeconfig --region us-east-1 --name docu-brain-dev-eks
```

### 6. Verify Cluster

```bash
kubectl get nodes
kubectl get pods --all-namespaces
```

## Configuration Options

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `aws_region` | AWS region | `us-east-1` |
| `environment` | Environment name | `dev` |
| `project_name` | Project identifier | `docu-brain` |

### VPC Configuration

| Variable | Description | Default |
|----------|-------------|---------|
| `vpc_cidr` | VPC CIDR block | `10.0.0.0/16` |
| `availability_zones_count` | Number of AZs | `2` |

### EKS Configuration

| Variable | Description | Default |
|----------|-------------|---------|
| `eks_cluster_version` | Kubernetes version | `1.28` |
| `eks_node_instance_types` | Node instance types | `["t3.medium"]` |
| `eks_node_desired_size` | Desired node count | `2` |
| `eks_node_min_size` | Minimum nodes | `1` |
| `eks_node_max_size` | Maximum nodes | `4` |

### GPU Configuration (Optional)

For Ollama GPU acceleration:

| Variable | Description | Default |
|----------|-------------|---------|
| `enable_gpu_nodes` | Enable GPU node group | `false` |
| `gpu_node_instance_type` | GPU instance type | `g4dn.xlarge` |
| `gpu_node_desired_size` | GPU node count | `1` |

## Cost Estimation

### Development Environment (no GPU)

- EKS Control Plane: ~$73/month
- 2x t3.medium nodes: ~$60/month
- NAT Gateway: ~$32/month
- **Total: ~$165/month**

### With GPU (g4dn.xlarge)

- Add ~$380/month for GPU node
- **Total: ~$545/month**

## Architecture

```
┌─────────────────────────────────────────────┐
│              AWS Account                     │
│                                             │
│  ┌───────────────────────────────────┐     │
│  │            VPC                     │     │
│  │  ┌──────────────┐  ┌────────────┐ │     │
│  │  │   Public     │  │  Private   │ │     │
│  │  │   Subnets    │  │  Subnets   │ │     │
│  │  │              │  │            │ │     │
│  │  │  - ALB       │  │  - EKS     │ │     │
│  │  │  - NAT GW    │  │  - Nodes   │ │     │
│  │  └──────────────┘  └────────────┘ │     │
│  │                                    │     │
│  │  ┌──────────────────────────────┐ │     │
│  │  │      EKS Cluster             │ │     │
│  │  │                              │ │     │
│  │  │  ┌──────────┐ ┌──────────┐  │ │     │
│  │  │  │ General  │ │   GPU    │  │ │     │
│  │  │  │  Nodes   │ │  Nodes   │  │ │     │
│  │  │  └──────────┘ └──────────┘  │ │     │
│  │  └──────────────────────────────┘ │     │
│  └────────────────────────────────────┘     │
└─────────────────────────────────────────────┘
```

## State Management

For production, configure remote state:

```hcl
terraform {
  backend "s3" {
    bucket         = "docu-brain-terraform-state"
    key            = "infrastructure/terraform.tfstate"
    region         = "us-east-1"
    encrypt        = true
    dynamodb_table = "docu-brain-terraform-locks"
  }
}
```

## Security Considerations

1. **Encryption**: All EBS volumes and secrets encrypted with KMS
2. **Network**: Private subnets for all workloads
3. **IAM**: IRSA (IAM Roles for Service Accounts) for pod-level permissions
4. **Logging**: CloudWatch logs for control plane audit
5. **VPC Endpoints**: Private connectivity to AWS services

## Troubleshooting

### Issue: `terraform init` fails

**Solution**: Ensure AWS credentials are configured
```bash
aws sts get-caller-identity
```

### Issue: EKS cluster creation times out

**Solution**: Increase timeout in provider configuration or check AWS service quotas

### Issue: Cannot connect to cluster

**Solution**: Update kubeconfig
```bash
aws eks update-kubeconfig --region us-east-1 --name docu-brain-dev-eks
```

## Cleanup

To destroy all infrastructure:

```bash
terraform destroy
```

⚠️ **Warning**: This will delete ALL resources. Ensure you have backups.

## Next Steps

After infrastructure is deployed:

1. Deploy Kubernetes manifests (see `../k8s/` directory)
2. Configure ingress/load balancer
3. Set up monitoring and logging
4. Deploy Docu-Brain application

## Support

For issues or questions:
- Review AWS CloudTrail logs
- Check EKS cluster logs in CloudWatch
- Verify security group rules
- Ensure IAM permissions are correct
