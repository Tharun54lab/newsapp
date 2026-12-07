#!/bin/bash
# Paste this into the launch template's "User data" box.
# It installs the CodeDeploy agent on every new instance. Region is detected automatically.
exec > >(tee /var/log/user-data.log) 2>&1
set -x

dnf install -y ruby wget

TOKEN=$(curl -s -X PUT "http://169.254.169.254/latest/api/token" -H "X-aws-ec2-metadata-token-ttl-seconds: 300")
REGION=$(curl -s -H "X-aws-ec2-metadata-token: $TOKEN" http://169.254.169.254/latest/meta-data/placement/region)

cd /tmp
# Retry because the NAT gateway route can take a moment to become usable
for i in 1 2 3 4 5 6 7 8 9 10; do
  wget -q "https://aws-codedeploy-${REGION}.s3.${REGION}.amazonaws.com/latest/install" -O install && break
  sleep 15
done

chmod +x install
./install auto

systemctl enable codedeploy-agent
systemctl start codedeploy-agent
