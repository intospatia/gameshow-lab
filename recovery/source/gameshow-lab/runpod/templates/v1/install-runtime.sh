#!/usr/bin/env bash
# Recovery only. Normal template launches use the cached runtime directly.
set -euo pipefail
runtime_dir=/workspace/casting-call-runtime/ollama-0.40.16
if [[ -x "$runtime_dir/bin/ollama" ]]; then
  echo 'Pinned Ollama runtime already exists.'
  exit 0
fi
command -v zstd >/dev/null || { apt-get update -qq; apt-get install -y -qq zstd; }
archive_path=$(mktemp /tmp/ollama-0.40.16.XXXXXX.tar.zst)
trap 'rm -f "$archive_path"' EXIT
curl -fL --retry 3 https://github.com/ollama/ollama/releases/download/v0.40.16/ollama-linux-amd64.tar.zst -o "$archive_path"
printf '%s  %s\n' '87bfafb2acbc89b2e6a1be0a9043de6aa75fb450696f86bc426e65fc448f788d' "$archive_path" | sha256sum -c -
mkdir -p "$runtime_dir"
tar --zstd -xf "$archive_path" -C "$runtime_dir"
"$runtime_dir/bin/ollama" --version
