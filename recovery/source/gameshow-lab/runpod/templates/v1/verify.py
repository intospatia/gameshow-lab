#!/usr/bin/env python3
"""Synthetic checks only. Run inside the test Pod; no credentials are printed."""
import json
import os
from pathlib import Path
import time
import urllib.error
import urllib.request

token = os.environ['CASTING_CALL_API_TOKEN']
model = os.environ.get('CASTING_CALL_MODEL', 'qwen3.5:9b')
report = {'pod_id': os.environ['RUNPOD_POD_ID'], 'checks': [], 'passed': False}


def check(condition, name, **detail):
    report['checks'].append({'check': name, 'passed': bool(condition), **detail})
    if not condition:
        raise AssertionError(name)


def call(url, payload=None, credential=None):
    headers = {'Content-Type': 'application/json', 'User-Agent': 'CastingCall-Template-Check/1.0'}
    if credential is not None:
        headers['Authorization'] = 'Bearer ' + credential
    data = None if payload is None else json.dumps(payload).encode()
    request = urllib.request.Request(url, data=data, headers=headers)
    return urllib.request.urlopen(request, timeout=90)


try:
    for label, base in [('local', 'http://127.0.0.1:8000'),
                        ('public', 'https://' + report['pod_id'] + '-8000.proxy.runpod.net')]:
        for credential, suffix in [(None, 'missing token'), ('invalid-test-token', 'wrong token')]:
            try:
                with call(base + '/healthz', credential=credential) as response:
                    status = response.status
            except urllib.error.HTTPError as exc:
                status = exc.code
            check(status == 401, label + ' rejects ' + suffix, status=status)
        with call(base + '/healthz', credential=token) as response:
            data = json.load(response)
        check(data.get('ok') and model in data.get('allowed_models_loaded', []), label + ' authenticated health')
        payload = {'model': model, 'messages': [{'role': 'user',
            'content': 'Reply with exactly this text: CASTING_CALL_TEMPLATE_OK'}],
            'max_tokens': 40, 'temperature': 0, 'stream': False}
        start = time.monotonic()
        with call(base + '/v1/chat/completions', payload, token) as response:
            data = json.load(response)
        content = data['choices'][0]['message']['content']
        check('CASTING_CALL_TEMPLATE_OK' in content, label + ' JSON completion',
              seconds=round(time.monotonic() - start, 3), response=content)
        payload['stream'] = True
        start = time.monotonic()
        pieces, done, first = [], False, None
        with call(base + '/v1/chat/completions', payload, token) as response:
            check('text/event-stream' in response.headers.get('Content-Type', ''), label + ' SSE content type')
            for line in response:
                line = line.decode().strip()
                if not line.startswith('data: '):
                    continue
                value = line[6:]
                if value == '[DONE]':
                    done = True
                    break
                chunk = json.loads(value)
                for choice in chunk.get('choices', []):
                    text = choice.get('delta', {}).get('content') or ''
                    if text and first is None:
                        first = time.monotonic() - start
                    pieces.append(text)
        check(done and 'CASTING_CALL_TEMPLATE_OK' in ''.join(pieces), label + ' complete SSE response',
              first_text_seconds=round(first, 3) if first is not None else None,
              seconds=round(time.monotonic() - start, 3), response=''.join(pieces))
    with call('http://127.0.0.1:11434/api/ps') as response:
        loaded = json.load(response).get('models', [])
    gpu_model = next((item for item in loaded if item.get('name') == model), {})
    check(gpu_model.get('size_vram', 0) > 0, 'model resident on GPU', size_vram=gpu_model.get('size_vram'))
    report['passed'] = True
except Exception as exc:
    report['error'] = type(exc).__name__ + ': ' + str(exc)
finally:
    Path('/tmp/casting-call-template-verification.json').write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))
