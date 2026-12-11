# Byte-exact historical source, reconstructed from readable line edits.
from pathlib import Path as _LegacyPath
import runpy as _legacy_runpy
_legacy_root=next(p for p in _LegacyPath(__file__).resolve().parents if p.name=='visible-flex-larger-amplitude')
_legacy_restore=_legacy_runpy.run_path(str(_legacy_root/'scripts/restore_legacy_python_sources.py'))['restore']
_legacy_source=_legacy_restore(__file__,'scripts/r1542/earlier/new_two_sided_cone.py','5d56102a1330007753fecbbb6b9db37451d27b8bbadd1c402d5476e1e53fad56','84db06462c55dd48bdd760755549cc4f286cf33cb239ef462583916da1907df1',[[41, 44, ''], [50, 51, ''], [52, 53, '    v=np.where(side,(1-end-u)/(1-end-split),(u-end)/(split-end))\n'], [79, 100, ''], [129, 130, '    return u,q,raw,mean_slope,length,radius,slope,N,U,T,X,pend\n'], [133, 134, '    u,q,J,slopebar,L,r,rp,N,U,T,X,target=frames(o,c,mesh,offset)\n'], [137, 138, ''], [139, 158, '    width=.96\n    v=np.clip((u-.02)/width,0,1)\n    pp=smooth(v);dpp=30*v*v*(1-v)**2/width\n    # This is an actual closed candidate even when the scalar BVP fails.\n    # Preserve open planar ends; recompute the physical Gram and curvature.\n    Xc=X+pp[:,None,None]*end\n    S=L*U+dpp[:,None,None]*end\n'], [169, 172, '                     12*max(0,.14-slopebar),.35*max(0,6.2-L),max(0,-r.min())]\n'], [178, 181, ''], [190, 191, '        a,R,H,dx,tilt,b,bl,shift,psi,al,bu,top=o\n'], [196, 206, '        out.update(Dcloud=diam,CDcloud=diam*max(C.max(),1/bu,1/(1.05*b),Clo))\n'], [214, 217, '        c=np.zeros(27)\n'], [222, 224, "                          max_nfev=18,ftol=2e-7,gtol=1e-7,xtol=1e-7)\n        np.save('gauss_area_modal_'+str(idx)+'.npy',res.x)\n"], [226, 227, "    print('MOVING_GAUSS '+json.dumps(ans),flush=True)\n"]])
if __name__=='__main__' and __import__('sys').argv[1:]==['--restore-original-source']:
    print(_legacy_source,end='')
else:
    exec(compile(_legacy_source,__file__,'exec'),globals())
