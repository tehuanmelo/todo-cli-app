#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"
VENV_DIR="$PROJECT_DIR/.venv"
PYTHON_BIN="${PYTHON_BIN:-python3}"

loading() {
    local message="$1"
    local count=${2:-3}
    printf "%s " "$message"
    for _ in $(seq 1 $count); do
        printf "."
        sleep 0.2
    done
    printf "\n"
}

fail() {
    printf "\033[31m%s\033[0m\n" "$1"
    exit 1
}

success() {
    printf "\033[32m%s\033[0m\n" "$1"
}

info() {
    printf "\033[34m%s\033[0m\n" "$1"
}

loading "Checking python installation"
if command -v $PYTHON_BIN > /dev/null; then
    success "Python is already installed"
    success "Using $($PYTHON_BIN --version)"
else
    fail "Python 3 not found. Istall python and run the script again"
fi

loading "Creating virtual environment"
if [ ! -d "$VENV_DIR" ]; then
    "$PYTHON_BIN" -m venv "$VENV_DIR"
    success "Virtual environment created"
else
    info "Virtual environment already exists"
fi

loading "Activating environment to install packages"
if [ -f "$VENV_DIR/bin/activate" ]; then
    source "$VENV_DIR/bin/activate"
    success "Environment activated"
else
    fail "Could not activate the environment"
fi

loading "Upgrading pip"
pip install --upgrade pip

if [ -f "$PROJECT_DIR/requirements.txt" ]; then
    loading "Installing dependencies from requirements.txt"
    pip install -r "$PROJECT_DIR/requirements.txt"
fi

chmod +x "$PROJECT_DIR/todocli.py"

success "Installation complete"
printf "\n"
info "To activate the environment, run:"
printf "source .venv/bin/activate\n"
printf "\n"
info "To run the app, use one of these:"
printf "python3 todocli.py --help\n"
printf "./todocli.py --help\n"