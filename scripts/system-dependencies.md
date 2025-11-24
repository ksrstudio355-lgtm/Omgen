# AeonVideo - System Dependencies Installation Guide (Ubuntu)

## Overview
This guide covers the installation of all system-level dependencies required for the AeonVideo AI Video Generator platform on Ubuntu 20.04/22.04/24.04.

---

## 1. System Update and Essential Tools

```bash
# Update package lists
sudo apt update && sudo apt upgrade -y

# Install essential build tools
sudo apt install -y build-essential software-properties-common
sudo apt install -y curl wget git vim nano
sudo apt install -y ca-certificates gnupg lsb-release
```

---

## 2. Python 3.10+ Installation

```bash
# Add deadsnakes PPA for latest Python
sudo add-apt-repository ppa:deadsnakes/ppa -y
sudo apt update

# Install Python 3.10 and dependencies
sudo apt install -y python3.10 python3.10-venv python3.10-dev
sudo apt install -y python3-pip

# Set Python 3.10 as default (optional)
sudo update-alternatives --install /usr/bin/python3 python3 /usr/bin/python3.10 1

# Verify installation
python3 --version  # Should show Python 3.10.x
pip3 --version
```

---

## 3. System Libraries for OpenCV and Video Processing

```bash
# OpenCV dependencies
sudo apt install -y libsm6 libxext6 libxrender-dev
sudo apt install -y libglib2.0-0 libgl1-mesa-glx libgomp1
sudo apt install -y libxcb1 libxkbcommon-x11-0

# Additional multimedia libraries
sudo apt install -y libavcodec-dev libavformat-dev libswscale-dev
sudo apt install -y libv4l-dev libxvidcore-dev libx264-dev
sudo apt install -y libjpeg-dev libpng-dev libtiff-dev
sudo apt install -y libatlas-base-dev gfortran
```

---

## 4. FFmpeg Installation (Latest Version)

```bash
# Install FFmpeg for video processing
sudo apt install -y ffmpeg

# Verify installation
ffmpeg -version

# For advanced codec support (optional)
sudo apt install -y libavcodec-extra
```

---

## 5. PostgreSQL Installation

```bash
# Install PostgreSQL 15
sudo apt install -y postgresql postgresql-contrib postgresql-client
sudo apt install -y libpq-dev

# Start PostgreSQL service
sudo systemctl start postgresql
sudo systemctl enable postgresql

# Verify installation
sudo -u postgres psql --version

# Create database and user
sudo -u postgres psql << EOF
CREATE DATABASE aeonvideo_db;
CREATE USER aeonvideo_user WITH PASSWORD 'your_secure_password';
GRANT ALL PRIVILEGES ON DATABASE aeonvideo_db TO aeonvideo_user;
ALTER USER aeonvideo_user CREATEDB;
\q
EOF
```

---

## 6. Redis Installation

```bash
# Install Redis for Celery message broker
sudo apt install -y redis-server

# Configure Redis
sudo systemctl start redis-server
sudo systemctl enable redis-server

# Verify installation
redis-cli ping  # Should return "PONG"
```

---

## 7. Node.js and NPM (for React Frontend)

```bash
# Install Node.js 18.x LTS
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install -y nodejs

# Verify installation
node --version  # Should show v18.x.x
npm --version

# Install Yarn (optional, alternative to npm)
sudo npm install -g yarn
```

---

## 8. CUDA and cuDNN (for GPU Support - Optional but Recommended)

### If you have an NVIDIA GPU:

```bash
# Check GPU availability
lspci | grep -i nvidia

# Install NVIDIA drivers
sudo apt install -y nvidia-driver-535  # or latest stable version
sudo reboot  # Reboot required after driver installation

# Install CUDA Toolkit 12.x
wget https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2204/x86_64/cuda-keyring_1.1-1_all.deb
sudo dpkg -i cuda-keyring_1.1-1_all.deb
sudo apt update
sudo apt install -y cuda-toolkit-12-3

# Add CUDA to PATH
echo 'export PATH=/usr/local/cuda/bin:$PATH' >> ~/.bashrc
echo 'export LD_LIBRARY_PATH=/usr/local/cuda/lib64:$LD_LIBRARY_PATH' >> ~/.bashrc
source ~/.bashrc

# Verify CUDA installation
nvcc --version
nvidia-smi
```

