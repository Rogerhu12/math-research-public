#!/usr/bin/env python3
"""Render verified position samples; no fitting, frame alignment, or invented geometry."""
from pathlib import Path
import argparse, base64, gzip, hashlib, json, struct
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
CAMERA = json.loads((HERE/"camera.json").read_text())
def digest(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def stl(path, p, f, title):
    q=np.asarray(p,dtype="<f4"); tri=q[f]; edge=np.cross(tri[:,1].astype(float)-tri[:,0],tri[:,2].astype(float)-tri[:,0])
    norm=np.linalg.norm(edge,axis=1)
    if not np.all(norm>0): raise ValueError("Degenerate serialized triangle")
    dtype=np.dtype([("normal","<f4",(3,)),("vertices","<f4",(3,3)),("attr","<u2")])
    a=np.zeros(len(f),dtype=dtype);a["normal"]=edge/norm[:,None];a["vertices"]=tri
    raw=title.encode("ascii")[:80].ljust(80,b" ")+struct.pack("<I",len(f))+a.tobytes()
    if len(raw)>=5_000_000: raise ValueError("STL exceeds 5 MB")
    if path.exists():
        old=path.read_bytes()
        if len(old)!=len(raw) or not np.array_equal(np.frombuffer(old,dtype=dtype,offset=84)["vertices"],tri):raise ValueError("Existing STL does not match verified frame positions")
    else:path.write_bytes(raw)
    if not np.array_equal(np.frombuffer(path.read_bytes(),dtype=dtype,offset=84)["vertices"],tri):raise ValueError("STL readback differs")
    return {"file":path.name,"bytes":len(raw),"sha256":digest(path),"triangles":len(f),
            "additional_float32_error_from_input_samples":float(np.max(np.abs(q.astype(float)-p)))}
def load(path):
    with np.load(path,allow_pickle=False) as z:
        p=z["positions"].astype(float);f=z["faces"].astype(np.int32);h=z["hold_mask"].astype(bool);t=z["times"].astype(float)
        wires=z["wire_edges"].astype(np.int32) if "wire_edges" in z else None
    assert p.ndim==3 and p.shape[2]==3 and f.shape[1]==3
    assert len(t)==len(p) and h.shape==(p.shape[1],) and h.any()
    assert np.isfinite(p).all() and f.min()>=0 and f.max()<p.shape[1]
    err=float(np.max(np.linalg.norm(p[:,h]-p[0,h],axis=2)))
    if err>2e-12:raise ValueError("Held H moves: "+str(err))
    all_edges=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]])
    edge=np.sort(all_edges,axis=1);uni,inv,cnt=np.unique(edge,axis=0,return_inverse=True,return_counts=True)
    oriented=np.where(all_edges[:,0]<all_edges[:,1],1,-1)
    if not np.all(cnt==2) or not np.all(np.bincount(inv,weights=oriented)==0):raise ValueError("Mesh is not closed and consistently oriented")
    if wires is None:wires=uni
    return p,f,h,t,wires,{"sampled_H_max_motion":err,"vertices":p.shape[1],"triangles":len(f),
        "edges":len(uni),"Euler_characteristic":int(p.shape[1]-len(uni)+len(f)),
        "closed_oriented_edges":True,"frames":len(t),"times":t.tolist(),
        "coordinate_frame":"original registered holding frame; no per-frame alignment or rescaling",
        "camera":CAMERA}
