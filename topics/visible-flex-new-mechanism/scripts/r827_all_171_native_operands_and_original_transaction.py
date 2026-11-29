"""Receive the entire R827 allocation 171, including the original 161 checkpoint and every paid member."""
import hashlib
import struct
from unittest.mock import patch
from r796_fast_verified_reusable_cartesian_archive import OrderedOriginal
import r827_r850_r852_complete_three_native_return_archives as native

BASE=native.BASE
read=native.read
pin=native.pin
plain=native.plain
check=native.check
CASES={"827":{
    "case": "r827",
    "count": 171,
    "source": {
        "run_id": 46305917427,
        "job_id": 141481089147,
        "head_sha": "75c2c8fe97b8189d68c082e8d85237e861505011",
        "naturally_completed_at": "2026-11-29T21:36:44Z",
        "expected_conclusion": "success",
        "artifact_id": 15330821982,
        "artifact_bytes": 75083721901,
        "artifact_sha256": "248ef4fe06ce56e40c45c29dd5fab1f13dee01dffcb0d29023de4d0da1afb36f"
    },
    "request": "request-r827-complete-161-source-and-unpaid-material-transaction-20261129.json",
    "request_pin": {
        "bytes": 41501,
        "sha256": "07582fccfa064ab13d24f9b71e2c8b835baad54a41d9b2b86d78d5661c3139a2"
    },
    "endpoint": "r827-actual171-complete-original-source-speed-return-20261129.json",
    "published": {
        "bytes": 5581,
        "sha256": "424ea2159c570939b8f60f8d8a10ff8bed97ff37b230826736686842ccebad06"
    },
    "provider": "r827-complete-161-material-provider-and-native-frontier-20261129.json",
    "oldrun": "46290924758",
    "previous": 91278,
    "new_saved": 35139,
    "new_leaves": 44,
    "donors": 3,
    "identity": "8b08b2c1789b944f2b970f2b947e23d9e9276f473a6f650cef004c2aa506b24e",
    "accepted": 1,
    "current": {
        "dtype": "<f8",
        "sha256": "b07e50bd73644063ba2da890d7047e59fef4e32116bdba5ce32ee071712e27d7",
        "shape": [
            3269
        ]
    },
    "next_pin": {
        "bytes": 442,
        "sha256": "ca5fee91e78a43831cd3dd27bce31a7ae3c3629975d1a4045804422bcfd2391e"
    },
    "leaf": "r827_true_all_column_Householder_leaf"
}}
WINDOW=4<<20
MAX_DIRECTORY=384<<20
upstream_receive=native.receive
upstream_analysis=native.analysis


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
    roots=native.ROOTS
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
          'different original complete R827 archive or metadata')
    old=read(path.parent/'all-file-sha256.json')
    earlier=read(path.parent/'all-paid-native-headers.json')
    check(len(earlier)==cfg['previous'] and all(headers.get(n)==v for n,v in earlier.items()),
          'changed previous R827 semantic headers')
    del earlier
    check(rec['saved']==report['native_paid']==cfg['previous'] and rec['accepted']==cfg['accepted'] and
          rec['current']==cfg['current'] and rec['whole']['sha256']==provider['science']['artifact_sha256'] and
          rec['whole']['bytes']==provider['science']['artifact_bytes'] and
          plain(rec['next'])==plain(provider['original_exact_frontier']) and rec['science_evaluations']==0 and
          rec['physical_donors']==report['original']['donor_receipts'] and len(rec['physical_donors'])==3 and
          fee==rec['native_root']['cost.jsonl'],'different R827 full accounting, controls or three donors')
    expected=rec['original_outer_to_inner']+[[rec['next']['kind'],rec['next']['key']]]
    entered=read(hist/'verified-new-transaction-entry.json')
    guard=read(hist/'new-cost-boundary.json')
    check(guard['original']==fee and guard['bytes_after']==files['cost.jsonl']['bytes'] and
          plain(guard['observed'])==plain(entered) and plain(guard['expected'])==plain(expected) and
          plain([[e['kind'],e['key']] for e in entered])==plain(expected),'different R827 original entry guard')
    historical_open=rec['open_at_eof']

    expected_marker=provider['complete_published_marker']
    marker_path=hist/'complete-original-metadata'/'published-full-metadata-marker.json'
    check(pin(marker_path)=={k:provider['published_metadata'][k] for k in ('bytes','sha256')} and
          plain(read(marker_path))==plain(expected_marker) and
          expected_marker['all_leaves']==report['original']['events']['saved_by_kind'][cfg['leaf']] and
          expected_marker['all_leaves']==1607 and
          plain(expected_marker['exact_next'])==plain(rec['next']) and
          rec['metadata_allocation']==provider['metadata'] and rec['source_request']==provider['previous_request'],
          'different full predecessor marker, source or metadata allocation')
    payoff=read(BASE/cfg['request'])['scope']['actual_current_accepted']
    check(files[payoff['member']]==payoff['pin']==old[payoff['member']] and
          payoff['accepted']==cfg['current'] and payoff['original']!=payoff['accepted'],
          'changed saved original physical step or accepted control')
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

def analyze(cfg,root,files,headers):
    actual,groups,other=upstream_analysis(cfg,root,files,headers)
    term=read(root/'terminal.json')
    parent=term['parents']['angular']
    rq=read(BASE/cfg['request'])
    payoff=rq['scope']['actual_current_accepted']
    key=actual['exact_next']['key']
    check(term['current']['iteration']==1 and term['current']['phase']==1.0 and
          payoff['four_rms']==term['current']['rms'] and payoff['four_max']==term['current']['maximum'] and
          actual['events']['saved_by_kind'][cfg['leaf']]==1607+cfg['new_leaves'] and
          parent['pending_q']['shape']==[3250] and plain(parent['active_operation'])==plain(rq['scope']['independent_original_R805_next']) and
          key[4]==actual['current'] and key[5:8]==[57,64,[108,120]] and
          key[8]['shape']==[6] and key[9]['shape']==[55] and key[10] is False,
          'different original accepted control, angular donor or row frontier')
    actual['original_paid_step']=payoff
    return actual,groups,other


def receive(case,out,payload=None,expected_tag=None):
    with patch.multiple(native,CASES=CASES,OrderedOriginal=PagedDirectory,analysis=analyze,archived_history=archived_history):
        return upstream_receive(case,out,payload,expected_tag)


if __name__=='__main__':
    with patch.multiple(native,CASES=CASES,receive=receive):
        native.main()
