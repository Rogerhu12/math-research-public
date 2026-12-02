"""Restore the earned keep root and certify its finite cap without repeating the nonlinear solve."""
import argparse
from datetime import datetime, timezone
from fractions import Fraction
import gzip
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import shutil
import signal
import subprocess
import sys
import tarfile
import zipfile

HERE = Path(__file__).resolve().parent
OLD_REPO = Path('/home/runner/work/math-research-public/math-research-public')
OLD_TEMP = Path('/home/runner/work/_temp')
OLD_KEEP = OLD_TEMP/'null-native'
OLD_CENTER = OLD_TEMP/'center'
CENTER_SHA = 'f0d4232e8b749598ae26de0c06d0df9af48a3e1e4bbafbb16ff374e7d503c266'
CENTER_TAR = 'bb6973594e168b60265c2b29d5216165e4085a92bf94d35da0a29139d0c6f0d6'
KEEP_SHA = '9d823e866fc458dfc7e21b1e15a520b5cee46f8f69e254960238430727eba53f'
KEEP_TAR = '9a59d90af079339e3f7f89daa93a8bab5b41d7039e6ef708f8a6eac0ce7435b4'
KEEP_REPORT = 'df3c8a90fdd14b086c9a645f4b0553a03885ae1295150e21dbb5351e7898498c'
QUAD = '262a7ad68d46777b196572ee86de16824d463084911d5450ee91f9b6537b0b0e'
COLUMN = '6f845e4792ed9db073cfe7336edde6da06b2f2e99c2e1f45a5fd77815d933938'
CERT = 'e98632f7e8f5936ec09019210cb866ce930d1caa240328ab786b565cb33fe4dd'
TARGET = '40cb7457425512d435829f8e822e2bada07c0ccd9a74256e14f4702326a39d19'
CENTER_QUAD = 'e3d7a77cde9884ec5ee3844ffb007a7c9805bb40898f5373fe10d6d47c8cd44b'
CENTER_COLUMNS = '39f2f386da2114c5b3afe292df998ab501798ecd799f97461619e1060c23e799'
TEMPLATE = Path('template/unedited/pulse-0.13')


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def write(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix(path.suffix+'.tmp')
    tmp.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
    tmp.replace(path)


def inside(name):
    p=PurePosixPath(name)
    if not p.parts or p.is_absolute() or '..' in p.parts:
        raise ValueError(f'Invalid archive member {name}')
    return Path(*p.parts)


def map_path(target,scope,work,repo):
    target=Path(posixpath.normpath(str(target)))
    # The second job was rooted inside the old temp tree. Its new field and center
    # must be tested before the old temp fallback used by the first archive.
    aliases=[(OLD_KEEP,work/'null-native'),(OLD_CENTER,work/'center'),(OLD_REPO,repo)]
    if scope=='center':
        aliases.append((OLD_TEMP,work/'center'))
    for old,new in aliases:
        if target.is_relative_to(old):
            return new/target.relative_to(old)
    raise ValueError(f'Unregistered physical source path {target}')


def extract_archive(archive,destination,original,scope,work,repo):
    destination.mkdir(exist_ok=False,parents=True)
    links=[];names=set()
    # Install links only after regular files, so no archive member is written through a link.
    with tarfile.open(archive,'r|gz') as tf:
        for member in tf:
            rel=inside(member.name)
            if rel in names:
                raise ValueError(f'Duplicate member {rel}')
            names.add(rel)
            dst=destination/rel
            if member.isdir():
                dst.mkdir(parents=True,exist_ok=True)
                continue
            if member.issym() or member.islnk():
                target=Path(member.linkname)
                if not target.is_absolute():
                    base=original/rel.parent if member.issym() else original
                    target=base/target
                links.append((dst,map_path(target,scope,work,repo),member.islnk()))
                continue
            if not member.isfile():
                raise ValueError(f'Unsupported tar member {rel}')
            dst.parent.mkdir(parents=True,exist_ok=True)
            with tf.extractfile(member) as src,dst.open('xb') as out:
                shutil.copyfileobj(src,out,1<<20)
            dst.chmod(member.mode & 0o777)
    for dst,target,hard in links:
        if hard:
            continue
        dst.parent.mkdir(parents=True,exist_ok=True)
        dst.symlink_to(os.path.relpath(target,dst.parent))
    remaining=[(dst,target) for dst,target,hard in links if hard]
    while remaining:
        later=[]
        for dst,target in remaining:
            if not target.is_file():
                later.append((dst,target))
                continue
            dst.parent.mkdir(parents=True,exist_ok=True);os.link(target,dst)
        if len(later)==len(remaining):
            raise FileNotFoundError(f'Unresolved archive hardlink {later[0]}')
        remaining=later
    return dict(members=len(names),links=len(links))


def package(work,repo,case):
    center=case=='center'
    zipped=work/(case+'-paid.zip')
    zipsha=CENTER_SHA if center else KEEP_SHA
    measured=digest(zipped)
    assert measured==zipsha,(case,'ZIP',measured,zipsha)
    inner='center-checkpoint.tgz' if center else 'checkpoint-columns.tgz'
    report='checkpoint-report.json' if center else 'checkpoint-columns.json'
    destination=work/('center' if center else 'null-native')
    with zipfile.ZipFile(zipped) as zipf:
        outside=zipf.read(report)
        tar_path=work/(case+'-checked.tgz')
        with zipf.open(inner) as src,tar_path.open('xb') as out:
            shutil.copyfileobj(src,out,1<<20)
    tarsha=digest(tar_path)
    expected=CENTER_TAR if center else KEEP_TAR
    assert tarsha==expected,(case,'inner archive',tarsha,expected)
    if not center:
        assert hashlib.sha256(outside).hexdigest()==KEEP_REPORT
    header=json.loads(outside)
    oldroot=OLD_TEMP if center else OLD_KEEP
    assert Path(header['original_root'])==oldroot
    extra=extract_archive(tar_path,destination,oldroot,case,work,repo)
    assert outside==(destination/report).read_bytes()
    for name,token in header['small_receipts'].items():
        check=destination/inside(name)
        assert digest(check)==token, name
    if center:
        assert digest(destination/'strong-columns/receipt.json')==CENTER_COLUMNS
        assert digest(destination/'strong-quad-native/result.json')==CENTER_QUAD
    else:
        assert header['phase']=='columns' and header['target']==TARGET and header['parent_center_artifact']=='15589554169'
    tar_path.unlink()
    zipped.unlink()
    return dict(zip=zipsha,inner=tarsha,report=digest(destination/report),small_receipts=len(header['small_receipts']),**extra)


def verify(work,repo):
    earned=work/'null-native';view=earned/'quad';native=view/'native';center=work/'center'
    field=earned/'annulus/field-001.npz';geom=field.with_name('geometry-001.json')
    root=read(view/'result.json');columns=read(earned/'columns/receipt.json')
    assert digest(view/'result.json')==QUAD and digest(earned/'columns/receipt.json')==COLUMN
    assert root['field']==columns['field']==digest(field) and root['geometry']==columns['geometry']==digest(geom)
    assert root['metric']==columns['metric'] and root['root']==columns['native_root']
    assert root['outer']==columns['actual_outer'] and root['cut']==columns['true_cut']
    assert root['reentry']['accepted'] and max(root['original_blocks'].values())<1e-9
    checks={'root/verified-state.npz':'root','root/node-tangents.npz':'tangents','root/return.json':'quad_return',
            'final-wire/004.input':'input','final-wire/004.output':'output','final-wire/004.output.parallel.json':'FJ_receipt',
            'native/binding.json':'binding','native/batch':'binary','native/native/native-manifest.json':'source_native',
            'independent-cut/boundary.npz':'cut','outer/outer-dn.npz':'outer','outer/outer-dn.json':'outer_report'}
    for name,key in checks.items():
        assert digest(view/name)==root[key],name
    qr=read(view/'root/return.json');fj=read(view/'final-wire/004.output.parallel.json')
    assert qr['verified'] and qr['mantissa_precision_bits']==113 and qr['modes']==32 and qr['stages']==1152
    assert fj['success'] and fj['with_jacobian'] and fj['all_original_stage_payloads_verified'] and fj['stages']==1152
    assert fj['original_input']['sha256']==root['input']==qr['final_original_input']
    assert fj['complete_output']['sha256']==root['output']==qr['final_original_output']
    assert qr['native_binding']==root['binding'] and qr['source_root']==root['original_state_bundle']
    assert digest(earned/'native/root/verified-state.npz')==qr['source_root']
    stage=native/'native-fields/static-metadata.json.gz'
    assert qr['reference_stage_metadata']==digest(stage)
    metadata=json.loads(gzip.decompress(stage.read_bytes()))
    static=digest(native/'native-fields/static-template.bin')
    assert static==metadata['template']['sha256'] and len(metadata['stages'])==1152
    assert digest(native/'graph.json')==qr['native_graph']
    legacy=read(earned/'native/inputs.json')
    assert (legacy['field'],legacy['geometry'],legacy['metric'],legacy['target'])==(root['field'],root['geometry'],root['metric'],TARGET)
    assert legacy['prior']['result.json']==CENTER_QUAD
    inputs=legacy['sources'];dirs={'factory':center/'factory/bundle/topics/visible-flexible-closed-surface',
                                  'chord':center/'source-work/chord-source','template':center/TEMPLATE}
    for tag,directory in dirs.items():
        for name,token in inputs[tag].items():
            assert digest(directory/inside(name))==token,(tag,name)
    manifest=read(native/'native/native-manifest.json')
    verified=0
    for item in [*manifest['owned_sources'],*manifest['native_files'].values()]:
        p=map_path(item['path'],'keep',work,repo)
        assert digest(p)==item['sha256'],p
        verified+=1
    first=read(native/'initial-export.json')
    first_file=native/'native-fields/0001-jac-input.bin'
    assert digest(first_file)==first['authenticated_original_first_input']
    assert first['stages']==1152
    core=native/'native/scripts/950f-tail-stage-core.mjs'
    port=native/'native/scripts/950f-tail-stage-port-v3.mjs'
    jet=native/'native/repro/source-root/topics/large-amplitude-twist-flex/scripts/f6tail_momentum_physical_jets.mjs'
    assert digest(jet)==inputs['chord']['repro/source-root/topics/large-amplitude-twist-flex/scripts/f6tail_momentum_physical_jets.mjs']
    cert=dirs['template']/'true-integrals/certificate.json'
    assert digest(cert)==CERT==inputs['template']['true-integrals/certificate.json']
    cut=read(view/'independent-cut/return.json');jret=read(view/'jets/return.json')
    assert cut['verified_nonlinear_deep'] and jret['verified'] and jret['saved_root']==cut['saved_root']==root['root']
    assert jret['boundary_sha256']==digest(view/'jets/boundary.npz')
    assert cut['boundary_sha256']==root['cut'] and root['field']==cut['field']==jret['field']
    assert root['metric']==cut['metric']==jret['metric']
    return dict(field=root['field'],metric=root['metric'],geometry=root['geometry'],quad=QUAD,columns=COLUMN,
                sources_15589554169={k:len(inputs[k]) for k in dirs},native_manifest_files=verified,
                verified_view={name:root[key] for name,key in checks.items()},static_metadata=digest(stage),
                static_template=static,authenticated_first_input=digest(first_file),original_root=qr['source_root'],native_graph=qr['native_graph'],
                root_input_fingerprint=qr['original_fingerprint'],template_certificate=CERT,
                native_core=digest(core),native_port=digest(port),momentum_physical_jet_evaluator=digest(jet),
                original_cut_jets=digest(view/'jets/jets.json'),cut_return=digest(view/'independent-cut/return.json'))


def watched(cmd,out):
    from fresh_return_pipeline import refresh_rules
    refresh_rules()
    proc=subprocess.Popen(cmd,start_new_session=True)
    try:
        while True:
            try:
                code=proc.wait(timeout=1500)
                break
            except subprocess.TimeoutExpired:
                refresh_rules()
    finally:
        if proc.poll() is None:
            os.killpg(proc.pid,signal.SIGTERM)
            try:proc.wait(timeout=10)
            except subprocess.TimeoutExpired:os.killpg(proc.pid,signal.SIGKILL)
    refresh_rules()
    if code:raise subprocess.CalledProcessError(code,cmd)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--work',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    p.add_argument('--phase',choices=('restore','annulus','core','all','archive'),required=True)
    p.add_argument('--checkpoint',choices=('restore','annulus','core','all'))
    a=p.parse_args();work=a.work.resolve();out=a.out.resolve();out.mkdir(exist_ok=True,parents=True)
    repo=Path(os.environ.get('GITHUB_WORKSPACE',HERE.parents[3])).resolve()
    if a.phase=='archive':
        assert a.checkpoint
        folder=work/'keep-cap-archives'/a.checkpoint;folder.mkdir(parents=True,exist_ok=True)
        tar=folder/'keep-cap.tgz'
        subprocess.run(['tar','-czf',str(tar),'-C',str(out),'.'],check=True)
        receipts={str(path.relative_to(out)):digest(path) for path in out.rglob('*.json') if path.is_file()}
        write(folder/'checkpoint.json',dict(phase=a.checkpoint,created=datetime.now(timezone.utc).isoformat(),
            artifact_15604015282=KEEP_SHA,artifact_15589554169=CENTER_SHA,archive=digest(tar),json_receipts=receipts,
            stage_complete=(out/('completed-'+a.checkpoint+'.json')).is_file()))
        return
    if a.phase=='restore':
        from fresh_return_pipeline import refresh_rules
        refresh_rules()
        archives={}
        for name in ('center','keep'):
            archives[name]=package(work,repo,name)
            write(out/('restored-'+name+'.json'),archives[name])
        result=verify(work,repo)
        write(out/'sources.json',dict(archives=archives,**result))
    else:
        source=read(out/'sources.json');assert source['quad']==QUAD and source['archives']['keep']['inner']==KEEP_TAR
        ring=work/'null-native/annulus'
        cmd=[sys.executable,'-u',str(HERE/'complete_affine_cap.py'),'--field',str(ring/'field-001.npz'),
            '--geometry',str(ring/'geometry-001.json'),'--out',str(out),'--phase',a.phase,'--curvature-sub','3','--quarter','1024']
        if a.phase!='annulus':
            cmd+=['--native',str(work/'null-native/quad'),'--template-certificate',str(work/'center'/TEMPLATE/'true-integrals/certificate.json')]
        if a.phase=='all':cmd+=['--pole-height','6/5']
        watched(cmd,out)
        if a.phase=='all':
            c=read(out/'cap.json');placed=read(out/'placed-cap.json')
            assert c['input']==source['verified_view']['final-wire/004.input'] and c['output']==source['verified_view']['final-wire/004.output']
            assert c['field']==source['field'] and c['metric']==source['metric'] and c['template_certificate']==CERT
            assert placed['cap']==digest(out/'cap.json')
            gates=dict(metric=Fraction(c['metric_upper'])<Fraction(1,10**6),
                       curvature=Fraction(c['K_upper'])<Fraction(335,100),
                       support=Fraction(placed['direct_support_lower'])>Fraction(100,335),
                       two_jet=all(c[k] for k in ('left_vertical_twojet','right_vertical_twojet','physical_radial_jet')))
            write(out/'finite-cap-gates.json',dict(field=c['field'],root=c['root'],cap=digest(out/'cap.json'),gates=gates,
                metric=c['metric_upper'],curvature=c['K_upper'],support=placed['direct_support_lower'],
                scope='Complete finite keep polar disk in its own placement. The measured outer shoulder seam remains a separate condition.'))
            if not all(gates.values()):
                raise ArithmeticError('Returned finite cap missed a listed gate; its original numbers are archived')
    write(out/('completed-'+a.phase+'.json'),dict(phase=a.phase,stage_source=digest(Path(__file__)),cap_driver=digest(HERE/'complete_affine_cap.py')))


if __name__=='__main__':main()
