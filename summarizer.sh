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
fetch model.gguf 3605803b982cb64aead44f6c1b2ae36e3acdb41d8e46c8a94c6533bc4c67e597 \
  https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF/resolve/a06e946bb6b655725eafa393f4a9745d460374c9/Qwen3-4B-Instruct-2507-Q4_K_M.gguf

mkdir -p ../engine
tar -xzf engine.tar.gz -C ../engine
server=$(find ../engine -name llama-server -type f -print -quit)
export LD_LIBRARY_PATH="$(dirname "$server")"
"$server" -m model.gguf --host 127.0.0.1 --port 8081 -c 4096 -np 1 -t 4 -ngl 0 \
  > ../llama.log 2>&1 &
pid=$!
for i in {1..90}; do
  if curl -fs --max-time 2 http://127.0.0.1:8081/health >/dev/null; then exit 0; fi
  if ! kill -0 "$pid" 2>/dev/null; then break; fi
  sleep 1
done
tail -n 10 ../llama.log
exit 1
