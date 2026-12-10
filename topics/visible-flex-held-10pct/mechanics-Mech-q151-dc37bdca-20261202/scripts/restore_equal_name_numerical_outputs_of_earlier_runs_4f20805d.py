"""Reinstall equal named historical outputs from complete tracked originals."""
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import re
import restore_exact_historical_material_body_aliases_4f20805d as original

check=original.require
CENSUS=['results/runs/48609731948/extension-1-match-complete-same-name-outputs-of-prior-shell-steps/output/same_name_distinct_shell_runs_exact_outputs.json',94938,'4c27f0b64f0c2a801407db886614b7468473b7b39e5186ca25344b33b31dcc1e','ce75b1f5db8454365a34177f727ff4472b9b607e']
SCHEMA='q151-complete-equal-output-v1'
PATTERN=re.compile(r'results/runs/([1-9][0-9]*)/extension-[1-9][0-9]*-[A-Za-z0-9._-]+/output/(?:[A-Za-z0-9._-]+/){0,14}[A-Za-z0-9._-]+\.json')


def checked_groups():
    check(sha256(Path(original.__file__).read_bytes()).hexdigest()=='191f86abfb64ae9852177c2a95f5404bdc1bca4e0884f5eda353dc6756ef1dc3',
          'Different original restoration functions')
    data=original.read_complete(CENSUS[0])
    check(original.signature(data)==tuple(CENSUS[1:]),'Different comparison of ordinary files')
    report=json.loads(data)
    check(report['source_commit']=='26b96bbe040dcee0ffa5c2e6ea166708aba606c2'
          and report['schema']=='q151-same-leaf-completed-output-candidates-v1/result'
          and report['enumeration']['path_pattern']==PATTERN.pattern,'Different source tree or path scope')
    table=report['selection']
    def path(ref):
        p=table['directory_prefixes'][ref[0]]+'/'+table['material_tails'][ref[1]]
        m=PATTERN.fullmatch(p)
        check(m and int(m[1])<=48570000000 and 'material_fields' not in PurePosixPath(p).parts,
              'Out of scope numerical output path')
        original.checked_path(p)
        return p
    seen=set()
    groups=[]
    for row in table['groups'][:80]:
        source=path(row['canonical'])
        targets=[path(r) for r in row['aliases']]
        check(source not in seen and len(set(targets))==len(targets)>0 and
              all(t not in seen and t!=source and PurePosixPath(t).name==PurePosixPath(source).name
                  for t in targets),'Repeated or chained member')
        seen.update([source,*targets])
        sig=(row['bytes'],row['sha256'],row['git_blob'])
        body=original.read_complete(source)
        check(original.signature(body)==sig,'Changed canonical body '+source)
        pointer=original.encoded(dict(schema=SCHEMA,canonical=source,sha256=sig[1]))
        groups.append((body,sig,targets,pointer))
    check(len(groups)==80 and len(seen)==175 and
          sum(len(body)*len(targets) for body,_,targets,_ in groups)==825126,'Different closed output set')
    return groups


def restore():
    pending=[]
    for body,sig,targets,pointer in checked_groups():
        for t in targets:
            old=original.read_complete(t)
            check(old in (body,pointer),'Unexpected output at '+t)
            if old!=body:pending.append((t,pointer,body,sig))
    for job in pending:original.replace_original(*job)
    return len(pending)


if __name__=='__main__':
    print(json.dumps(dict(verified=95,restored=restore())))
