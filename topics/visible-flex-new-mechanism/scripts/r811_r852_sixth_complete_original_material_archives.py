"""Authenticate R811-145 and R852-264 without running either original scientific driver."""
from collections import Counter
from contextlib import ExitStack
import hashlib
import json
import math
import struct
from unittest.mock import patch

from r796_fast_verified_reusable_cartesian_archive import OrderedOriginal
import r827_r850_r852_complete_three_native_return_archives as native

BASE=native.BASE
ROOTS811=('terminal.json','continuation.json','input-identity.json','cost.jsonl')
ROOTS852=native.ROOTS
original_analysis=native.analysis
original_receive=native.receive
check=native.check
plain=native.plain
pin=native.pin
read=native.read
WINDOW=4<<20
MAX_DIRECTORY=384<<20
CASES={
  "811": {
    "case": "r811",
    "count": 145,
    "source": {
      "run_id": 46303822746,
      "job_id": 141474546412,
      "head_sha": "d7b0cf65701d29eab1975af5334437a286a9760a",
      "naturally_completed_at": "2026-11-29T21:20:10Z",
      "expected_conclusion": "success",
      "artifact_id": 15329629330,
      "artifact_bytes": 76255673478,
      "artifact_sha256": "ec371776c0cc328b4a0ec1bb38398ebf2068229c2cd2e867119a71ce617fb048"
    },
    "request": "request-r811-fifth-complete-material-stencil-resume-20261129.json",
    "request_pin": {
      "bytes": 35322,
      "sha256": "a014b8aeb6c1d936fbc21da59694c69ded5fcf4a90bf0cc4dca522cc124d12b7"
    },
    "endpoint": "r811-actual145-complete-original-annulus-return-20261129.json",
    "published": {
      "bytes": 4386,
      "sha256": "31c7df5314ceacf9479a2fc62311cf578d8b8535956b4ecd58df574b39e671e9"
    },
    "provider": "r811-136-fifth-complete-material-checkpoint-20261129.json",
    "oldrun": "46286772477",
    "previous": 172838,
    "new_saved": 26589,
    "new_leaves": 98,
    "donors": 3,
    "identity": "177f8a31e2781f19b065d9a892366019263b73ee1032d74a340fda630e3d201b",
    "accepted": 0,
    "current": {
      "dtype": "<f8",
      "sha256": "efaef3795c48ad33bac4670b4c0ddc1a95cb712a09c5f110f8527140050eefc6",
      "shape": [
        3251
      ]
    },
    "next_pin": {
      "bytes": 219,
      "sha256": "f439fcb255a92edd329d20b1d3f568ef54bb1b05bba9398f40d037b5072887d7"
    },
    "leaf": "r811_current_complete_material_Householder_leaf"
  },
  "852": {
    "case": "r852",
    "count": 264,
    "source": {
      "run_id": 46305917202,
      "job_id": 141481088273,
      "head_sha": "75c2c8fe97b8189d68c082e8d85237e861505011",
      "naturally_completed_at": "2026-11-29T21:34:34Z",
      "expected_conclusion": "success",
      "artifact_id": 15330239818,
      "artifact_bytes": 46059886495,
      "artifact_sha256": "39d0a42d51cef4097ad11e11f09e62cfb855de0e9ae735446091959f5d0e651b"
    },
    "request": "request-r852-complete-252-source-and-unpaid-material-transaction-20261129.json",
    "request_pin": {
      "bytes": 57204,
      "sha256": "da2457eb9d07410757edb352f379d22fca6567dc62373180cd285d0a92a2986d"
    },
    "endpoint": "r852-actual264-complete-original-mixed-material-return-20261129.json",
    "published": {
      "bytes": 36443,
      "sha256": "dc5ab66889c35efb3f65e8be2c1a40e754d6c061480de4e33b83b77fc3feb562"
    },
    "provider": "r852-complete-252-material-provider-and-native-frontier-20261129.json",
    "oldrun": "46290924747",
    "previous": 292235,
    "new_saved": 109356,
    "new_leaves": 134,
    "donors": 5,
    "identity": "4707185094f1da9e0db2575f132c6e9fddc6402fbe8cad49766e783b0a61a03d",
    "accepted": 0,
    "current": {
      "dtype": "<f8",
      "sha256": "51755b7d9532c51e3d2b4386d2c18bf3fd7a455963a3ed2334fbcdb10bf3f2c6",
      "shape": [
        3854
      ]
    },
    "next_pin": {
      "bytes": 368,
      "sha256": "8a450a59e7687a3ce729157bbfa3f4487ad4a945c1f90d5b972981e868782fd1"
    },
    "leaf": "r852_true_all_column_Householder_leaf"
  }
}