def vtk_scene(p,f,h,wires,size=740):
    import vtk
    from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
    points=vtk.vtkPoints();points.SetData(numpy_to_vtk(np.ascontiguousarray(p),deep=True))
    poly=vtk.vtkPolyData();poly.SetPoints(points)
    cells=vtk.vtkCellArray();cells.SetCells(len(f),numpy_to_vtkIdTypeArray(np.c_[np.full(len(f),3),f].astype(np.int64).ravel(),deep=True));poly.SetPolys(cells)
    scalars=numpy_to_vtk(h.astype(np.uint8),deep=True);scalars.SetName("H");poly.GetPointData().SetScalars(scalars)
    normals=vtk.vtkPolyDataNormals();normals.SetInputData(poly);normals.ConsistencyOn();normals.AutoOrientNormalsOff();normals.SplittingOff()
    lut=vtk.vtkLookupTable();lut.SetNumberOfTableValues(2);lut.SetTableRange(0,1);lut.Build();lut.SetTableValue(0,.79,.79,.79,1);lut.SetTableValue(1,.20,.20,.20,1)
    mapper=vtk.vtkPolyDataMapper();mapper.SetInputConnection(normals.GetOutputPort());mapper.SetLookupTable(lut);mapper.SetColorModeToMapScalars();mapper.SetScalarRange(0,1)
    actor=vtk.vtkActor();actor.SetMapper(mapper);prop=actor.GetProperty();prop.SetInterpolationToPhong();prop.SetAmbient(.30);prop.SetDiffuse(.68);prop.SetSpecular(.16);prop.SetSpecularPower(35)
    renderer=vtk.vtkRenderer();renderer.SetBackground(.97,.97,.96);renderer.AddActor(actor)
    if len(wires):
        lines=vtk.vtkCellArray();lines.SetCells(len(wires),numpy_to_vtkIdTypeArray(np.c_[np.full(len(wires),2),wires].astype(np.int64).ravel(),deep=True))
        wp=vtk.vtkPolyData();wp.SetPoints(points);wp.SetLines(lines)
        wm=vtk.vtkPolyDataMapper();wm.SetInputData(wp);wm.SetResolveCoincidentTopologyToPolygonOffset();wm.SetRelativeCoincidentTopologyLineOffsetParameters(0,-2)
        wa=vtk.vtkActor();wa.SetMapper(wm);wa.GetProperty().SetColor(.20,.20,.20);wa.GetProperty().SetLineWidth(.7);wa.GetProperty().SetOpacity(.42);renderer.AddActor(wa)
    az=np.deg2rad(CAMERA["azimuth_degrees"]);el=np.deg2rad(CAMERA["elevation_degrees"])
    focal=np.array(CAMERA["focal_point"]);eye=focal+10*np.array([np.cos(el)*np.cos(az),np.cos(el)*np.sin(az),np.sin(el)])
    camera=renderer.GetActiveCamera();camera.SetPosition(*eye);camera.SetFocalPoint(*focal);camera.SetViewUp(0,0,1);camera.ParallelProjectionOn();camera.SetParallelScale(CAMERA["orthographic_half_height"])
    window=vtk.vtkRenderWindow();window.SetOffScreenRendering(1);window.SetSize(size,size);window.SetMultiSamples(4);window.AddRenderer(renderer)
    window.Render();renderer.ResetCameraClippingRange();window.Render()
    capture=vtk.vtkWindowToImageFilter();capture.SetInput(window);capture.SetInputBufferTypeToRGB();capture.ReadFrontBufferOff();capture.Update()
    out=capture.GetOutput();img=vtk_to_numpy(out.GetPointData().GetScalars()).reshape(size,size,3)[::-1].copy()
    # All four actual producers retain the ordered material rings of the same
    # held arm. This mean lies inside its distal straight segment in projection;
    # the centroid of the whole bent arm lies outside that arm's silhouette.
    hp=p[h];point=hp[int(.68*len(hp)):int(.72*len(hp))].mean(axis=0)
    renderer.SetWorldPoint(*point,1);renderer.WorldToDisplay();anchor=renderer.GetDisplayPoint()
    window.Finalize()
    im=Image.fromarray(img)
    draw=ImageDraw.Draw(im);font=font_for(22);x,y=int(anchor[0]),int(size-anchor[1]);lx=size-180;ly=size-80
    draw.line((lx+55,ly+28,x,y),fill=(25,25,25),width=2);draw.ellipse((x-3,y-3,x+3,y+3),fill=(255,255,255),outline=(20,20,20),width=2)
    draw.rounded_rectangle((lx-8,ly-6,lx+135,ly+31),radius=5,fill=(250,250,248),outline=(90,90,90))
    draw.text((lx,ly),"H  fixed",font=font,fill=(20,20,20))
    return im
