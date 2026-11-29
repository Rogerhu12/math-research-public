"""R805 paid-five endpoint: all original JSON documents, costs and full ZIP directory."""
import argparse
from collections import Counter
import json
import os
from pathlib import Path
import struct
import time
from zipfile import ZipFile
from r754_ranged_zip import REPO, RangedArchive, api
from r827_r829_complete_natural_records import (
    check,plain,digest,binding,inventory,copy_member,ledger,prefix_equal
)

SOURCE=dict(run_id=46246018695,job_id=141293231383,
    head_sha="fb42b774a0c58ac14b612f723488d5164b6bef48",
    naturally_completed_at="2026-11-29T10:33:11Z",expected_conclusion="success",
    artifact_id=15306896741,artifact_bytes=79766224370,
    artifact_sha256="7790b6bb1d498e85ca1ac7835683053e850fea83549a452bf1b9d3ac8cf1ae61")
IDENTITY="d69eae2dad45cb74890b24ffbd8bc53e16b8e51069d95d73edca7381a9a2eebf"
CURRENT_Q="1c81db8d261c19532bdd2c1274c9961ce50b10717e6bf2f697586c0a1658ba0a"
STDOUT=dict(bytes=4100,sha256="166ee63903beeda53e5e72031ad7406a81dbaf5221fbbfa581ce4c63956385b0")
REQUEST93="topics/visible-flex-new-mechanism/computations/request-r805-paid3-complete-original-merge-resume-20261129.json"
REQUEST84="topics/visible-flex-new-mechanism/computations/request-r805-paid1-original-Cartesian-block-resume-20261129.json"
PINS={
    REQUEST93:dict(bytes=19968,sha256="736b9f1e47e1bef2fe194143e7e3a6a1e95ff2401f42c095087527c35d772047"),
    REQUEST84:dict(bytes=17060,sha256="18e48f140ad9f6f36393471b16d609d9d9dc6f22f5259e348a87b9fe7cc681fd")
}
ROOT=("terminal.json","continuation.json","input-identity.json","cost.jsonl")