class PagedDirectory(OrderedOriginal):
    def __init__(self,spec):
        choices=[cfg for cfg in CASES.values() if all(spec.get(k)==v for k,v in cfg['source'].items())]
        check(len(choices)==1,'paging requires exactly one registered original source')
        self.minimum_entries=choices[0]['previous']+choices[0]['new_saved']
        super().__init__(spec)
        try:self.locate()
        except BaseException:
            self.close()
            raise

    def locate(self):
        # The immutable upload uses one disk. Validate both the legacy footer and the ZIP64
        # locator/end record before admitting the central directory's one larger logical read.
        tail=min(self.length,65535+22)
        self.seek(self.length-tail)
        raw=super().read(tail)
        matches=[]
        for i in range(len(raw)-22,-1,-1):
            if raw[i:i+4]!=b'PK\x05\x06':continue
            sig,disk,start,n0,n1,sz32,off32,comment=struct.unpack_from('<4s4H2IH',raw,i)
            if i+22+comment==len(raw):matches.append((self.length-tail+i,disk,start,n0,n1,sz32,off32))
        check(len(matches)==1,'missing or ambiguous original end of central directory')
        end,disk,start,n0,n1,sz32,off32=matches[0]
        check(disk==start==0 and end>=76,'multi-disk or missing original ZIP64 footer')
        self.seek(end-20);sig,disk,off,disks=struct.unpack('<4sIQI',super().read(20))
        check(sig==b'PK\x06\x07' and disk==0 and disks==1 and 0<=off<=end-76,'invalid original ZIP64 locator')
        self.seek(off)
        sig,record,_,_,disk,start,first,all_entries,size,at=struct.unpack('<4sQ2H2I4Q',super().read(56))
        check(sig==b'PK\x06\x06' and disk==start==0 and off+12+record==end-20 and record==44 and
              first==all_entries and self.minimum_entries<=first<=1000000 and n0 in (65535,first) and n1 in (65535,first)
              and sz32 in (size,0xffffffff) and off32 in (at,0xffffffff) and at+size==off
              and 46*first<=size<=MAX_DIRECTORY,
              'different original directory geometry or unbounded directory')
        self.seek(at)
        check(super().read(4)==b'PK\x01\x02','invalid declared central header')
        self.directory_start=at;self.directory_size=size;self.directory_count=first
        self.directory_hash=None;self.directory_pages=0;self.seek(0)

    def read(self,size=-1):
        if (self.work is not None or self.pos!=getattr(self,'directory_start',None) or
                size!=self.directory_size or self.directory_hash is not None):
            return super().read(size)
        buf=bytearray();h=hashlib.sha256()
        while len(buf)<size:
            k=min(WINDOW,size-len(buf));piece=super().read(k)
            check(len(piece)==k,'short original directory page')
            h.update(piece);buf.extend(piece);self.directory_pages+=1
        self.directory_hash=h.hexdigest()
        return bytes(buf)

    def verify(self):
        check(self.work is not None and self.directory_hash is not None,'missing authenticated original directory')
        # These bytes are already within the same ordered whole-source stream. Reuse the
        # existing page cache, rechecking the original directory digest before the whole SHA.
        self.seek(self.directory_start);rest=self.directory_size;h=hashlib.sha256()
        while rest:
            k=min(WINDOW,rest);piece=super().read(k)
            check(len(piece)==k,'incomplete final ordered directory range');h.update(piece);rest-=k
        check(h.hexdigest()==self.directory_hash,'original directory and ordered bytes differ')
        result=super().verify()
        result['verified_directory']=dict(start=self.directory_start,bytes=self.directory_size,
            entries=self.directory_count,sha256=self.directory_hash,pages=self.directory_pages,
            maximum_logical_page=WINDOW,zip64_record_payload_bytes=44)
        return result



