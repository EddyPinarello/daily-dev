#!/bin/bash
# Called only when hosted models leave stories unfinished. Run on a disposable Linux runner.
set -euo pipefail
cd "$RUNNER_TEMP"
curl -fsSL --retry 2 --max-time 60 https://github.com/ggml-org/llama.cpp/releases/download/b13663/llama-b13663-bin-ubuntu-x64.tar.gz -o server.tar.gz
echo '157df83108307c93ba62a2bd41830d2bc6593614f07b79613728adaddf66fa0b  server.tar.gz' | sha256sum -c -
mkdir -p llama
tar -xzf server.tar.gz --strip-components=1 -C llama
curl -fsSL --retry 1 --max-time 120 https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/resolve/91cad51170dc346986eccefdc2dd33a9da36ead9/qwen2.5-1.5b-instruct-q4_k_m.gguf -o qwen.gguf
echo '6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e  qwen.gguf' | sha256sum -c -
export LD_LIBRARY_PATH="$PWD/llama"
exec llama/llama-server -m qwen.gguf --alias qwen-local-free --host 127.0.0.1 --port 18871 -c 12288 -np 4 --no-webui
