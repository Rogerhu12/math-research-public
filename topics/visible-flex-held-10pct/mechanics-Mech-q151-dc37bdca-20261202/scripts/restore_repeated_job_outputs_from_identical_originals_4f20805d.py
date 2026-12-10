"""Use the first retained exact body for each cohort of identical small outputs."""
from hashlib import sha1,sha256
import json
from pathlib import Path
import re
from restore_exact_historical_material_body_aliases_4f20805d import (
    checked_path,read_complete,replace_original,require,signature,encoded)

TABLEREF=["results/runs/48573347852/extension-1-inspect-repeated-unmodified-material-input-and-search-bodies/output/exact_repeated_small_material_and_search_files.json",47916,"188f479c4f15f8f404ec1689e9ca1aaf38f57282c70802ade319117e9791ebeb","9cbe13ad8f5d9961d3f3f6f032156bce1d41f9b5"]
MODE='q151-identical-archived-field-outputs-v1'
SELECT=[[0,[0,1,2,3]],[1,[0,1,2,3,4,5,6,7,8,9,10,11]],[2,[0,1,2]],[3,[0,1,2,3,4]],[4,[0,1]],[5,[0,1,2,3]],[6,[0,1]],[7,[0,1,2,3,4,5,6,7,8,9,10,11]],[8,[0,1,2]],[9,[0]],[10,[0]],[11,[0,1]],[12,[0,1]],[13,[0,1,2,3,4,5,6,7,8]],[14,[0]],[15,[0,1,2]],[16,[0,1,2,3,4,5,6,7,8]],[17,[0,1,2]],[18,[0,1,2]],[19,[0]],[20,[0,1,2,3,4,5,6,7]],[21,[0,1,2,3,4,5,6,7]],[22,[0,1,2,3]],[23,[0,1,2,3]],[24,[0,1,2,3,4,5,6]],[25,[0]],[26,[0,1]],[27,[0,1,2,3,4,5]],[28,[0,1,2,3,4,5]],[29,[0,1,2]],[30,[0,1,2,3,4,5]],[31,[0,1,2]],[32,[0,1,2,3,4,5]],[33,[0,1,2,3]],[34,[0]],[35,[0,1,2]],[36,[0,1,2,3]],[37,[0,1]],[38,[0,1]],[39,[0,1,2,3]],[40,[0,1,2,3]],[41,[0,1]],[42,[0,1,2,3]],[43,[0,1]],[44,[0,1,2]],[45,[0,1,2]],[46,[0,1]],[47,[0,1,2]],[48,[0,1,2,3]],[49,[0]],[50,[0,1,2]],[51,[0,1,2]],[52,[0,1,2,3]],[53,[0,1,2,3]],[54,[0,1]],[55,[0,1]],[56,[0,1,2]],[57,[0,1]],[58,[0,1,2]],[59,[0,1,2]],[60,[0]],[61,[0]],[62,[0]],[63,[0]],[64,[0,1]],[65,[0]],[66,[0,1]],[130,[0,1]],[131,[0,1]],[132,[0,1]],[134,[0]],[135,[0,1]],[136,[0,1]],[137,[0,1]],[138,[0,1]],[139,[0,1]],[140,[0]],[141,[0]],[142,[0]],[143,[0]],[144,[0]],[145,[0]]]


def path(table,key):
    i,j=key
    relative=table['prefix'][i]+'/output/'+table['tail'][j]
    valid=re.fullmatch(table['pattern'],relative)
    require(valid and 0<int(valid[1])<=table['limit'] and '..' not in Path(relative).parts,
            'Different original job output')
    checked_path(relative)
    return relative


def restore(check_only=False):
    raw=read_complete(TABLEREF[0])
    require(signature(raw)==tuple(TABLEREF[1:]),'Changed exact-output list')
    table=json.loads(raw)
    require(table['source']=='58016580be6c7f68619d8750078a3a0cfa8f99b9' and table['limit']==48571347196,
            'Different input scope')
    checked=set()
    targets=set()
    work=[]
    for i,indices in SELECT:
        src,dests,n,blob,h=table['groups'][i]
        canonical=path(table,src)
        body=read_complete(canonical)
        expected=(n,h,blob)
        require(3400<n<100000 and signature(body)==expected,'Changed retained original '+canonical)
        checked.add(canonical)
        pointer=encoded(dict(canonical=canonical,restore=Path(__file__).name,schema=MODE,sha256=h))
        for which in indices:
            item=dests[which]
            target=path(table,item)
            require(item[1]==src[1] and target not in targets and target>canonical,'Changed destination')
            old=read_complete(target,allow_missing=True)
            require(old in (None,pointer,body),'Locally changed readback '+target)
            targets.add(target)
            if old!=body:
                work.append((target,old,body,expected))
    require(checked.isdisjoint(targets),'Alias chain')
    if not check_only:
        for row in work:
            replace_original(*row)
    return len(work)


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    print(restore(parser.parse_args().check))
