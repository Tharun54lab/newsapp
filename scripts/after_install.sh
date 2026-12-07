```bash
#!/bin/bash
set -euo pipefail

cd /opt/newsapp

# Create Python virtual environment
python3 -m venv venv

# Install and update dependencies
./venv/bin/pip install --upgrade pip
./venv/bin/pip install -r requirements.txt

# Install the systemd service
install -m 644 systemd/newsapp.service /etc/systemd/system/newsapp.service

# Reload and enable the service
systemctl daemon-reload
systemctl enable newsapp

# Set application ownership
chown -R newsapp:newsapp /opt/newsapp

echo "Application installation completed successfully"
```