"""Fold verified sparse H060 execution banks and earlier range archives in their native sequence."""
import argparse
from contextlib import ExitStack
import json
from pathlib import Path
from types import FunctionType,SimpleNamespace
from zipfile import ZipFile

import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
BASE=['scripts/fold_and_verify_registered_H060_F51_material_ranges_in_original_order_4f20805d.py','c5007358919f2a90a8139e69e072b1e33ee8721c2aba1aa2a4e2ee78ee9cd26a']
READER=['scripts/read_H060_F51_sparse_measured_spans_and_original_tile_banks_4f20805d.py','00b1c75bd63515c60f3891afe4023281749d733947d316b9e484611d788f6ed3']
original=io.module(BASE)
lanes=io.module(READER)
helper=lanes.helper
tiles=helper.tiles
SCHEMA=original.SCHEMA
ACTUAL,RESTORE=original.ACTUAL,original.RESTORE


def job(ref,p):
    return FunctionType(original.job.__code__,dict(original.job.__globals__,HERE=HERE))(ref,p)


def proof(row):
    record=io.doc(row['restore'])
    request=io.doc(record['reader'])
    if request['entry']!=READER:
        io.require('selected' not in row,'Unexpected selection on a previous contiguous prefix')
        here=HERE if request['entry']==[str(HERE.relative_to(io.BASE)),io.digest(HERE)] else original.HERE
        return FunctionType(original.proof.__code__,dict(original.proof.__globals__,HERE=here))(row)
    doc=io.doc(row['readback'])
    ref=io.signed(row['readback'])
    common=('reader','original_execution','original_step_conclusions','archive','physical_plan','physical_job',
            'parent','physical_inputs','inherited','original_stream_reference','coverage','accepted_steps_added')
    io.require(record['schema']==lanes.worker.SCHEMA+'/continued' and doc['schema']==lanes.worker.SCHEMA+'/readback'
               and request['physical_entry']==lanes.PHYSICAL and doc['archive_read_complete'] and
               doc['mathematical_trial_decision'] is None and doc['reader_material_integrations']==0 and
               all(doc[k]==record[k] for k in common) and record['readback']==[Path(row['readback'][0]).name,ref.stat().st_size,row['readback'][1]]
               and all(record[k]==request[k] for k in
                    ('archive','original_execution','original_step_conclusions','physical_plan','physical_job')),
               'Different authenticated original material lane')
    lo,hi=row['selected']
    io.require(type(lo) is type(hi) is int and any(l<=lo<hi<=r for l,r in record['coverage']),
               'Cannot fold beyond a genuinely measured contiguous interval')
    return dict(record,measured_range=[lo,hi],producer_manifest=doc['verified']['source_index'],
                lane_input=dict(readback=row['readback'],restore=row['restore'],verified=doc['verified']))


class OrderedInputs:
    def __init__(self,parent,sources):
        self.stack=ExitStack()
        try:
            self.open(parent,sources)
        except BaseException:
            self.stack.close()
            raise

    def open(self,parent,sources):
        self.parent=parent
        spans=[]
        evidence=[]
        reused={}
        for source in sources:
            if 'lane' not in source:
                legacy=self.stack.enter_context(tiles.TileReader(parent,[source]))
                spans.extend(legacy.spans);evidence.extend(legacy.sources)
                continue
            r=source['lane']
            arc=r['archive'];cache_key=(arc['archive_id'],arc['archive_sha256'])
            if cache_key in reused:
                all_spans,checks,previous=reused[cache_key]
                io.require(previous==r['lane_input'],'Conflicting readbacks for one physical lane')
            else:
                p=io.doc(r['reader'])
                plan,covered,sections=lanes.worker.load_sections(r['physical_plan'])
                z=self.stack.enter_context(ZipFile(source['path']))
                all_spans,checks=lanes.validated_spans(z,p,plan,sections,sections[0][1],source['execution'])
                io.require(checks==r['lane_input']['verified'] and checks['coverage']==r['coverage'] and
                           checks['verified_coverage']==covered,'Different actual verified lane contents')
                reused[cache_key]=(all_spans,checks,r['lane_input'])
            lo,hi=r['measured_range']
            count=0
            for m,view in all_spans:
                start=max(lo,m['first']);stop=min(hi,m['covered_stop'])
                if start>=stop:
                    continue
                offset=start-m['first']
                spans.append((dict(m,first=start,covered_stop=stop,files=m['files'][offset:offset+stop-start]),view))
                count+=stop-start
            io.require(count==hi-lo,'Incomplete selected bank coverage')
            evidence.append(dict(archive=arc,first=lo,covered_stop=hi,reader=r['reader'],
                                 readback=r['lane_input']['readback'],contents_sha256=checks['source_sha256']))
        spans.sort(key=lambda v:v[0]['first'])
        io.require(spans and all(a[0]['covered_stop']==b[0]['first'] for a,b in zip(spans,spans[1:])),
                   'Different global ordinal order, gap or repeated material')
        self.spans,self.sources=spans,evidence
        self.first=spans[0][0]['first'];self.stop=spans[-1][0]['covered_stop']

    def __enter__(self):
        return self

    def __exit__(self,*args):
        self.stack.close()


def build(ref,p,grid,output):
    # Keep the previously audited material reduction and its evidence. Only source access gains bank views.
    acquired={}
    def acquire(r,folder):
        arc=r['archive']
        if 'lane_input' not in r:
            return original.acquire(r,folder)
        key=(arc['archive_id'],arc['archive_sha256'])
        if key not in acquired:
            acquired[key]=original.acquire(r,folder)
        result=acquired[key]
        io.require(result['archive']==arc and result['manifest']==r['producer_manifest'],
                   'Conflicting official physical lane')
        return dict(result,lane=r)
    scope=dict(original.build.__globals__,HERE=HERE,proof=proof,job=job,acquire=acquire,
               tiles=SimpleNamespace(**dict(vars(tiles),TileReader=OrderedInputs)))
    return FunctionType(original.build.__code__,scope)(ref,p,grid,output)


def run(a):
    fn=FunctionType(original.run.__code__,dict(original.run.__globals__,HERE=HERE,job=job,build=build))
    return fn(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    args=parser.parse_args()
    try:
        run(args)
    except Exception as error:
        io.save(args.out/'H060_independent_range_aggregation_stop.json',dict(type=type(error).__name__,error=str(error),
                new_material_integrations=0))
        raise
