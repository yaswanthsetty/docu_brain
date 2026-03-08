#!/bin/bash
# Docker image build and versioning script for Docu-Brain
# Usage: ./build.sh [VERSION]
# Example: ./build.sh 1.0.0

set -e

# Configuration
REGISTRY="${DOCKER_REGISTRY:-docker.io}"
NAMESPACE="${DOCKER_NAMESPACE:-docu-brain}"
IMAGE_NAME="docu-brain-api"
FULL_IMAGE="${REGISTRY}/${NAMESPACE}/${IMAGE_NAME}"

# Get version from argument or default to git-based version
if [ -n "$1" ]; then
    VERSION="$1"
else
    # Generate version from git (e.g., v1.0.0-5-g1234567)
    if git rev-parse --git-dir > /dev/null 2>&1; then
        VERSION=$(git describe --tags --always --dirty 2>/dev/null || echo "dev-$(git rev-parse --short HEAD)")
    else
        VERSION="dev-$(date +%Y%m%d%H%M%S)"
    fi
fi

# Remove 'v' prefix if present
VERSION="${VERSION#v}"

echo "============================================"
echo "Building Docu-Brain API Docker Image"
echo "============================================"
echo "Registry: ${REGISTRY}"
echo "Namespace: ${NAMESPACE}"
echo "Image: ${IMAGE_NAME}"
echo "Version: ${VERSION}"
echo "Full tag: ${FULL_IMAGE}:${VERSION}"
echo "============================================"

# Build the image
echo ""
echo "📦 Building Docker image..."
docker build \
    -t "${FULL_IMAGE}:${VERSION}" \
    -t "${FULL_IMAGE}:latest" \
    --build-arg BUILD_DATE="$(date -u +'%Y-%m-%dT%H:%M:%SZ')" \
    --build-arg VERSION="${VERSION}" \
    --build-arg VCS_REF="$(git rev-parse --short HEAD 2>/dev/null || echo 'unknown')" \
    -f app/Dockerfile \
    app/

echo ""
echo "✅ Successfully built:"
echo "   ${FULL_IMAGE}:${VERSION}"
echo "   ${FULL_IMAGE}:latest"
echo ""

# Optional: Push to registry (requires authentication)
if [ "${PUSH_IMAGE}" = "true" ]; then
    echo "📤 Pushing images to registry..."
    docker push "${FULL_IMAGE}:${VERSION}"
    docker push "${FULL_IMAGE}:latest"
    echo "✅ Images pushed successfully"
fi

echo ""
echo "============================================"
echo "Build complete!"
echo "============================================"
echo ""
echo "To run the image:"
echo "  docker run -p 8000:8000 ${FULL_IMAGE}:${VERSION}"
echo ""
echo "To push the image:"
echo "  PUSH_IMAGE=true ./build.sh ${VERSION}"
echo ""
