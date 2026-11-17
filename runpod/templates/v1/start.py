#!/usr/bin/env python3
"""Start the persistent Casting Call runtime; never download models or dependencies."""
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time
import urllib.request

RELEASE = Path(__file__).resolve().parent
WORKSPACE = Path('/workspace')
OLLAMA = WORKSPACE / 'casting-call-runtime/ollama-0.40.16/bin/ollama'
PYTHON = WORKSPACE / 'casting-call-venv/bin/python'
MODEL = os.environ.get('CASTING_CALL_MODEL', 'qwen3.5:9b')
TOKEN = os.environ.get('CASTING_CALL_API_TOKEN', '')
children = []
log_files = []
stopping = False


def announce(message):
    print(time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), message, flush=True)


def stop(signum=None, frame=None):
    global stopping
    stopping = True
    for child in reversed(children):
        if child.poll() is None:
            child.terminate()


def request(path, payload=None, timeout=10):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request('http://127.0.0.1:11434' + path, data=data,
                                 headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return json.load(response)


def main():
    if len(TOKEN) < 40 or TOKEN.startswith('{{'):
        raise RuntimeError('Supply CASTING_CALL_API_TOKEN (at least 40 characters) at deployment, preferably using a Runpod secret.')
    for required in [OLLAMA, PYTHON, RELEASE / 'casting_call_gateway.py', WORKSPACE / 'casting-call-models']:
        if not required.exists():
            raise RuntimeError('Required persistent file missing: ' + str(required) + '. Attach casting-call-model-storage at /workspace.')
    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGINT, stop)
    pod_id = os.environ.get('RUNPOD_POD_ID', 'local')
    logs = WORKSPACE / 'casting-call-logs' / pod_id
    logs.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env.update(OLLAMA_HOST='127.0.0.1:11434',
               OLLAMA_MODELS=str(WORKSPACE / 'casting-call-models'),
               OLLAMA_CONTEXT_LENGTH='8192', OLLAMA_NUM_PARALLEL='1',
               OLLAMA_KEEP_ALIVE='-1', CASTING_CALL_OLLAMA_URL='http://127.0.0.1:11434')
    # Ollama does not need the gateway credential or Runpod control-plane key.
    model_env = {k: v for k, v in env.items() if k not in ('CASTING_CALL_API_TOKEN', 'RUNPOD_API_KEY')}
    model_log = open(logs / 'ollama.log', 'a', buffering=1)
    log_files.append(model_log)
    model_process = subprocess.Popen([str(OLLAMA), 'serve'], env=model_env,
                                     stdout=model_log, stderr=subprocess.STDOUT)
    children.append(model_process)
    announce('Starting cached Ollama 0.40.16 runtime')
    deadline = time.monotonic() + 120
    while True:
        if stopping:
            return
        if model_process.poll() is not None:
            raise RuntimeError('Ollama exited during startup; see ' + str(logs / 'ollama.log'))
        try:
            names = [item.get('name') for item in request('/api/tags').get('models', [])]
            break
        except Exception:
            if time.monotonic() > deadline:
                raise RuntimeError('Ollama did not become ready in 120 seconds')
            time.sleep(1)
    if MODEL not in names:
        raise RuntimeError('Model is absent from persistent storage: ' + MODEL)
    announce('Warming cached model ' + MODEL)
    warm = request('/api/generate', {'model': MODEL, 'prompt': 'Say ready.',
                   'stream': False, 'think': False, 'keep_alive': -1,
                   'options': {'num_predict': 8}}, timeout=240)
    if warm.get('error') or not warm.get('done'):
        raise RuntimeError('Model warm-up did not complete')
    if stopping:
        return
    # The gateway only needs its own token, not the Runpod account key.
    env.pop('RUNPOD_API_KEY', None)
    gateway_log = open(logs / 'gateway.log', 'a', buffering=1)
    log_files.append(gateway_log)
    gateway = subprocess.Popen([str(PYTHON), '-m', 'uvicorn', 'casting_call_gateway:app',
        '--app-dir', str(RELEASE), '--host', '0.0.0.0', '--port', '8000', '--no-access-log'],
        env=env, stdout=gateway_log, stderr=subprocess.STDOUT)
    children.append(gateway)
    deadline = time.monotonic() + 45
    while True:
        if stopping:
            return
        if gateway.poll() is not None:
            raise RuntimeError('Gateway exited during startup')
        try:
            req = urllib.request.Request('http://127.0.0.1:8000/healthz',
                headers={'Authorization': 'Bearer ' + TOKEN})
            with urllib.request.urlopen(req, timeout=5) as response:
                health = json.load(response)
            if health.get('ok') and MODEL in health.get('allowed_models_loaded', []):
                break
        except Exception:
            pass
        if time.monotonic() > deadline:
            raise RuntimeError('Gateway did not become ready in 45 seconds')
        time.sleep(1)
    announce('CASTING_CALL_READY: model warm; authenticated gateway listening on port 8000')
    while not stopping:
        for child in children:
            if child.poll() is not None:
                raise RuntimeError('A service exited; shutting down its companion')
        time.sleep(1)


if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        announce('STARTUP_FAILED: ' + str(exc))
        sys.exit(1)
    finally:
        stop()
        for child in reversed(children):
            try:
                child.wait(timeout=10)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait(timeout=5)
        for log in log_files:
            log.close()