### Install cuDNN:

```bash
# Download cuDNN from NVIDIA (requires account)
# https://developer.nvidia.com/cudnn

# Extract and install
tar -xzvf cudnn-linux-x86_64-*.tar.xz
sudo cp cudnn-*-archive/include/cudnn*.h /usr/local/cuda/include 
sudo cp -P cudnn-*-archive/lib/libcudnn* /usr/local/cuda/lib64 
sudo chmod a+r /usr/local/cuda/include/cudnn*.h /usr/local/cuda/lib64/libcudnn*
```

---

## 9. Additional System Dependencies

```bash
# ImageMagick (for MoviePy text rendering)
sudo apt install -y imagemagick

# Configure ImageMagick policy for video processing
sudo sed -i 's/rights="none" pattern="PDF"/rights="read|write" pattern="PDF"/' /etc/ImageMagick-6/policy.xml

# Install additional utilities
sudo apt install -y tmux htop iotop nethogs
sudo apt install -y zip unzip tree
```

---

## 10. Virtual Environment Setup

```bash
# Create project directory
mkdir -p ~/aeonvideo
cd ~/aeonvideo

# Create Python virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip setuptools wheel
```

---

## 11. Verification Script

Create a verification script to check all installations:

```bash
#!/bin/bash
# verify_dependencies.sh

echo "=== Checking System Dependencies ==="
echo ""

echo "Python Version:"
python3 --version

echo ""
echo "FFmpeg Version:"
ffmpeg -version | head -n 1

echo ""
echo "PostgreSQL Version:"
psql --version

echo ""
echo "Redis Status:"
redis-cli ping

echo ""
echo "Node.js Version:"
node --version

echo ""
echo "NPM Version:"
npm --version

echo ""
if command -v nvidia-smi &> /dev/null; then
    echo "GPU Status:"
    nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv,noheader
else
    echo "No NVIDIA GPU detected (CPU-only mode)"
fi

echo ""
echo "=== All checks complete ==="
```

Make it executable and run:

```bash
chmod +x verify_dependencies.sh
./verify_dependencies.sh
```

---

## 12. Troubleshooting Common Issues

### Issue: OpenCV import error
```bash
sudo apt install -y python3-opencv
pip install opencv-python-headless
```

### Issue: FFmpeg not found
```bash
which ffmpeg
sudo ln -s /usr/bin/ffmpeg /usr/local/bin/ffmpeg
```

### Issue: PostgreSQL connection refused
```bash
sudo systemctl status postgresql
sudo systemctl restart postgresql
```

### Issue: Redis connection error
```bash
sudo systemctl status redis-server
sudo systemctl restart redis-server
```

---

## Next Steps

After installing all system dependencies:

1. Install Python packages: `pip install -r backend/requirements.txt`
2. Install Node packages: `cd frontend && npm install`
3. Download AI models: `bash scripts/setup_models.sh`
4. Configure environment variables: `cp .env.example .env`
5. Initialize database: `python backend/app/db/init_db.py`

---

## Resources

- **FFmpeg Documentation**: https://ffmpeg.org/documentation.html
- **PostgreSQL Documentation**: https://www.postgresql.org/docs/
- **Redis Documentation**: https://redis.io/documentation
- **CUDA Installation Guide**: https://docs.nvidia.com/cuda/cuda-installation-guide-linux/
- **OpenCV Installation**: https://docs.opencv.org/4.x/d7/d9f/tutorial_linux_install.html

---

**Installation Time Estimate**: 30-60 minutes (depending on network speed and GPU setup)
