"""Authenticate either historical torus input before a full Cartesian position solve."""
import argparse
import hashlib
import json
from pathlib import Path

CASES={
 "r372_f162": dict(
    target="62eabbfcd016381b674b153533fcc02f152a2925734613baa148cad80261edc5",
    reference="47288f91a8b1eff60e6d494eb6cb38f351eef6f3e3f82f590d0ec8d15d4dd8a9",
    spectral="0f85cb34f401b396c9322db52e4006ef47459e8be40091dc283eedcfdd11e0a0",
    spectral_coefficient="b9276130840044f3dbdfdd961ae3909611fc6d6c618c7269ceadcf0ebf927733",
    fitted="c180c003f043eb3539ab78d845521fefb3998dcf1ee59dc4092e13f37125fe1d",
    native="1b98090e5af219c3588736bf4b0f5d91c3d95b62c882677b20d6ff92be7ab681",
    local="210b6cdeceaa2a1dbbea9dee90330e7400e16041d0869dadca48aad44f7252ed",
    chart="7c7a907bc3642c84e068869517d03c0c87a128c18bc606deb4921ccc88d539d9",
    chart_coefficient="9c28943ce9b990c72607bfac91a53f9616787fc696b7ea1821874d175a766d0f",
    first="443b0f2689ddcd4b8eef4d06fb1f49b9940d3f725c7a6e4bbec1dc0d756c83c6",
    parent="f16276fb8eaf6106aab1e0607330b2cff547a45009b52b5c635aeee6ac366352",
    coefficient="5564ed20b06d856577d886676c6c5309ab1ab6515f27c41bced61f04443b2f85"),
 "original_6774": dict(
    target="37adc59c61a222d9572860cd533021652ee3b4351ba036b1138be3ea77ef969b",
    reference="335e5471fc85ec131577f65f160d9dc1cde6163606515ba6fd4b7cc83e9b61d1",
    spectral="3a9f581b9f1cb0f9d06e8bd24e2adf2135385a151ad0464eb47670e85ce1a89d",
    spectral_coefficient="a3a95dff0770970c2f87d8830fabcf6b3972f9f6c607ed181a446a413a972a28",
    fitted="6792e65b5a034d68add5662410072dc69f2c94a8b2b58f1fa806f5f2ebb18593",
    native="40761a0e6344faa89dfb980916060d22a28f2c153898890ce981cfbaaaa1f381",
    local="fb2c779dd9de170c355d9692f43b3f03d7ab44451df7ea0f8071828d5b9159b2",
    chart="340edb2d8618b59cbdd093dfd31d189410117f2fa25cb45e04aa38c7147fd32a",
    chart_coefficient="92fc61abd1ab04176c67820f3038a322095d082d1caa7691eff8f096ee47953c",
    first="6c80570fa261e016d4418a4be83183a23f10eb64a0b4ed6c8dd8af51709c1e70",
    parent="6774fd6c6cfe8ecbc3a7f119e9b232620b6c25a552a0b6e17ad1240e1c2d7b3c",
    coefficient="f37ccca61e714fa2b295cd23a8996ac2cfa0d67ebb78d7b44bc3331acbae6a29")}


def read(p):
    return json.loads(p.read_bytes())


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("phase",choices=("spectral","chart","stress","packet","zero"))
    ap.add_argument("report",type=Path)
    ap.add_argument("--chain",type=Path)
    ap.add_argument("--fitted",type=Path)
    ap.add_argument("--github-output",type=Path)
    opt=ap.parse_args();r=read(opt.report)
    name,spec=next(((k,s) for k,s in CASES.items() if s["target"]==r["target"]),(None,None))
    if not spec:raise ValueError(("The true input is a third independent metric",r["target"]))
    def exact(test):
        if not test:raise ValueError(("Restored object differs from the registered physical input",name,opt.phase))
    if opt.phase=="spectral":
        exact((r["target_packet"],r["child"],r["child_coefficient"])==
              (spec["reference"],spec["spectral"],spec["spectral_coefficient"]))
    if opt.phase=="chart":
        exact((r["field"],r["coefficient"])==(spec["chart"],spec["chart_coefficient"]))
    if opt.phase=="stress":
        c=read(opt.chain)
        exact(c["reference"]==spec["reference"] and c["target"]==spec["target"] and len(c["ancestors"])==5
              and c["fields"][-3:]==[spec[k] for k in ("chart","first","parent")]
              and (r["field"],r["coefficient"])==(spec["parent"],spec["coefficient"]))
    if opt.phase=="packet":
        exact(hashlib.sha256(opt.fitted.read_bytes()).hexdigest()==spec["fitted"]==r["base_packet"])
        exact(all(r[k]==spec[k] for k in ("reference","spectral","spectral_coefficient","native","local")))
        exact(len(r["chart"])==5 and (r["actual"],r["final_coefficient"])==(spec["parent"],spec["coefficient"]))
    if opt.phase=="zero":
        c=read(opt.chain)
        exact(r["accepted"]==0 and c["new_acceptances"]==0 and c["parent_field"]==r["field"]==spec["parent"]
              and c["parent_coefficient"]==c["child_coefficient"]==r["coefficient"]==spec["coefficient"]
              and c["target"]==r["target"]==spec["target"])
        out=dict(stage="unchanged_actual_metric_position",accepted=0,case=name,field=spec["parent"],
                 coefficient=spec["coefficient"],target=spec["target"],parent_point=c["parent_lower"],
                 six_grid_peak=r["peak"])
        if name=="r372_f162":
            out.update(existing_full_proof="ae1b0dfe83805823148462f50ffdde2052c454e1569690e631347c634f3ef23e",
                       full_gram_upper=.0009992229019305542,whole_geometry=True)
        print(json.dumps(out,separators=(",",":")),flush=True)
    print(json.dumps(dict(phase=opt.phase,case=name,target=spec["target"],parent=spec["parent"],
                          coefficient=spec["coefficient"]),separators=(",",":")),flush=True)
    if opt.github_output:
        with opt.github_output.open("a") as f:
            for k in ("target","reference","parent","coefficient"):f.write(f"{k}={spec[k]}\n")
            f.write(f"case={name}\n")


if __name__=="__main__":main()
