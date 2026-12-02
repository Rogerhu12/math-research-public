"""Reproduce this project's workflow archive from a public Git commit (requires PyYAML)."""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

import yaml


PROJECT = 'topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202'
WORKFLOW = re.compile(r'^\.github/workflows/mechanics-q151-(?:(.+)-)?(dc37bdca|7a71d21b)\.yml$')
PRIMARY = {
    '': ['run_refinement'],
    'controlled-trace': ['run_controlled_edge'],
    'convergence': ['run_held_ultrafine', 'held_preload_path'],
    'd150-45': ['run_d150_45_refinement'],
    'd150': ['run_held_d150'],
    'd150-fixed-b': ['solve_reference_d150'],
    'd150-release': ['run_d150_release'],
    'd45-next': ['continue_d45_faces'],
    'd45-replay-check': ['local_replay', 'run_d150_45_refinement'],
    'd90-e192': ['extend_controlled_d90'],
    'final': ['run_final_checks'],
    'h150-45': ['continue_h150_45'],
    'h150-45-face-readback': ['check_h150_45_frozen'],
    'held-edge': ['run_controlled_edge'],
    'plot-torque': ['plot_report'],
    'reference-clamps': ['run_reference_clamps'],
    'reference-clamps-edge-check': ['crosscheck_reference_clamps_edge'],
    'reference-clamps-edge': ['refine_reference_clamps_edge'],
    'reference-clamps-preload': ['reference_clamps_preload'],
    'reference-clamps-radial': ['refine_reference_clamps_radial'],
    'reference-clamps-refine': ['refine_reference_clamps'],
    'spectrum': ['check_phase_spectrum'],
    'stationary': ['run_h150_polish'],
    'summary': ['build_summary'],
    'transverse': ['run_transverse_check'],
}


def build(repo, ref, dest):
    def git(*args):
        return subprocess.check_output(['git', '-C', str(repo), *args])

    commit = git('rev-parse', '--verify', ref + '^{commit}').strip().decode()
    entries = git('ls-tree', '-rz', commit, '--', '.github/workflows').split(b'\0')
    selected, records = {}, []
    for entry in filter(None, entries):
        meta, name = entry.decode().split('\t', 1)
        match = WORKFLOW.fullmatch(name)
        if not match:
            continue
        identifier = match.group(1) or ''
        mode, kind, oid = meta.split()
        if identifier not in PRIMARY or mode != '100644' or kind != 'blob':
            raise ValueError(f'Unexpected project entry: {name}')
        raw = git('cat-file', 'blob', oid)
        data = yaml.load(raw, Loader=yaml.BaseLoader)
        pushes = data['on']['push']['paths']
        if PROJECT.encode() not in raw or not pushes or any(
            p != name and not p.startswith(PROJECT + '/') for p in pushes
        ):
            raise ValueError(f'Could not confirm project ownership: {name}')
        primary = [s + '.py' for s in PRIMARY[identifier]]
        if any(s.encode() not in raw for s in primary):
            raise ValueError(f'Expected script absent in {name}')
        blob_hash = hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()
        if oid != blob_hash:
            raise ValueError(f'Git blob mismatch: {name}')
        selected[Path(name).name] = raw
        records.append(dict(originalPath=name, archivedPath=Path(name).name,
                            sessionSuffix=match.group(2), gitBlob=oid, sha256=hashlib.sha256(raw).hexdigest(),
                            bytes=len(raw), name=data['name'], triggers=data['on'], primaryScripts=primary))
    if len(records) != len(PRIMARY) or len(set(r['originalPath'] for r in records)) != len(PRIMARY):
        raise ValueError(f'Expected {len(PRIMARY)} workflows, found {len(records)}')
    dest.mkdir(parents=True, exist_ok=True)
    expected = {*selected, 'index.json', 'ARCHIVE.md', Path(__file__).name}
    extra = set(p.name for p in dest.iterdir()) - expected
    if extra:
        raise ValueError(f'Output contains unrelated files: {sorted(extra)}')
    for name, data in selected.items():
        (dest / name).write_bytes(data)
    index = dict(repository='Rogerhu12/math-research-public', sourceCommit=commit, project=PROJECT,
                 workflowCount=len(records), workflows=records)
    (dest / 'index.json').write_text(json.dumps(index, ensure_ascii=False, indent=2) + '\n')
    (dest / Path(__file__).name).write_bytes(Path(__file__).read_bytes())
    (dest / 'ARCHIVE.md').write_text(f"""# GitHub Actions 工作流归档

本目录保存本工程在公共仓库提交 `{commit}` 的 {len(records)} 份工作流原文。清单逐份记录原始路径、Git blob、SHA-256、字节数、触发条件和主要执行脚本。[查看完整清单](index.json)

历史求解请以工程[源清单](../SOURCE_MANIFEST.json)和对应 `results/runs/<run>/…/run.json` 中的数值源提交为准。在仓库根目录运行下面的命令即可查看该次执行所用的工作流。把 `SOURCE_SHA` 换成运行回执中的实际提交，把 `ORIGINAL_PATH` 换成清单中的原始路径。

```bash
git show SOURCE_SHA:ORIGINAL_PATH
```

重新生成同一归档需要 Git 和 PyYAML。在当前目录运行以下命令，目标使用一个单独目录。求解和实际场恢复命令见[复现说明](../REPRODUCE.md)。

```bash
python prepare_workflow_archive.py --repo "$(git rev-parse --show-toplevel)" --source {commit} --out /tmp/q151-workflow-check
```
""")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, required=True)
    parser.add_argument('--source', default='4ceb0a5d2070bc7b3352780d797f506f4acaae02', help='Git commit to freeze, default is the published snapshot.')
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    build(args.repo, args.source, args.out)
