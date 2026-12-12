"""Test exactly the old physical chord radii required by the three-arc-corrected closed motion."""
from pathlib import Path
import sys,json,hashlib,subprocess,os
from flint import arb as A,ctx
ctx.prec=180


def replace(s,old,new):
    if s.count(old)!=1:raise ValueError('frozen geometry source differs at '+old[:70])
    return s.replace(old,new)


def main():
    options=json.loads(Path(sys.argv[1]).read_text());base=Path(sys.argv[2]).resolve();out=Path(sys.argv[3]).resolve();out.mkdir(parents=True,exist_ok=True)
    piece=int(sys.argv[4]);assert piece in (0,1)
    original=Path(__file__).with_name('r940_118_physical_source.py').read_text()
    source_sha=hashlib.sha1(('blob '+str(len(original.encode()))+'\0').encode()+original.encode()).hexdigest()
    if source_sha!=options['original_geometry_blob']:raise ValueError('wrong original interval source')
    old=json.loads((base/'controls.json').read_text());prop=json.loads((base/'actual-continuous-mirror-calibrations.json').read_text())
    summary=json.loads((base/'certified-118-interval-three-arc-correction.json').read_text())
    if len(prop)!=len(old['breakpoints'])-1 or not A(summary['initial_diameter_upper'])<10*A(options['target_reach']):raise ValueError('wrong all-time diameter or time partition')
    radii=[]
    for j,z in enumerate(prop):
        if z['chord']!=j:raise ValueError('wrong original time index')
        need=A(options['target_reach'])*A(z['reach_loss_factor'])
        if need.upper()<A(str(old['R'])):
            radii.append(None);continue
        # Round the required new original radius upward to an exact decimal.
        k=int(float(need)*10**9)+2
        while not A(k)/10**9>need:k+=1
        radii.append('%d.%09d'%divmod(k,10**9))
    if any(x is not None and not A(x)<A(options.get('radius_sanity_ceiling','.298925')) for x in radii):raise ArithmeticError('input differs from directed all-time correction')
    old['extra_chord_radii']=radii
    old['depth']=options.get('radial_depth',old['depth']);old['max_angle']=options.get('angular_depth',old['max_angle'])
    old['stop_after']=options.get('save_failures',8)
    (base/'required-extra-tube.json').write_text(json.dumps(old))
    s=replace(original,'state=admissible(cfg,raw,cfg["ng"])','state="pass"')
    a=s.index('        if(!pos(e+x)||!pos(e-x)');b=s.index('        if(init&&q[12]',a)
    s=s[:a]+s[b:]
    s=replace(s,'cfg["R1"]=A(str(cfg["R"]))/scale','cfg["inverse_scale"]=one/scale\n    cfg["R1"]=A(str(cfg["R"]))/scale')
    s=replace(s,'        reference=blended_reference(inputs,cfg)','        # Only the unchanged physical geometry needs to be tested.')
    s=replace(s,'            if old is not None:\n                for k,((X,g),(Y,h),W) in enumerate(zip(old,new,reference)):', '            if old is not None and cfg["extra_chord_radii"][p-1] is not None:\n                cfg["R1"]=A(cfg["extra_chord_radii"][p-1])*cfg["inverse_scale"]\n                for k,((X,g),(Y,h)) in enumerate(zip(old,new)):')
    s=replace(s,'H=W+[zipsub(u,w) for u,w in zip(g,W)]+[zipsub(u,w) for u,w in zip(h,W)]+GG','H=[[Poly([zero])] for _ in range(3)]+g+h+GG')
    # The original time routines now receive the actual endpoint g,h and the true derivative difference GG.
    target=base/'augmented_chord_geometry.py';target.write_text(s)
    process=subprocess.run([sys.executable,'-u',str(target),'required-extra-tube.json',str(out),str(piece)],cwd=base)
    process.check_returncode()
    cover=json.loads((out/f'line-{piece}.json').read_text())
    success=not cover['bad'] and cover['stats']['angles']==old['quadrant']//2
    result=dict(complete=success,piece=piece,unchanged_chords=sum(x is None for x in radii),increased_chords=sum(x is not None for x in radii),
                original_radii=radii,initial_diameter=summary['initial_diameter_upper'],new_radius=options['target_reach'],stats=cover['stats'],first_remaining=cover['bad'][:12])
    (out/f'additional-tube-certificate-{piece}.json').write_text(json.dumps(result,indent=2))
    print('COMPLETE TUBE ON THE CHANGED THREE-ARC MOVIE',piece,json.dumps({k:v for k,v in result.items() if k!='original_radii'}),flush=True)
    if not success:raise ArithmeticError('additional physical radius still has uncovered cells')
if __name__=='__main__':main()
