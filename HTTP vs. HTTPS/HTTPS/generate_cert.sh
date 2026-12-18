#!/bin/bash

set -e

# Work from the script's directory
cd "$(dirname "$0")"

# Restrict permissions on newly generated files
umask 077

echo "Generating TLS certificate and private key..."

openssl req -x509 -newkey rsa:2048 \
    -keyout key.pem \
    -out cert.pem \
    -days 365 \
    -nodes \
    -subj "/CN=localhost" \
    -addext "subjectAltName=DNS:localhost,IP:127.0.0.1"

echo "Certificate and private key generated successfully."
