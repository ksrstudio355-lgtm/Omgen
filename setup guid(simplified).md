###### **install system dependencies**



\## 1. System Update and Essential Tools



```bash

\# Update package lists

sudo apt update \&\& sudo apt upgrade -y



\# Install essential build tools

sudo apt install -y build-essential software-properties-common

sudo apt install -y curl wget git vim nano

sudo apt install -y ca-certificates gnupg lsb-release

```



---



\## 2. Python 3.10+ Installation



```bash

\# Add deadsnakes PPA for latest Python

sudo add-apt-repository ppa:deadsnakes/ppa -y

sudo apt update



\# Install Python 3.10 and dependencies

sudo apt install -y python3.10 python3.10-venv python3.10-dev

sudo apt install -y python3-pip



\# Set Python 3.10 as default (optional)

sudo update-alternatives --install /usr/bin/python3 python3 /usr/bin/python3.10 1



\# Verify installation

python3 --version  # Should show Python 3.10.x

pip3 --version

```



---



\## 3. System Libraries for OpenCV and Video Processing



```bash

\# OpenCV dependencies

sudo apt install -y libsm6 libxext6 libxrender-dev

sudo apt install -y libglib2.0-0 libgl1-mesa-glx libgomp1

sudo apt install -y libxcb1 libxkbcommon-x11-0



\# Additional multimedia libraries

sudo apt install -y libavcodec-dev libavformat-dev libswscale-dev

sudo apt install -y libv4l-dev libxvidcore-dev libx264-dev

sudo apt install -y libjpeg-dev libpng-dev libtiff-dev

sudo apt install -y libatlas-base-dev gfortran

```



---



\## 4. FFmpeg Installation (Latest Version)



```bash

\# Install FFmpeg for video processing

sudo apt install -y ffmpeg



\# Verify installation

ffmpeg -version



\# For advanced codec support (optional)

sudo apt install -y libavcodec-extra

```



---



\## 5. PostgreSQL Installation



```bash

\# Install PostgreSQL 15

sudo apt install -y postgresql postgresql-contrib postgresql-client

sudo apt install -y libpq-dev



\# Start PostgreSQL service

sudo systemctl start postgresql

sudo systemctl enable postgresql



\# Verify installation

sudo -u postgres psql --version



\# Create database and user

sudo -u postgres psql << EOF

CREATE DATABASE aeonvideo\_db;

CREATE USER aeonvideo\_user WITH PASSWORD 'your\_secure\_password';

GRANT ALL PRIVILEGES ON DATABASE aeonvideo\_db TO aeonvideo\_user;

ALTER USER aeonvideo\_user CREATEDB;

\\q

EOF

```



---



\## 6. Redis Installation



```bash

\# Install Redis for Celery message broker

sudo apt install -y redis-server



\# Configure Redis

sudo systemctl start redis-server

sudo systemctl enable redis-server



\# Verify installation

redis-cli ping  # Should return "PONG"

```



---



\## 7. Node.js and NPM (for React Frontend)



```bash

\# Install Node.js 18.x LTS

curl -fsSL https://deb.nodesource.com/setup\_18.x | sudo -E bash -

sudo apt install -y nodejs



\# Verify installation

node --version  # Should show v18.x.x

npm --version



\# Install Yarn (optional, alternative to npm)

sudo npm install -g yarn

```



---



\## 8. CUDA and cuDNN (for GPU Support - Optional but Recommended)



\### If you have an NVIDIA GPU:



```bash

\# Check GPU availability

lspci | grep -i nvidia



\# Install NVIDIA drivers

sudo apt install -y nvidia-driver-535  # or latest stable version

sudo reboot  # Reboot required after driver installation



\# Install CUDA Toolkit 12.x

wget https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2204/x86\_64/cuda-keyring\_1.1-1\_all.deb

sudo dpkg -i cuda-keyring\_1.1-1\_all.deb

sudo apt update

sudo apt install -y cuda-toolkit-12-3



\# Add CUDA to PATH

echo 'export PATH=/usr/local/cuda/bin:$PATH' >> ~/.bashrc

echo 'export LD\_LIBRARY\_PATH=/usr/local/cuda/lib64:$LD\_LIBRARY\_PATH' >> ~/.bashrc

source ~/.bashrc



\# Verify CUDA installation

nvcc --version

nvidia-smi

```



\### Install cuDNN:



```bash

\# Download cuDNN from NVIDIA (requires account)

\# https://developer.nvidia.com/cudnn



\# Extract and install

tar -xzvf cudnn-linux-x86\_64-\*.tar.xz

sudo cp cudnn-\*-archive/include/cudnn\*.h /usr/local/cuda/include 

sudo cp -P cudnn-\*-archive/lib/libcudnn\* /usr/local/cuda/lib64 

sudo chmod a+r /usr/local/cuda/include/cudnn\*.h /usr/local/cuda/lib64/libcudnn\*

```


Download AI Models from hugging face(use models\_downloader.py)



---


**install app dependencies and packages**
---



&nbsp;\*\*Setup Python Virtual Environment:\*\*

&nbsp;   ```bash

&nbsp;   cd aeonvideo/backend

&nbsp;   python3 -m venv venv

&nbsp;   source venv/bin/activate

&nbsp;   pip install --upgrade pip

&nbsp;   pip install -r requirements.txt





\*\*Configure Environment Variables:\*\*

&nbsp;   - Copy `.env.example` to `.env` and fill DB/passwords/model paths etc.

4\. \*\*Database Initialization:\*\*

&nbsp;   ```bash

&nbsp;   # (from backend/app/db directory, scripts will be provided)

&nbsp;   python init\_db.py

&nbsp;   ```

5\. \*\*Start FastAPI Server:\*\*

&nbsp;   ```bash

&nbsp;   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

&nbsp;   ```

6\. \*\*Start Celery Worker:\*\*

&nbsp;   ```bash

&nbsp;   celery -A app.tasks.celery\_app worker --loglevel=info

&nbsp;   ```

\## Frontend: React



1\. \*\*Install Node \& NPM:\*\*

&nbsp;   - See Node setup in `system-dependencies.md`



2\. \*\*Install Frontend Dependencies:\*\*

&nbsp;   ```bash

&nbsp;   cd aeonvideo/frontend

&nbsp;   npm install

&nbsp;      ```

3\. \*\*Start Development Server:\*\*

&nbsp;   ```bash

&nbsp;   npm start



---------------------------------------------------------------------
start backend server(first navigate to app\_name/backend)
1)uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

2)celery -A app.tasks.celery\_app worker --loglevel=info


start frontend server

npm start

if everything is done correctly, this will start your prototype app and you should be able to make test videos by giving text propmts…
enjoy the development
to fast test the setup, you can simply run zeroscope.py without backend or frontend. this file will also generate a small 2s video.