def archived_history(cfg,root,files,headers):
    prefix='previous-natural/'+cfg['oldrun']+'/'
    hist=root/prefix
    provider=read(BASE/cfg['provider'])
    fee=files[prefix+'cost.jsonl']
    if cfg['case']=='r811':
        roots=ROOTS811
        path=hist/'official-metadata-provider.json'
        report=read(path)
        rec=read(hist/'restored-checkpoint-receipt.json')
        check(pin(path)==provider['metadata_member'] and
              pin(hist/'completed-source-and-metadata.json')==pin(BASE/cfg['provider']) and
              pin(hist/'original-metadata-summary.json')==provider['printed_metadata_pin'] and
              pin(hist/'actual-original-request.json')==provider['scientific_request_pin']==report['source_request'] and
              pin(hist/'terminal.json')==provider['terminal_literal_pin']==report['source_terminal'] and
              pin(hist/'complete-original-member-index.json')==report['inventory'] and
              pin(hist/'all-original-cost-groups.json')==report['cost_groups'] and
              report['source']==provider['source'],'different original fifth R811 archive or metadata')
        index=read(hist/'complete-original-member-index.json')
        old={n:dict(bytes=v[0],sha256=v[1]) for n,v in read(hist/'all-original-member-hashes.json').items()}
        check(set(old)=={e['name'] for e in index if not e['name'].endswith('/')} and
              all(old[e['name']]['bytes']==e['bytes'] for e in index if not e['name'].endswith('/')) and
              all(old.get(n)==v for n,v in report['documents'].items()),
              'different original R811 directory or native documents')
        check(rec['verified_original_headers']==cfg['previous']==report['counts']['events']['saved'] and
              rec['archived_fees']==report['counts']['events'] and
              rec['total_paid_leaves']==report['total_leaves']==534 and
              rec['verified_whole_zip']['sha256']==provider['source']['artifact_sha256'] and
              rec['verified_whole_zip']['bytes']==provider['source']['artifact_bytes'] and
              rec['current']==report['current']==cfg['current'] and rec['old_science_evaluations']==0 and
              plain(rec['source_frontier'])==plain(report['exact_next'])==plain(provider['exact_next']) and
              fee==report['documents']['cost.jsonl'],'different literal previous R811 costs or payments')
        check(provider['unpaid_member'] not in old and provider['unpaid_member'] in headers,
              'previous R811 unstarted operand has no new original saved array')
        expected=[]
        entered=[]
        historical_open=report['retained_open_starts']
    else:
        roots=ROOTS852
        rec=read(hist/'exact-restart.json')
        path=hist/rec['provider_path']
        check(path.resolve().is_relative_to(hist.resolve()),'metadata outside archived history')
        report=read(path)
        check(pin(path)==rec['provider_member']==provider['metadata_member'] and
              pin(hist/'received-allocation.json')==pin(BASE/cfg['provider']) and
              pin(hist/'source-request.json')==provider['previous_request']==report['source_request'] and
              pin(hist/'published-native.json')==provider['original_terminal']==report['printed'] and
              rec['source']==provider['science']==report['source'] and
              rec['native_root']==report['native_roots'] and
              all(pin(path.parent/name)==v for name,v in report['appendices'].items()),
              'different original complete R852 archive or metadata')
        old=read(path.parent/'all-file-sha256.json')
        earlier=read(path.parent/'all-paid-native-headers.json')
        check(len(earlier)==cfg['previous'] and all(headers.get(n)==v for n,v in earlier.items()),
              'changed previous R852 semantic headers')
        del earlier
        check(rec['saved']==report['native_paid']==cfg['previous'] and rec['accepted']==cfg['accepted'] and
              rec['current']==cfg['current'] and rec['whole']['sha256']==provider['science']['artifact_sha256'] and
              rec['whole']['bytes']==provider['science']['artifact_bytes'] and
              plain(rec['next'])==plain(provider['original_exact_frontier']) and rec['science_evaluations']==0 and
              rec['physical_donors']==report['original']['donor_receipts'] and len(rec['physical_donors'])==5 and
              fee==rec['native_root']['cost.jsonl'],'different R852 full accounting, controls or five donors')
        expected=rec['original_outer_to_inner']+[[rec['next']['kind'],rec['next']['key']]]
        entered=read(hist/'verified-new-transaction-entry.json')
        guard=read(hist/'new-cost-boundary.json')
        check(guard['original']==fee and guard['bytes_after']==files['cost.jsonl']['bytes'] and
              plain(guard['observed'])==plain(entered) and plain(guard['expected'])==plain(expected) and
              plain([[e['kind'],e['key']] for e in entered])==plain(expected),'different R852 original entry guard')
        historical_open=rec['open_at_eof']
    check(sum(n.startswith('paid/') for n in old)==cfg['previous'] and
          all(files.get(prefix+n if n in roots else n)==v for n,v in old.items()),
          'missing or changed native predecessor member')
    prefixes=[]
    for p in root.glob('previous-natural/*/cost.jsonl'):
        native.prefix_equal(p,root/'cost.jsonl')
        prefixes.append([p.relative_to(root).as_posix(),pin(p)])
    check(prefix+'cost.jsonl' in {p for p,v in prefixes},'missing literal direct cost prefix')
    return dict(provider_member=provider['metadata_member'],original_cost=fee,complete_prior_files=len(old),
                prior_journal_prefixes=sorted(prefixes),previous_saved=cfg['previous'],
                expected_original_reentry=expected,actual_original_first_starts=entered,
                historical_open_starts=historical_open)


