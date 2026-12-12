from pathlib import Path
import subprocess,sys
ref='346af8a0dec3c00f3aa2fec763bc73301969db0d'
source=ref+':.github/workflows/larger-6b811939-free-coupled-shoulder.yml'
work=subprocess.check_output(['git','show',source],text=True)
a=[s[10:] for s in work.split("<<'INLINE_PROGRAM'\n")[1].split('          INLINE_PROGRAM')[0].rstrip().splitlines()]
a[831:840]=["times=[[.015225383132953851,.26,.519,1.],[.622,.703125,.735,.776]]","levels=[[[210,140,65],.71],[[294,196,79],.71],[[294,196,94],.71],[[len(xk)-1,len(yk)-1,72],-1.]]","if __name__==\"__main__\":","    j=int(os.environ[\"SECTION\"])","    lvl,part=divmod(j,len(times))","    pLevel=2","    cfg,pitch=levels[lvl]","    check(cfg,pitch,0,part)"]
a[812:813]=["    T,base=new_base(cfg,setup,peak,6,.283)"]
a[804:805]=["    A,base=new_base(cfg,setup,peak,4,.5)"]
a[463:464]=["        def project(x):return x-s*((self.b@x)/(self.b@s))"]
print('\n'.join(a))