def font_for(size):
    for name in ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf","/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf"]:
        if Path(name).exists():return ImageFont.truetype(name,size)
    return ImageFont.load_default()
def html(p,f,h,t,wires,title,out):
    p32=np.asarray(p,dtype="<f4");f32=np.asarray(f,dtype="<u4");w32=np.asarray(wires,dtype="<u4")
    bits=p32.view("<u4");encoded=bits.copy();encoded[1:]=np.bitwise_xor(bits[1:],bits[:-1])
    shuffled=encoded.ravel().view(np.uint8).reshape(-1,4).T.copy().tobytes()
    raw=struct.pack("<4I",len(t),p.shape[1],len(f),len(wires))+np.asarray(t,dtype="<f4").tobytes()+shuffled+f32.tobytes()+w32.tobytes()+h.astype(np.uint8).tobytes()
    blob=base64.b64encode(gzip.compress(raw,compresslevel=9,mtime=0)).decode()
    template=(HERE/"viewer.html.in").read_text()
    html=template.replace("__TITLE__",title).replace("__DATA__",blob).replace("__CAMERA_JSON__",json.dumps(CAMERA))
    out.write_text(html)
    if out.stat().st_size>=5_000_000:raise ValueError("Standalone viewer exceeds 5 MB; reduce true time samples or mesh sampling")
    return {"file":out.name,"bytes":out.stat().st_size,"sha256":digest(out),"compression":"lossless temporal XOR and byte shuffle, then gzip, of little-endian float32 positions; no inferred frames",
            "raw_position_float32_max_coordinate_error":float(np.max(np.abs(p32.astype(float)-p)))}
def main():
    ap=argparse.ArgumentParser();ap.add_argument("--geometry",type=Path,required=True);ap.add_argument("--output",type=Path,required=True);ap.add_argument("--title",required=True);a=ap.parse_args()
    a.output.mkdir(parents=True,exist_ok=True)
    p,f,h,t,wires,report=load(a.geometry)
    # Only use modest grid edge density when the producer gives its material grid.
    snapshots=[];meshes=[]
    for target,label in [(0.,"t0"),(.5,"t05"),(1.,"t1")]:
        i=int(np.argmin(abs(t-target)))
        if abs(t[i]-target)>1e-12:raise ValueError("Requested true time is absent")
        if target != .5:meshes.append(stl(a.output/(label+".stl"),p[i],f,a.title+"; t="+str(target)))
        snapshots.append(vtk_scene(p[i],f,h,wires,740))
    panel=Image.new("RGB",(2220,850),(247,247,245));d=ImageDraw.Draw(panel)
    d.text((35,18),a.title+" | actual Cartesian surfaces",font=font_for(31),fill=(20,20,20))
    for j,(img,label) in enumerate(zip(snapshots,["t = 0","t = 0.5","t = 1"])):
        panel.paste(img,(740*j,80));d.text((740*j+35,69),label,font=font_for(25),fill=(20,20,20))
    d.text((35,815),"One fixed camera and holding frame. Dark region: H. Shading and material mesh show real shape changes.",font=font_for(21),fill=(45,45,45))
    panel.save(a.output/"surface.png",optimize=True)
    thumb=panel.copy();thumb.thumbnail((1000,385));thumb=thumb.quantize(colors=128)
    thumb.save(a.output/"preview.png",optimize=True)
    if (a.output/"preview.png").stat().st_size>95000:
        thumb=thumb.resize((800,306)).quantize(colors=64);thumb.save(a.output/"preview.png",optimize=True)
    viewer=html(p,f,h,t,wires,a.title,a.output/"animation.html")
    report.update(title=a.title,source_geometry_sha256=digest(a.geometry),stl=meshes,viewer=viewer)
    for name in ["surface.png","preview.png"]:
        report[name]={"sha256":digest(a.output/name),"bytes":(a.output/name).stat().st_size}
    (a.output/"render-report.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({"render_complete":a.title,"triangles":len(f),"vertices":p.shape[1],"frames":len(t),"output":str(a.output),"held_motion":report["sampled_H_max_motion"]}),flush=True)
if __name__=="__main__":main()
