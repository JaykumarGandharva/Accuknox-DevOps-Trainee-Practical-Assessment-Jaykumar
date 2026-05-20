#!/bin/bash
# ─────────────────────────────────────────────
# tls/generate-tls.sh
# Generates a self-signed TLS cert and creates
# a Kubernetes TLS secret from it
# ─────────────────────────────────────────────

echo "🔐 Generating self-signed TLS certificate..."

# Generate private key + self-signed certificate
openssl req -x509 \
  -nodes \
  -days 365 \
  -newkey rsa:2048 \
  -keyout tls.key \
  -out tls.crt \
  -subj "/CN=wisecow.local/O=wisecow"

echo "✅ Certificate generated!"

# Create Kubernetes TLS secret from cert files
echo "📦 Creating Kubernetes TLS secret..."
kubectl create secret tls wisecow-tls \
  --cert=tls.crt \
  --key=tls.key

echo "✅ TLS Secret created in Kubernetes!"
echo ""
echo "🚀 Now apply the manifests:"
echo "   kubectl apply -f ../k8s/"
