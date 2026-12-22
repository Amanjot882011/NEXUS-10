
#!/bin/bash

set -e

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="$PROJECT_DIR/.venv"
CURRENT_USER="${SUDO_USER:-$USER}"

echo "=================================="
echo "        NEXUS-10 SETUP"
echo "=================================="

if [ "$EUID" -eq 0 ]; then
    echo "Run without sudo: ./setup.sh"
    exit 1
fi

if ! grep -qi "raspberry pi" /proc/device-tree/model 2>/dev/null; then
    echo "This setup is intended for Raspberry Pi OS."
    exit 1
fi

echo "[1/6] Updating system..."

sudo apt update

echo "[2/6] Installing dependencies..."

sudo apt install -y \
    python3 \
    python3-pip \
    python3-venv \
    python3-tk \
    python3-gpiozero \
    python3-lgpio \
    python3-smbus \
    i2c-tools

echo "[3/6] Enabling I2C..."

sudo raspi-config nonint do_i2c 0

sudo usermod -aG i2c,gpio "$CURRENT_USER"

echo "[4/6] Configuring HDMI resolution..."

read -r -p "Enter HDMI resolution [800x480]: " DISPLAY_RESOLUTION

DISPLAY_RESOLUTION="${DISPLAY_RESOLUTION:-800x480}"

if [[ ! "$DISPLAY_RESOLUTION" =~ ^[0-9]{3,4}x[0-9]{3,4}$ ]]; then
    echo "Invalid resolution."
    exit 1
fi

BOOT_CMDLINE="/boot/firmware/cmdline.txt"

if [ -f "$BOOT_CMDLINE" ]; then

    sudo cp "$BOOT_CMDLINE" "$BOOT_CMDLINE.nexus10-backup"

    sudo python3 - "$BOOT_CMDLINE" "$DISPLAY_RESOLUTION" <<'PY'
import sys

path = sys.argv[1]
resolution = sys.argv[2]

with open(path, "r") as file:
    line = file.read().strip()

line = " ".join(
    item for item in line.split()
    if not item.startswith("video=HDMI-A-1:")
)

line += f" video=HDMI-A-1:{resolution}@60D"

with open(path, "w") as file:
    file.write(line + "\n")
PY

else
    echo "Boot configuration file not found."
    echo "HDMI resolution was not changed."
fi

echo "[5/6] Creating Python environment..."

python3 -m venv --system-site-packages "$VENV_DIR"

echo "[6/6] Installing sensor libraries..."

"$VENV_DIR/bin/python" -m pip install --upgrade pip

"$VENV_DIR/bin/python" -m pip install \
    adafruit-blinka \
    adafruit-circuitpython-bh1750 \
    adafruit-circuitpython-bme280 \
    adafruit-circuitpython-mpu6050

echo "=================================="
echo "       SETUP COMPLETE"
echo "=================================="

echo "Project: $PROJECT_DIR"
echo "Environment: $VENV_DIR"
echo "Resolution: $DISPLAY_RESOLUTION"

echo ""
echo "Restart Raspberry Pi:"
echo "sudo reboot"

echo ""
echo "Run NEXUS-10:"
echo "./.venv/bin/python nexus10.py"

echo ""
echo "The 3.5-inch GPIO display driver"
echo "must be configured separately."
echo "HC-SR04 Echo requires a 3.3V-safe interface."
