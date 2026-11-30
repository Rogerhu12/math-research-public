#!/usr/bin/env python3
"""Losslessly recover only published actual phase samples for rendering corrections."""
import base64,gzip,json,re,struct
from pathlib import Path
import numpy as np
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
