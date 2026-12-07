
#!/bin/bash
set -euo pipefail

# Install required Python packages.
# Amazon Linux 2023 already includes curl-minimal.
dnf install -y python3 python3-pip

# Create a dedicated application user if it does not exist.
id newsapp >/dev/null 2>&1 || \
  useradd --system --no-create-home --shell /sbin/nologin newsapp

# Stop the existing application before updating it.
systemctl stop newsapp || true

# Prepare the application directory.
mkdir -p /opt/newsapp

echo "BeforeInstall completed successfully"