def exact_state(docs,idx):
    raw=(docs/"terminal.json").read_bytes()
    check(raw.endswith(b"\n") and binding(raw[:-1])==STDOUT,"different complete terminal")
    end=json.loads(raw)
    state=json.loads((docs/"continuation.json").read_bytes())
    inp=json.loads((docs/"input-identity.json").read_bytes())
    check(digest(plain(inp).encode())==end["input_identity"]==IDENTITY,
          "different original scientific identity")
    check(end["run"]=="46246018695-1" and end["accepted"]==state["accepted"]==5
          and end["phase_index"]==state["index"]==0 and end["error"] is None
          and end["reason"]=="wall_clock_with_exact_next_unpaid_operation"
          and end["checked_geometry_count"]==0 and state["model"]=="R805 opposite angular material"
          and end["current"]==state["current"],"different native progress")
    q=state["q"]
    sig=dict(dtype="<f8",shape=[3250],sha256=CURRENT_Q)
    check(len(q)==3250 and digest(struct.pack("<3250d",*q))==CURRENT_Q
          and end["current"]["q"]==sig and end["current"]["finite_fit"] is False
          and (end["current"]["degree"],end["current"]["phase"],end["current"]["iteration"])==(5,1.0,5)
          and state["degree"]==5 and state["iteration"]==5
          and inp["settings"]["iterations"]==8 and inp["settings"]["level"]==1,
          "different original full physical field or solver settings")
    pending=end["active_operation"]
    expected=dict(run=end["run"],kind="r805_entire_new_two_half_householder_leaf",
       key=[1.0,5,1,"train",1,sig,2303136,3250,6,55,666,672,110,165])
    check(plain(pending)==plain(expected),"different exact unpaid complete leaf")
    sizes={r["name"]:r["bytes"] for r in idx}
    cost=ledger(docs/"cost.jsonl",IDENTITY,sizes,pending,end["run"])
    finished={k[len("finished_"):]:v for k,v in end["events"].items() if k.startswith("finished_")}
    check(cost["this_run"].get("saved",{})==finished,"complete new saved counts differ")
    check(finished["r805_entire_new_two_half_householder_leaf"]==1892
          and finished["r805_new_two_half_augmented_householder_merge"]==1782
          and finished["r805_full_untruncated_signed_material_jacobian_spectra"]==2,
          "different current complete operators")
    prior={}
    for row in idx:
        p=Path(row["name"])
        if len(p.parts)==3 and p.parts[0]=="previous-natural" and p.parts[1].isdigit() and p.name=="cost.jsonl":
            par=docs/p.parent
            prior_input=json.loads((par/"input-identity.json").read_bytes())
            check(digest(plain(prior_input).encode())==IDENTITY,"different prior scientific namespace")
            prefix_equal(docs/p,docs/"cost.jsonl")
            prior[row["name"]]=binding((docs/p).read_bytes())
    check("previous-natural/46222193173/cost.jsonl" in prior
          and "previous-natural/46216107431/cost.jsonl" in prior,
          "missing original complete paid-three and earlier byte prefixes")
    return end,cost,prior


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--out",required=True,type=Path)
    a=parser.parse_args()
    check(os.environ.get("GITHUB_ACTIONS")=="true" and
          os.environ.get("GITHUB_REPOSITORY","").lower()==REPO.lower(),"public metadata only")
    requests={}
    for path,pin in PINS.items():
        raw=Path(path).read_bytes()
        check(binding(raw)==pin,"different original actual request")
        requests[path]=json.loads(raw)
    old,new=requests[REQUEST84],requests[REQUEST93]
    check(len(old["source_sha256"])==84 and len(new["source_sha256"])==93 and
          all(new["source_sha256"].get(k)==v for k,v in old["source_sha256"].items()),
          "lost original complete scientific input")
    for kind,key in (("runs","run_id"),("jobs","job_id")):
        with api("/actions/"+kind+"/"+str(SOURCE[key])) as stream:
            doc=json.load(stream)
        check(doc["status"]=="completed" and doc["conclusion"]=="success" and
              doc["head_sha"]==SOURCE["head_sha"],"different natural original allocation")
        if kind=="jobs":
            check(doc["completed_at"]==SOURCE["naturally_completed_at"] and
                  doc["run_id"]==SOURCE["run_id"],"different original completed job")
    started=time.monotonic()
    a.out.mkdir(parents=True,exist_ok=False)
    docs=a.out/"native"
    files={}
    with RangedArchive(SOURCE,authenticated=True) as rd,ZipFile(rd) as archive:
        items=archive.infolist()
        idx=inventory(items)
        body=plain(idx).encode()
        (a.out/"all-original-member-index.json").write_bytes(body)
        for info in sorted(items,key=lambda i:i.header_offset):
            if not info.is_dir() and info.filename.endswith((".json",".jsonl")):
                files[info.filename]=copy_member(archive,info,docs/info.filename)
        check(set(ROOT)<=files.keys(),"missing original root documents")
        end,counts,prefixes=exact_state(docs,idx)
        groups=plain(counts.pop("groups")).encode()
        (a.out/"all-original-cost-groups.json").write_bytes(groups)
        report=dict(source=SOURCE,actual_requests=PINS,identity=IDENTITY,
            original_directory=binding(body),ordered_names_sha256=digest(plain([i.filename for i in items]).encode()),
            archive_members=len(items),uncompressed_bytes=sum(i.file_size for i in items),
            native_documents=files,all_original_cost_groups=binding(groups),costs=counts,
            previous_complete_journal_prefixes=prefixes,accepted=end["accepted"],current=end["current"],
            next=end["active_operation"],original_wall=end["wall"],original_archive_io=end["archive_io"],
            provider=rd.provider,strong_etag=rd.etag,range_requests=rd.ranges,range_bytes=rd.bytes_received,
            scientific_evaluations=0,old_log_reads=0,whole_zip_sha256_recomputed=False,
            official_provider_digest_verified=True,all_native_arrays_retained_in_original=True,
            administrative_seconds=time.monotonic()-started)
    encoded=(plain(report)+"\n").encode()
    (a.out/"complete-r805-paid5-native-provider.json").write_bytes(encoded)
    print("R805_PAID5_COMPLETE_ORIGINAL_METADATA",plain(dict(provider_member=binding(encoded),
          **report)),flush=True)


if __name__=="__main__":
    main()
