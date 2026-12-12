"""Shared resource monitor descriptions for historical JSON logs.

Every command, budget and result remains inline. To recover a complete
original log including its boilerplate, pass that log's path as the only
argument. The original JSON layout is retained byte for byte.
"""
import json
import sys
from pathlib import Path

SCOPES = [
    "Run one owned numerical command and record wait4 resource/exit status.\n\nThis is a small replacement for /usr/bin/time, absent in this environment.\nUsage: strong_resource_run.py --out resource.json -- python ...\nThe child inherits ordinary stdin/stdout/stderr; no solver behavior changes.\n",
    "Foreground owned-child wait4 and durable heartbeats, without a new session.\n\nThis separately identified lifecycle variant retains the original process group.\nOnly signals explicitly received by this supervisor are relayed to its Popen\nchild. It does not time out, restart, or modify numerical settings. It does not\nclaim any cause for earlier unknown signal9 terminations.\n"
]

def restore(b):
    ref = json.loads(b)['scope']
    if not ref.startswith("Resource command monitor, see resource_scope.py#"):
        return b
    description = SCOPES[int(ref.rsplit('#',1)[-1])]
    return b.replace(json.dumps(ref).encode(), json.dumps(description,ensure_ascii=False).encode(),1)

if __name__ == '__main__':
    sys.stdout.buffer.write(restore(Path(sys.argv[1]).read_bytes()))
