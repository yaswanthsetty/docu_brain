# Output Values for Docu-Brain Infrastructure

# VPC Outputs
output "vpc_id" {
  description = "ID of the VPC"
  value       = module.vpc.vpc_id
}

output "private_subnets" {
  description = "List of private subnet IDs"
  value       = module.vpc.private_subnets
}

output "public_subnets" {
  description = "List of public subnet IDs"
  value       = module.vpc.public_subnets
}

# EKS Cluster Outputs
output "cluster_name" {
  description = "Name of the EKS cluster"
  value       = module.eks.cluster_name
}

output "cluster_endpoint" {
  description = "Endpoint for EKS control plane"
  value       = module.eks.cluster_endpoint
}

output "cluster_security_group_id" {
  description = "Security group ID attached to the EKS cluster"
  value       = module.eks.cluster_security_group_id
}

output "cluster_certificate_authority_data" {
  description = "Base64 encoded certificate data for cluster authentication"
  value       = module.eks.cluster_certificate_authority_data
  sensitive   = true
}

output "cluster_oidc_issuer_url" {
  description = "The URL of the OpenID Connect identity provider"
  value       = module.eks.cluster_oidc_issuer_url
}

# Node Group Outputs
output "node_group_general_id" {
  description = "ID of the general node group"
  value       = module.eks.eks_managed_node_groups["general"].node_group_id
}

output "node_group_gpu_id" {
  description = "ID of the GPU node group (if enabled)"
  value       = var.enable_gpu_nodes ? aws_eks_node_group.gpu[0].id : null
}

# Configuration Commands
output "configure_kubectl" {
  description = "Command to configure kubectl"
  value       = "aws eks update-kubeconfig --region ${var.aws_region} --name ${module.eks.cluster_name}"
}

output "cluster_info" {
  description = "Summary of cluster information"
  value = {
    name               = module.eks.cluster_name
    region             = var.aws_region
    environment        = var.environment
    kubernetes_version = var.eks_cluster_version
    vpc_id             = module.vpc.vpc_id
  }
}
