#!/usr/bin/env python3
"""Reconstruct, render, verify and publish only this session's requested surfaces."""
import argparse, datetime, hashlib, json, os, shutil, subprocess, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
OWN=Path("topics/visible-flexible-closed-surface/Astra-render-5240f468-20261130/renders")
RULES={"README.md":"99c5ad8d06e939e6cfbbab1afdeffa5463f15f18","topics/visible-flexible-closed-surface/README.md":"e2318baaa5a03c730200c26500ea2ddea7de7615"}
def run(*cmd,**kw):return subprocess.run([str(x) for x in cmd],check=True,**kw)
def git(*args):return subprocess.check_output(["git",*args],text=True).strip()
def h(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument("--branch",required=True);a=p.parse_args()
 if a.branch not in ("crown","strong","torus-a","torus-b","refresh-crown","verify"):raise ValueError("Unknown rendering branch")
 repo=Path(git("rev-parse","--show-toplevel"));tmp=Path(os.environ["RUNNER_TEMP"])/("render-"+a.branch);tmp.mkdir(exist_ok=True)
 generated=tmp/"generated";shared=tmp/"shared"
 paths=[]
 if a.branch=="verify":
  groups=[]
  selected=json.loads((HERE/"request.json").read_text()).get("viewer_targets")
  if selected is not None:
   allowed={"crown","strong","torus/r372-cartesian","torus/37adc-seven-grid"}
   if not selected or any(x not in allowed for x in selected):raise ValueError("Unknown actual viewer target")
   viewers=[repo/OWN/x/"animation.html" for x in selected]
   if not all(x.is_file() for x in viewers):raise ValueError("A selected actual viewer has not been published")
  else:viewers=sorted((repo/OWN).rglob("animation.html"))
  if not viewers:raise ValueError("No actual published viewer to check")
  for viewer in viewers:
   run(sys.executable,"-u",HERE/"verify_viewer.py","--html",viewer,"--output",viewer.parent)
   paths.extend(str((viewer.parent/name).relative_to(repo)) for name in ("viewer-check.json","viewer-check.png"))
 elif a.branch=="refresh-crown":
  from refresh_render import recover
  g=recover(repo/OWN/"crown",tmp/"actual-published.npz")
  groups=[("crown",g,repo/OWN/"crown/provenance.json","R373 ascending crown | c4b3 + 97ee")]
 elif a.branch=="crown":
  run(sys.executable,"-u",HERE/"crown/rebuild.py","--output",generated,"--frames","17","--shared-work",shared)
  groups=[("crown",generated/"geometry.npz",generated/"provenance.json","R373 ascending crown | c4b3 + 97ee")]
 elif a.branch=="strong":
  run(sys.executable,"-u",HERE/"strong/rebuild.py","--output",generated,"--frames","17","--work",tmp/"strong-work")
  groups=[("strong",generated/"mesh.npz",generated/"provenance.json","Strong branch | b02ccbaa, g = 2d9f9774")]
 else:
  run(sys.executable,"-u",HERE/"torus/probe_dispatch.py","--branch",("r372-cartesian" if a.branch=="torus-a" else "37adc-seven-grid"),"--output",generated,"--frames","17","--work",tmp/"torus-replay","--shared-work",shared)
  groups=[]
  for name,title in [("r372-cartesian","R372 Cartesian successor | b33c43c9"),("37adc-seven-grid","37adc successor | 3cb0f7ee")]:
   if (generated/(name+".npz")).is_file():groups.append(("torus/"+name,generated/(name+".npz"),generated/(name+"-provenance.json"),title))
  if not groups:raise ValueError("No authenticated torus was reconstructed")
 for relative,geometry,provenance,title in groups:
  dest=repo/OWN/relative;dest.mkdir(parents=True,exist_ok=True)
  metadata=json.loads(provenance.read_text())
  if a.branch.startswith("refresh-"):metadata.setdefault("previous_render_reconstruction",metadata.get("render_reconstruction"))
  metadata["render_reconstruction"]={"run_id":os.environ["GITHUB_RUN_ID"],"run_attempt":os.environ["GITHUB_RUN_ATTEMPT"],"source_commit":os.environ["GITHUB_SHA"],"branch":a.branch,"geometry_sha256":h(geometry)}
  if "STL" in metadata:metadata["intermediate_sampler_STL"]=metadata.pop("STL")
  (dest/"provenance.json").write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+"\n")
  run(sys.executable,"-u",HERE/"render.py","--geometry",geometry,"--output",dest,"--title",title)
  readme="# "+title+"\n\n真实连续族的17个相位样本。所有图使用同一相机和原定义的握持坐标系，深色臂是逐点固定的H。\n\n"
  readme+="[静态三时刻图](surface.png) · [自包含动画](animation.html) · [t=0 STL](t0.stl) · [t=1 STL](t1.stl)\n\n"
  readme+="动画需下载后在浏览器打开；播放只用实际求值的17帧，不在两个端点间插值。STL为采样三角网格，并非对原光滑曲面的精确表示。\n\n"
  readme+="完整输入和指标见 [provenance.json](provenance.json)，网格闭合、H不动、文件SHA和大小见 [render-report.json](render-report.json)。\n\n"
  readme+="本次重建运行：[Actions "+os.environ["GITHUB_RUN_ID"]+"](https://github.com/Rogerhu12/math-research-public/actions/runs/"+os.environ["GITHUB_RUN_ID"]+")；源码提交："+os.environ["GITHUB_SHA"]+"。\n"
  (dest/"README.md").write_text(readme)
  for f in dest.iterdir():
   if f.is_file() and f.suffix in (".png",".stl",".html",".json",".md"):
    if f.stat().st_size>=5_000_000:raise ValueError("Output larger than 5 MB: "+str(f))
    paths.append(str(f.relative_to(repo)))
  print("VERIFIED_RENDER_FILES "+json.dumps([{"path":x,"bytes":(repo/x).stat().st_size,"sha256":h(repo/x)} for x in paths]),flush=True)
 run("git","config","user.name","Astra-render-5240f468-20261130")
 run("git","config","user.email","math-research-astra@users.noreply.github.com")
 run("git","add","--",*paths)
 if subprocess.run(["git","diff","--cached","--quiet"]).returncode==0:
  print("Identical requested outputs are already present.",flush=True);return
 run("git","commit","-m",("Verify offline playback and controls on actual phase viewers" if a.branch=="verify" else "Render authenticated "+a.branch+" surfaces with fixed H and true phase animation"))
 env=dict(os.environ);env.update(GIT_TERMINAL_PROMPT="0",GIT_CONFIG_COUNT="2",
  GIT_CONFIG_KEY_0="credential.helper",GIT_CONFIG_VALUE_0="",
  GIT_CONFIG_KEY_1="credential.helper",GIT_CONFIG_VALUE_1='!f() { printf "username=x-access-token\\npassword=%s\\n" "$GH_TOKEN"; }; f')
 while True:
  subprocess.run(["git","pull","--rebase","origin","main"],env=env,check=True)
  base=git("rev-parse","FETCH_HEAD")
  changed={path:git("rev-parse",base+":"+path) for path in RULES}
  if changed!=RULES:
   run("git","diff",os.environ["GITHUB_SHA"],base,"--",*RULES);raise ValueError("Repository rules changed; actual diff printed for review")
  result=subprocess.run(["git","push","origin","HEAD:main"],env=env,text=True,capture_output=True)
  if result.returncode==0:
   print("PUBLISHED_RENDER "+json.dumps({"branch":a.branch,"commit":git("rev-parse","HEAD"),"pull_base":base,"files":paths,"utc":datetime.datetime.now(datetime.timezone.utc).isoformat()}),flush=True);break
  if any(word in result.stderr.lower() for word in ("non-fast-forward","fetch first","[rejected]","cannot lock ref")):
   print("Non-fast-forward: immediately pull --rebase and retry.",flush=True);continue
  print(result.stderr,file=sys.stderr);raise RuntimeError("Native git publication failed")
if __name__=="__main__":main()