def analyze811(cfg,root,files,headers):
    term=read(root/'terminal.json')
    raw=(root/'terminal.json').read_bytes()
    cp=read(root/'continuation.json')
    inp=read(root/'input-identity.json')
    parent=read(root/'parent-natural-cost-and-unfinished-original.json')
    run=term['run'];ident=cfg['identity'];q=cp['q'];front=term['active_operation']
    check(raw==(BASE/cfg['endpoint']).read_bytes() and raw.endswith(b'\n') and not raw.endswith(b'\n\n') and
          native.binding(raw)==cfg['published'] and native.digest(plain(inp).encode())==term['input_identity']==ident and
          term['run']==str(cfg['source']['run_id'])+'-1' and term['error'] is None and
          term['reason']=='wall_clock_exact_next_unpaid' and not term['exact_whole_shell_and_all_time'] and
          term['accepted']==cp['accepted']==term['phase_index']==cp['index']==0 and cp['degree']==5 and
          cp['iteration']==0 and cp['model']=='R811 complete marked rings' and
          all(plain(cp[k])==plain(term[k]) for k in ('current','records','phase_order','mode','line')) and
          term['native_parent']==parent and parent['pending_q']['shape']==[3250] and
          inp['settings']['iterations']==8 and inp['settings']['level']==1 and len(inp['settings']['receipts'])==3,
          'different R811 scientific allocation, two control states or original checkpoint')
    vec=dict(dtype='<f8',shape=[len(q)],sha256=native.digest(struct.pack('<'+str(len(q))+'d',*q)))
    check(vec==cfg['current']==term['current']['q'] and front['run']==run and front['key'][5]==vec and
          type(front['key'][0]) is float and front['key'][0]==1.0 and native.binding(plain(front).encode())==cfg['next_pin'],
          'different R811 full control or exact unstarted column')
    history=archived_history(cfg,root,files,headers)
    counts=native.ledger(root/'cost.jsonl',ident,{n:v['bytes'] for n,v in files.items()},front,run)
    groups=counts.pop('groups')
    previous=read(root/'previous-natural'/cfg['oldrun']/'official-metadata-provider.json')
    totals=Counter(previous['counts']['events'])
    for event,bykind in counts['this_run'].items():totals[event]+=sum(bykind.values())
    for ev,tag in [('start','started_'),('saved','finished_')]:
        check(counts['this_run'][ev]=={k[len(tag):]:v for k,v in term['events'].items() if k.startswith(tag)},
              'R811 terminal and native ledger differ for '+ev)
    check(dict(totals)==counts['events'] and len(headers)==counts['events']['saved']==cfg['previous']+cfg['new_saved']
          and sum(counts['this_run']['saved'].values())==cfg['new_saved'] and
          counts['this_run']['saved'][cfg['leaf']]==cfg['new_leaves'] and
          counts['saved_by_kind'][cfg['leaf']]==534+cfg['new_leaves'],'different R811 measured operations or leaves')
    stack=[];trailing=[];nonsaved=[];first=None
    with (root/'cost.jsonl').open('rb') as stream:
        stream.seek(history['original_cost']['bytes'])
        for line in stream:
            row=json.loads(line);ev=row['event'];op=[row['kind'],row['key']]
            check(row['run']==run,'foreign R811 run in current journal tail')
            if ev=='start':
                if first is None:first=row
                stack.append(op);trailing=[]
            else:
                check(ev in ('deferred','failed','saved') and stack and plain(stack.pop())==plain(op),
                      'unmatched R811 charged transaction')
                for k,v in row.items():
                    if k.endswith('seconds'):
                        check(type(v) in (float,int) and math.isfinite(v) and v>=0,'invalid R811 elapsed fee')
                if ev=='deferred':trailing.append(op)
                else:trailing=[]
                if ev!='saved':nonsaved.append(row)
    return dict(current=vec,accepted=term['accepted'],native_cp_current=native.binding(plain(cp['current']).encode()),
                printed_current=native.binding(plain(term['current']).encode()),exact_next=front,
                original_outer_to_inner=list(reversed(trailing)),open_at_eof=stack,events=counts,history=history,
                original_first_new_start=first,angular_donor=parent,donor_receipts=inp['settings']['receipts']),groups,nonsaved


def context(case):
    stack=ExitStack()
    changes=dict(CASES=CASES,ROOTS=ROOTS811 if case=='811' else ROOTS852,
                 OrderedOriginal=PagedDirectory,archived_history=archived_history,
                 analysis=analyze811 if case=='811' else original_analysis)
    stack.enter_context(patch.multiple(native,**changes))
    return stack


def receive(case,out,payload=None,expected_tag=None):
    with context(case):
        return original_receive(case,out,payload=payload,expected_tag=expected_tag)


if __name__=='__main__':
    # The registered main writes its failure receipt even for a rejected archive.
    with patch.multiple(native,CASES=CASES,receive=receive):
        native.main()
