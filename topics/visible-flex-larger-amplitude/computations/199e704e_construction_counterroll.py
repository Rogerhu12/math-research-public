"""The opposite transverse roll, with precisely the old 8bb metric."""
import argparse
import hashlib
import importlib
import json
from pathlib import Path
import shutil
import subprocess

MODULE=importlib.import_module("199e704e_construction_collar")
INPUTS={
 "15776480436":{"step3.json":"2286d5e9dfd3081c49b362f468b9321b6dede173c3cad763441ed7627ec2fc9d"},
 "15788110867":{"shape4.json":"2228f6f49b0cd472b9d6dd6f30416b88d619de726d5a3694a0df3b78708da11b"},
 "15896947387":{"guide.json":"72206cc453efa3319af6d50e36f9c0928f3ea53037768d6f85e72cf5ac680d3d"},
 "15903418946":{"collar.json":"10f7c47a9aa767fee2e32ff3d6d15bbb9ca6daa513f2af03a38dff38cdfc136f"},
 "15906213433":{"refined-final.json":"7addae3eecd1a0d6fa033758b23a2681160986cc4c9f67b028336207b2468243",
 "frozen-reference.json":"58e84798d9deebccd08a8730ee0c3e7e1c1ef11b10f4c0dfc09f98e5519ec686",
 "mixed-guide.json":"79edbbb4a39de7a1e30e97d2848c128320d2c204fd62a207ee672eefd12bb532"},
 "15908965704":{"material-transport.json":"14845cc8b23487bfa6d81c200343b61fd450377dca737b59e6fd8939ea0652d7",
 "state-model.json":"3f64e99b4daeb7a21111dbb6e5ee0817c8f65648a9ee190d9790925d33fb0727"},
 "15910807668":{"wide-final.json":"2396da47dba8eba60c2ab6ca752fd7c8f18b5a159e8d1d80b24c203e0463334f"},
 "15913589850":{"axial-local.npz":"36750e879a751e72c6698c4e9f72d7c977f43e82fd3ce83161bcb3a15105c7e4"},
 "15915213652":{"physics-2.npz":"cd517016b12b48997ade7f3e7f61c99afb2f023669c59b82f5ce536b509a43a3",
 "state-2.npz":"0280b060a24e08457ed1b9dcb129e7791fa39b459c2550345577cced77e84c0a",
 "physical.packet":"4462ac696f8d71f9db4d89e51bd0540faf5ab07c1dafe6ad42702f49e812bf9a"}}
METRIC={"original_positive_reference":MODULE.SHOULDER,"marked_cap":MODULE.CAP,
        "A":"unchanged","R_flat":"rho+integral_v^1 A","start":"1993/2000","end":"499/500",
        "R":"(1-H)*R_original+H*R_flat","H":"Beta(5,5) CDF on start,end"}
PHYSICAL={"parent_combined_design":"8bb6da01458089261021c35f78fbfdc18a8f4dc8ad5a19db40aa565eb49a356a",
          "carrier":MODULE.MAP,"parent_world":MODULE.XYZ,
          "only_change":"reflect ambient longitudinal displacement of transverse polar roll"}
def identity(v):
    return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(",",":")).encode()).hexdigest()
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


class ReflectedRoll:
    def __init__(self,roll):
        self.roll=roll

    def __getattr__(self,key):
        return getattr(self.roll,key)

    def values(self,z):
        a,d,dd,theta,k=self.roll.values(z)
        a[0]*=-1;d[0]*=-1;dd[0]*=-1
        return a,d,dd,-theta,-k


class CounterRoll(MODULE.Collar):
    def __init__(self,folder):
        super().__init__(folder)
        self.second=ReflectedRoll(self.second)


def main():
    import sys
    p=argparse.ArgumentParser();p.add_argument("archives",type=Path);p.add_argument("out",type=Path)
    a=p.parse_args();out=a.out.resolve();out.mkdir(exist_ok=True,parents=True)
    src=Path(__file__).resolve().parent
    records={}
    for archive,items in INPUTS.items():
        for name,wanted in items.items():
            paths=list((a.archives/archive).rglob(name))
            if len(paths)!=1 or sha(paths[0])!=wanted:
                raise ValueError("Not exactly the recorded member "+archive+"/"+name)
            shutil.copyfile(paths[0],out/name);records[name]=wanted
    def run(argv,log=None):
        with (out/log).open("w") if log else open("/dev/null","w") as stream:
            subprocess.run(list(map(str,argv)),cwd=out,stdout=stream,check=True)
    run([sys.executable,src/"c9e73f4a_waist_arc_table.py","collar.json","--cells","256","--out","waist-arc.json"])
    names="step3.json shape4.json collar.json wide-final.json refined-final.json frozen-reference.json mixed-guide.json guide.json material-transport.json state-model.json axial-local.npz physics-2.npz waist-arc.json material.packet".split()
    run([sys.executable,src/"c9e73f4a_global_gram_packet.py",*names],"packet.log")
    for n,h in (("waist-arc.json","d984cbcb973b02a0102c082aede6c586bf49bbc55fc533eef2fcbdbaaceea4a3"),("material.packet","d0fdf94a6cbe0ab06286c367dfb39a19d904bb3798e412caa5e2825c0d758de2")):
        if sha(out/n)!=h:raise ValueError("Wrong reproduced input "+n)
        records[n]=h
    cpp=src/"199e704e_construction_bound.cpp"
    if sha(cpp)!="0d5fc71022a1e80a8c4fbebc80cc045741ab40e4700d65f7d6a9f0b258112041":raise ValueError("Wrong base kernel")
    marker="J(pose)+cy[0]+cz[0]"
    body=cpp.read_text()
    if body.count(marker)!=1:raise ValueError("Nonunique transverse roll")
    new=out/"counterroll.cpp";new.write_text(body.replace(marker,"J(pose)+negative(cy[0])+cz[0]"))
    run(["g++","-std=c++17","-O2","-ffp-contract=off","-I",src,new,"-o","counterroll"])
    result=dict(metric=METRIC,metric_sha256=identity(METRIC),physical=PHYSICAL,physical_sha256=identity(PHYSICAL),
                inputs=records,base_cpp=sha(cpp),counterroll_cpp=sha(new))
    (out/"identities.json").write_text(json.dumps(result,indent=2)+"\n");print(json.dumps(result),flush=True)
    with (out/"counterroll.log").open("w") as log:
        process=subprocess.Popen(["./counterroll","physical.packet","material.packet","0","256"],cwd=out,stdout=subprocess.PIPE,text=True)
        for line in process.stdout:
            print(line,end="",flush=True);log.write(line);log.flush()
        if process.wait():raise RuntimeError("A directed geometry comparison did not close")
    print(json.dumps({"receipt_sha256":sha(out/"counterroll.log")}),flush=True)

if __name__=="__main__":
    main()
