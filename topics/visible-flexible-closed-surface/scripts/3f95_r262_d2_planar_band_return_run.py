"""Reconstruct the exact R440 field, then check the two marked complete-extension witnesses."""
import argparse
import importlib.util
import json
from pathlib import Path
import sys
import threading

spec=importlib.util.spec_from_file_location("previous",Path(__file__).with_name("3f95_r262_d2_planar_band_production.py"))
P=importlib.util.module_from_spec(spec);spec.loader.exec_module(P)
B=P.B


class Research(P.Run):
    def main(self):
        self.clone(self.pub,"https://github.com/Rogerhu12/math-research-public.git")
        self.clone(self.priv,"https://github.com/Rogerhu12/math-research.git")
        self.refresh()
        threading.Thread(target=self.watch,daemon=True).start()
        packet=self.directory/"field"
        self.execute("fixed-inlet",["node",str(self.source/"3f95_r262_d2_planar_band_export.cjs"),
                                   "reserve","96","224",str(packet)],report=False)
        field=json.loads((packet/"identity.json").read_text())["sha256"]
        literal=field=="bee1c044cb35078b57ba952377308f6a259f870e02d08288ad357f6e359ba8fa"
        B.emit("actual-held-D2-outer-band-identity",field=field,exact_R440_literal=literal)
        def command(script,filename,*opts):
            return [sys.executable,"-u",str(self.source/(script+".py")),str(packet),
                    str(self.directory/filename),"--expected",field,*map(str,opts)]
        self.execute("complete-extension",command("3f95_r262_d2_planar_band_complete_extension",
                                                 "rays.json","--angles",512,"--cuts",7),report=False)
        if literal:
            extra=["--use-r440"]
        else:
            self.execute("current-focal",command("3f95_r262_d2_planar_band_cover","current-shape.json",
                                               "--mode","geometry","--angles",6144,"--split",8,"--depth",2),
                         report=False)
            extra=["--geometry",str(self.directory/"current-shape.json")]
        self.execute("directed-normal-graph",command("3f95_r262_d2_planar_band_normal_graph",
                                                   "graph.json","--angles",2048,"--split",8,"--tau",32,*extra),
                     report=False)
        B.emit("actual-D2-normal-graph-and-complete-extension",field=field,
               exact_R440_literal=literal,rays=B.digest(self.directory/"rays.json"),
               geometry=B.digest(self.directory/"graph.json"))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--source",type=Path,required=True);p.add_argument("--out",type=Path,required=True)
    o=p.parse_args()
    job=Research(o.source,o.out)
    try:job.main()
    finally:job.stop.set()
