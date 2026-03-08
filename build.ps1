# Docker image build and versioning script for Docu-Brain
# Usage: .\build.ps1 [VERSION]
# Example: .\build.ps1 1.0.0

param(
    [string]$Version = "",
    [switch]$Push = $false
)

# Configuration
$Registry = if ($env:DOCKER_REGISTRY) { $env:DOCKER_REGISTRY } else { "docker.io" }
$Namespace = if ($env:DOCKER_NAMESPACE) { $env:DOCKER_NAMESPACE } else { "docu-brain" }
$ImageName = "docu-brain-api"
$FullImage = "$Registry/$Namespace/$ImageName"

# Get version from argument or default to git-based version
if (-not $Version) {
    try {
        $gitVersion = git describe --tags --always --dirty 2>&1
        if ($LASTEXITCODE -eq 0) {
            $Version = $gitVersion
        } else {
            $gitHash = git rev-parse --short HEAD 2>&1
            $Version = if ($LASTEXITCODE -eq 0) { "dev-$gitHash" } else { "dev-$(Get-Date -Format 'yyyyMMddHHmmss')" }
        }
    } catch {
        $Version = "dev-$(Get-Date -Format 'yyyyMMddHHmmss')"
    }
}

# Remove 'v' prefix if present
$Version = $Version.TrimStart('v')

Write-Host "============================================" -ForegroundColor Cyan
Write-Host "Building Docu-Brain API Docker Image" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "Registry: $Registry"
Write-Host "Namespace: $Namespace"
Write-Host "Image: $ImageName"
Write-Host "Version: $Version"
Write-Host "Full tag: ${FullImage}:${Version}"
Write-Host "============================================" -ForegroundColor Cyan

# Get build metadata
$BuildDate = (Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ")
try {
    $VcsRef = git rev-parse --short HEAD 2>&1
    if ($LASTEXITCODE -ne 0) { $VcsRef = "unknown" }
} catch {
    $VcsRef = "unknown"
}

# Build the image
Write-Host ""
Write-Host "📦 Building Docker image..." -ForegroundColor Yellow
docker build `
    -t "${FullImage}:${Version}" `
    -t "${FullImage}:latest" `
    --build-arg BUILD_DATE="$BuildDate" `
    --build-arg VERSION="$Version" `
    --build-arg VCS_REF="$VcsRef" `
    -f app/Dockerfile `
    app/

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "✅ Successfully built:" -ForegroundColor Green
    Write-Host "   ${FullImage}:${Version}"
    Write-Host "   ${FullImage}:latest"
    Write-Host ""
} else {
    Write-Host "❌ Build failed!" -ForegroundColor Red
    exit 1
}

# Optional: Push to registry (requires authentication)
if ($Push) {
    Write-Host "📤 Pushing images to registry..." -ForegroundColor Yellow
    docker push "${FullImage}:${Version}"
    docker push "${FullImage}:latest"
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ Images pushed successfully" -ForegroundColor Green
    } else {
        Write-Host "❌ Push failed!" -ForegroundColor Red
        exit 1
    }
}

Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "Build complete!" -ForegroundColor Green
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "To run the image:"
Write-Host "  docker run -p 8000:8000 ${FullImage}:${Version}"
Write-Host ""
Write-Host "To push the image:"
Write-Host "  .\build.ps1 -Version $Version -Push"
Write-Host ""
