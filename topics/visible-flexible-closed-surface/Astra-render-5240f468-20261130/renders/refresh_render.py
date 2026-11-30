#!/usr/bin/env python3
"""Losslessly recover only published actual phase samples for rendering corrections."""
import argparse,base64,gzip,hashlib,json,re,struct,subprocess,sys
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def payload(path):
 match=re.search(r'<script id="payload" type="application/octet-stream">(.*?)</script>',path.read_text(),re.S)
 if not match:raise ValueError("Missing embedded actual geometry")
 return gzip.decompress(base64.b64decode(match.group(1)))
def recover(directory,output):
 html=directory/"animation.html";text=html.read_text()
 payload=re.search(r'<script id="payload" type="application/octet-stream">(.*?)</script>',text,re.S)
 if not payload:raise ValueError("Missing embedded actual geometry")
 raw=gzip.decompress(base64.b64decode(payload.group(1)))
 T,N,F,W=struct.unpack_from("<4I",raw);offset=16
 times=np.frombuffer(raw,dtype="<f4",count=T,offset=offset).copy();offset+=4*T
 count=T*N*3;shuffled=np.frombuffer(raw,dtype=np.uint8,count=4*count,offset=offset);offset+=4*count
 packed=shuffled.reshape(4,count).T.copy();bits=packed.ravel().view("<u4").reshape(T,N,3)
 for k in range(1,T):bits[k]^=bits[k-1]
 positions=bits.view("<f4")
 faces=np.frombuffer(raw,dtype="<u4",count=3*F,offset=offset).reshape(F,3).copy();offset+=12*F
 wires=np.frombuffer(raw,dtype="<u4",count=2*W,offset=offset).reshape(W,2).copy();offset+=8*W
 held=np.frombuffer(raw,dtype=np.uint8,count=N,offset=offset).astype(bool);offset+=N
 if offset!=len(raw):raise ValueError("Unexpected extra geometry bytes")
 for name,frame in [("t0.stl",0),("t1.stl",T-1)]:
  p=directory/name;dtype=np.dtype([("n","<f4",(3,)),("p","<f4",(3,3)),("attr","<u2")])
  if not np.array_equal(np.frombuffer(p.read_bytes(),dtype=dtype,offset=84)["p"],positions[frame][faces]):raise ValueError("Existing STL and decoded actual animation disagree")
 np.savez_compressed(output,positions=positions,faces=faces,wire_edges=wires,hold_mask=held,times=times)
 return output

def refresh(directory):
 directory=directory.resolve();work=directory/"work";work.mkdir(exist_ok=True)
 old_report=json.loads((directory/"render-report.json").read_text())
 provenance=json.loads((directory/"provenance.json").read_text())
 old_payload=payload(directory/"animation.html")
 old_animation_sha=sha(directory/"animation.html")
 old_report_sha=sha(directory/"render-report.json")
 old_stl={name:sha(directory/name) for name in ("t0.stl","t1.stl")}
 geometry=recover(directory,work/"actual-published.npz")
 subprocess.run([sys.executable,HERE/"render.py","--geometry",geometry,"--output",directory,"--title",old_report["title"]],check=True)
 if payload(directory/"animation.html")!=old_payload:raise ValueError("Display refresh changed the actual embedded geometry")
 if any(sha(directory/name)!=checksum for name,checksum in old_stl.items()):raise ValueError("Display refresh changed an original STL")
 with np.load(geometry) as z:
  positions=z["positions"]
  rounding_bound=float(np.max(np.spacing(np.abs(positions).astype(np.float32)).astype(np.float64))*.5)
 report=json.loads((directory/"render-report.json").read_text())
 report["initial_export_rounding"]=old_report.get("initial_export_rounding",{
  "stl":[{"file":item["file"],"additional_float32_error_from_input_samples":item["additional_float32_error_from_input_samples"]} for item in old_report["stl"]],
  "viewer_raw_position_float32_max_coordinate_error":old_report["viewer"]["raw_position_float32_max_coordinate_error"]})
 report["original_sampler_geometry_sha256"]=provenance["render_reconstruction"]["geometry_sha256"]
 report["position_payload_sha256"]=hashlib.sha256(old_payload).hexdigest()
 report["source_float32_rounding_bound"]={"absolute_coordinate_bound":rounding_bound,"scope":"Conservative IEEE nearest-float32 coordinate rounding bound at this data magnitude; excludes physical evaluator, quadrature, cap truncation and triangle approximation errors."}
 (directory/"render-report.json").write_text(json.dumps(report,indent=2)+"\n")
 provenance["display_refresh"]={
  "renderer_source_commit":subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip(),
  "renderer_sha256":sha(HERE/"render.py"),"viewer_template_sha256":sha(HERE/"viewer.html.in"),
  "refresh_script_sha256":sha(HERE/"refresh_render.py"),"camera_sha256":sha(HERE/"camera.json"),
  "camera":report["camera"],"previous_animation_sha256":old_animation_sha,
  "previous_render_report_sha256":old_report_sha,"unchanged_position_payload_sha256":report["position_payload_sha256"],
  "STL_files_byte_identical":old_stl,
  "verification":"All original actual time samples, faces, material edges and held labels are byte identical. Only lighting, camera and viewer presentation changed. Both STL endpoint arrays also matched bitwise before re-rendering."}
 (directory/"provenance.json").write_text(json.dumps(provenance,indent=2,ensure_ascii=False)+"\n")
 print(json.dumps({"refreshed":str(directory),"preserved_STL":old_stl,"preserved_payload":report["position_payload_sha256"]}),flush=True)

if __name__=="__main__":
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument("directory",type=Path)
 args=parser.parse_args();refresh(args.directory)
