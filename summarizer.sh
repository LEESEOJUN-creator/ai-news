#!/usr/bin/env bash
set -euo pipefail
mkdir -p "$RUNNER_TEMP/assets"
cd "$RUNNER_TEMP/assets"

fetch() {
  local file=$1 sha=$2 url=$3
  if ! echo "$sha  $file" | sha256sum --check --status 2>/dev/null; then
    curl -fsSL --retry 2 --retry-max-time 360 --max-time 300 "$url" -o "$file.part"
    echo "$sha  $file.part" | sha256sum --check
    mv "$file.part" "$file"
  fi
}

fetch engine.tar.gz b706b790b13ab9320bcfe9e1c6ea9c7d0bd67b9f29d6859cb7fa708b3fa6438d \
  https://github.com/ggml-org/llama.cpp/releases/download/b13810/llama-b13810-bin-ubuntu-x64.tar.gz
fetch model.gguf 03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8 \
  https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/resolve/3885219b6810b007914f3a7950a8d1b469d598a5/Qwen3.5-9B-Q4_K_M.gguf

mkdir -p ../engine
tar -xzf engine.tar.gz -C ../engine
server=$(find ../engine -name llama-server -type f -print -quit)
export LD_LIBRARY_PATH="$(dirname "$server")"
"$server" -m model.gguf --alias qwen3.5-9b --host 127.0.0.1 --port 8081 \
  -c 6144 -np 1 -t 4 -ngl 0 --jinja \
  > ../llama.log 2>&1 &
pid=$!
for i in {1..180}; do
  if curl -fs --max-time 2 http://127.0.0.1:8081/health >/dev/null; then
    echo "Qwen3.5-9B Q4_K_M ready (verified GGUF)"
    exit 0
  fi
  if ! kill -0 "$pid" 2>/dev/null; then break; fi
  sleep 1
done
tail -n 10 ../llama.log
exit 1
