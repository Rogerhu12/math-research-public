"""Full material weights on the same cells as the R634 signed observer."""
from pathlib import Path
import sys, hashlib, json

def leaf(integrate, closure):
    from inspect import getsource
    src=getsource(integrate)
    block='''        a0=min((box(".73697")*Ar).lo,far.lo)
        d=box("2.0073")
        if a0>0:
            num=box(5) if a0<box(".1").lo else box(10)
            val=box(".000009")+num/(box(216)*box(".99969")*24576*box(a0))
            d=box(min(d.hi,val.hi))
        loss+=width[0]*avg.mag()*d
'''
    src=src.replace('    sign =','    loss=box(0)\n    sign =').replace('        if report:',block+'        if report:').replace('    return [str(x.hi) for x in assigned]', '    return str(loss.hi), [str(x.hi) for x in assigned]')
    exec(src,closure)
    return closure['integrate_side']

if __name__=="__main__":
    root,ref=map(Path,sys.argv[1:3])
    sys.path.insert(0,str(Path(__file__).resolve().parent))
    import r634_correlated_full_material_mass as p
    assert hashlib.sha256(ref.read_bytes()).hexdigest()=='0f67a02e731d5c6d2349e36fd15a47498255f10ffe8315c89022b573adcbb616'
    sides=p.exact_inputs(root,ref)
    far=[]
    for rows in sides:
        y=p.box(0)
        for a,b,w,*_ in rows[1:-1]:
            if w[3]>0:y+=(p.box(b)-p.box(a))*p.box(w[3]).sqrt()
        far.append(p.box(y.lo)/p.box("1.370091"))
    compare=leaf(p.integrate_side,vars(p).copy())
    result=[compare(e,rows,far[1-e],False)[:2] for e,rows in enumerate(sides)]
    print(json.dumps(result,separators=(',',':')))
