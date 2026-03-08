# Docu-Brain Infrastructure - Terraform Configuration
# AWS EKS + VPC + Supporting Resources

terraform {
  required_version = ">= 1.6"
  
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "~> 2.23"
    }
    helm = {
      source  = "hashicorp/helm"
      version = "~> 2.11"
    }
  }

  # Backend configuration for state management
  # Uncomment and configure for production use
  # backend "s3" {
  #   bucket         = "docu-brain-terraform-state"
  #   key            = "infrastructure/terraform.tfstate"
  #   region         = "us-east-1"
  #   encrypt        = true
  #   dynamodb_table = "docu-brain-terraform-locks"
  # }
}

provider "aws" {
  region = var.aws_region
  
  default_tags {
    tags = {
      Project     = "docu-brain"
      Environment = var.environment
      ManagedBy   = "terraform"
    }
  }
}

# Get current AWS account info
data "aws_caller_identity" "current" {}
data "aws_availability_zones" "available" {}
