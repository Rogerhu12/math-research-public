"""Natural revolution shell while the q151 end patches stay fixed."""
import argparse,json,subprocess,sys
from pathlib import Path
import numpy as np
from q151_ritz import Grid,Ritz
HERE=Path(__file__).resolve().parent

def release(cache,out,level,basis,*extra):
    out.mkdir(parents=True,exist_ok=True)
    cmd=[sys.executable,str(HERE/'release_driver.py'),'--cache',str(cache),'--out',str(out),
         '--natural','revolution','--hold','both','--angles','0','--width','.05',
         '--level',level,'--basis',basis,'--a90-enrichment',*map(str,extra)]
    print('RUN',' '.join(cmd),flush=True);subprocess.run(cmd,check=True)

def main():
    p=argparse.ArgumentParser();p.add_argument('--cache',required=True,type=Path);p.add_argument('--out',required=True,type=Path)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    check=[]
    for nr,nt in [(28,96),(40,128)]:
        grid=Grid(a.cache,nr,nt,.05);shell=Ritz(grid,2,2,'both','revolution',a.cache)
        x=np.zeros(shell.size);U,g=shell.value(x)
        rows=[]
        for dz in [-.01,-.0001,.0001,.01]:
            z=x.copy();z[1]=dz;v=shell.value(z)[0]
            rows.append(dict(amplitude_increment=dz,U_Nmm=v,delta_U_Nmm=v-U))
        check.append(dict(radialSpans=nr,angles=nt,initial_U_Nmm=U,
                          dU_dAmplitude_Nmm=float(g[1]),directions=rows,
                          meaning='q151 material patches are fixed; natural reference is revolution at the same metric scale.'))
        (a.out/'amplitude_direction.json').write_text(json.dumps(check,indent=2)+'\n')
        del shell,grid
    release(a.cache,a.out/'k24','fine','24,14','--seed',0,'--maxiter',3200,'--hessian','none')
    state,=(a.out/'k24').glob('*-a0.npz')
    release(a.cache,a.out/'k32','extra','32,14','--seed',0,'--maxiter',4800,'--hessian','all','--resume',state)
    release(a.cache,a.out/'perturbed','extra','32,14','--seed',881,'--phase-offset',.5,'--maxiter',4800,'--hessian','positive','--resume',state)
    release(a.cache,a.out/'small-amplitude','extra','32,14','--seed',0,'--start-lobe',0,'--maxiter',4800,'--hessian','positive')
if __name__=='__main__':main()
