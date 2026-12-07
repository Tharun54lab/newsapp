```bash
#!/bin/bash
set -euo pipefail

# Install Python, pip, virtual environment support and curl
dnf install -y python3 python3-pip python3-virtualenv curl

# Create a dedicated, non-login user for the application
id newsapp >/dev/null 2>&1 || useradd --system --no-create-home --shell /sbin/nologin newsapp

# Stop the old application if it is running
systemctl stop newsapp || true

# Prepare the application directory
mkdir -p /opt/newsapp
```