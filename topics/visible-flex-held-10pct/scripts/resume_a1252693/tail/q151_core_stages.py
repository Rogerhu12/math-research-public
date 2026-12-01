"""Use both paid native installations and their stage data to certify each available complete finite deep disk."""
import argparse
import json
from pathlib import Path
import shutil
import sys

from q151_feedback_collar_stages import command,digest,read,rules

HERE=Path(__file__).resolve().parent
CONFIG='8269f46bb405ec999c17a462a305c7f2ad5e3d3a842bf96e0ac31499b061172d'


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,required=True)
    a=p.parse_args();r=a.root.resolve();science=r/'canonical-science';work=r/'deep-scratch'
    geo=r/'joint/ring-target-002/geometry-008.json'
    assert digest(geo)=='c915f8a843b67377461ac500c1b3b0681316d45d02a9f346afd794b31bbc10b1'
    certs=[c for c in (r/'template').rglob('certificate.json') if read(c).get('config_sha256')==CONFIG]
    assert len(set(map(digest,certs)))==1
    cert=certs[0];out=science/'continuous-cores';out.mkdir(parents=True,exist_ok=True)
    roots=list((r/'feedback').rglob('deep-00/root/verified-state.npz'))+list(work.glob('root10-*/verified-state.npz'))
    native=[r/'installed-eight',*work.glob('native10-*')]
    cuts=[*list((r/'feedback').rglob('deep-00/jets/jets.json')),science/'recovered-eight-jets/jets.json',work/'jets10/jets.json']
    statuses={}
    for depth,collar in [(8,science/'canonical8'),(10,work/'canonical10')]:
        row=collar/'return.json'
        if not row.exists():
            statuses[depth]={'available':False,'reason':'No fully bound canonical collar in the upstream stage.'}
            continue
        src=read(row)
        rt=[p for p in roots if p.is_file() and digest(p)==src['source_state']]
        nn=[p for p in native if (p/'binding.json').is_file() and digest(p/'binding.json')==src['native_binding']]
        jj=[p for p in cuts if p.is_file() and p.with_name('return.json').is_file() and read(p.with_name('return.json'))['saved_root']==src['source_state']]
        assert len(rt)==len(nn)==1 and len(jj)>=1 and len(set(map(digest,jj)))==1
        folder=out/f'depth-{depth}'
        def run(tool,*args):
            command(r,[sys.executable,'-u',HERE/tool,*args])
        folder.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(jj[0].with_name('return.json'),folder/'original-native-return.json')
        run('q151_core_circle_readback.py','--work',nn[0],'--root',rt[0].parent,'--cut-jets',jj[0],
            '--collar',collar,'--out',folder)
        result=folder/'continuous.json'
        run('q151_core_hull.py','--work',nn[0],'--circles',folder,'--collar',collar,'--geometry',geo,
            '--template-certificate',cert,'--out',result)
        splice=folder/'repaired-first-span.json'
        comparison=out/'depth-8/repaired-first-span.json'
        extra=['--compare',comparison] if depth==10 and comparison.is_file() else []
        run('q151_splice_first_span.py','--field',r/'joint/ring-target-002/field-008.npz','--geometry',geo,
            '--deep-frame',result,'--circles',folder,'--cut-jets',jj[0],'--work',nn[0],'--out',splice,*extra)
        z=read(result);statuses[depth]={'available':True,'repaired_first_span_sha256':digest(splice),'return_sha256':digest(result),
            'source_state':src['source_state'],'maxima':z['maxima'],'positive_horizontal_projection':z['positive_horizontal_projection']}
    if all(statuses[d]['available'] for d in (8,10)):
        vals=[read(out/f'depth-{d}/continuous.json') for d in (8,10)]
        for key in ('field','metric','fixed_cuff_bounds','exact_cut_B'):
            assert vals[0][key]==vals[1][key]
        statuses['comparison']={key:[v['maxima'][key]['upper'] for v in vals] for key in ('K','metric','radius_support','absolute_Z_support')}
    dest=out/'stages.json';dest.write_text(json.dumps(statuses,indent=2)+'\n')
    rules(r);print(json.dumps(statuses),flush=True)


if __name__=='__main__':
    main()
