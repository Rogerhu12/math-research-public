"""Re-enclose the changed terminal harmonic amplitudes using the original fixed trial lifts."""
from fractions import Fraction as F
from pathlib import Path
import json,subprocess
import numpy as np
import allremote,directed_hodge,spline
from fullcheck import plusroot
import original_directed_quartic_endpoint_modes as original
import physically_correct_the_obstructing_complex_mode_on_the_equal_period_quartic_torus as parent
from retained_physical_quartic_clock_for_the_changed_endpoint_integral import ID,ZIP,MODE

RESULT='directed_terminal_modes_of_the_changed_equal_period_quartic_world.json'
PARENT_TEXT='previous_directed_amplitude_windows_of_the_original_equal_period_quartic.txt'
EXTRA=r'''
int changed_end(){
    setup();gauss_setup();make_table();
    ifstream mf("previous/quartic-selected-harmonic-frequencies.txt");
    for(auto &k:wave)mf>>k[0]>>k[1];if(!mf)throw 4;
    ifstream pf("previous/quartic-endpoint-linear-and-mobius-parameters.bin",ios::binary);
    pf.seekg(12*sizeof(double));I mat[3][3];
    for(auto &r:mat)for(auto &v:r){double b;pf.read((char*)&b,sizeof(b));v=I(b);}
    if(!pf)throw 4;
    ifstream pb("world/changed-terminal-pole.txt");
    for(auto &v:pole){double lo,hi;pb>>lo>>hi;v=I(lo,hi);}if(!pb)throw 4;
    is_chart=false;auto Y=loadphase(1);is_chart=true;auto U=loadphase(1);Block V{};mv=ml=0;
    for(int i=0;i<n;i++)for(int j=0;j<m;j++){
        auto &p=Y[i*m+j],&u=U[i*m+j];
        for(int a=0;a<6;a++)for(int b=0;b<6;b++){
            auto z=p[a][b];for(int l=0;l<3;l++){p[a][b][l]=I(0);for(int h=0;h<3;h++)p[a][b][l]=p[a][b][l]+mat[l][h]*z[h];}
            u[a][b][0]=u[a][b][0]+(I(i)+I(a)/5)/n;
            u[a][b][1]=u[a][b][1]+(I(j)+I(b)/5)/m;
        }
        auto v=moment_integral(p,u,0);for(int k=0;k<NC;k++)V[k]=V[k]+v[k];
    }
    if(V[0].l<=0)throw 5;
    ofstream out("world/terminal-changed-weighted-harmonic-integrals.txt");out<<setprecision(17);
    for(auto v:V)out<<v.l<<" "<<v.h<<"\n";
    cout<<"changed physical endpoint quadrature visits "<<mv<<" leaves "<<ml<<endl;return 0;
}
}
int main(){try{return marked_energy::changed_end();}catch(int e){cerr<<"changed moment failure "<<e<<endl;return e;}}
'''


def old_data(p):
    rec={};j=None
    for l in (p/PARENT_TEXT).read_text().splitlines():
        a=l.split()
        if a[0]=='phase': j=int(a[1]);continue
        if a[0]=='gap':continue
        assert j is not None and a[2]=='amplitude' and a[-2]=='error'
        rec[(j,int(a[0]),int(a[1]))]=(F(float(a[3])),F(float(a[4])),F(float(a[-1])))
    return rec


def changed_pole(p,out,b):
    allremote.setup_data()
    line=np.atleast_2d(np.loadtxt(out/'actual-normal-clock.txt'))[-1]
    sl,su=map(F,[line[-3],line[-2]])
    pars=np.fromfile(p/'quartic-endpoint-linear-and-mobius-parameters.bin','<f8').reshape(2,12)
    old=list(map(F,pars[1,-3:]))
    lo=[x+min(sl*y,su*y) for x,y in zip(old,b)]
    hi=[x+max(sl*y,su*y) for x,y in zip(old,b)]
    pair=np.array([[np.nextafter(float(x),-np.inf),np.nextafter(float(y),np.inf)] for x,y in zip(lo,hi)])
    np.savetxt(out/'changed-terminal-pole.txt',pair,fmt='%.17g')
    M=F(261,100);aa=F(78,10**6);ob=F(1,40)
    bmax=plusroot(sum(max(abs(x),abs(y))**2 for x,y in zip(lo,hi)))
    u=M*bmax*aa/(1-M*bmax);u0=M*ob*aa/(1-M*ob)
    if M*bmax>=1 or u>=1:raise ArithmeticError('pole approaches raw sphere')
    # Recover the old raw-weight trial-coordinate error from a directed upper bound on a sum.
    baseline=((1+aa)/(1-aa))**2*((1+u0)/(1-u0))**4-1
    rootratio=(1+aa)/(1-aa)*((1+u)/(1-u))**2
    tv=2*(rootratio-1)/(rootratio+1)
    z=M*su*plusroot(sum(x*x for x in b))/(1-M*ob)
    if z>=1:raise ArithmeticError('pole-weight comparison requires subdivision')
    amplify=((1+z)/(1-z))**2
    return baseline,tv,amplify


def validate_input(p):
    read=lambda n:json.loads((p/n).read_text())
    bind=read('bound_complete_physical_parent.json')
    if (bind['run'],bind['sha256'])!=(ID,ZIP):raise ArithmeticError('actual conformal clock binding')
    if MODE=='free_amplitudes':
        import physically_fit_two_free_amplitudes_on_the_changed_quartic_world as src
        file=src.PAR
    elif MODE=='anchored':
        src=parent;file=src.FIELD
    else:raise ArithmeticError('unrecognized changed endpoint source')
    report=read(src.OUT)
    if not report['finished']:raise ArithmeticError('incomplete clock screen')
    with np.load(p/file,allow_pickle=False) as z:
        C=z['coefficients'];den=int(z['denominator'])
        if den!=parent.DEN or not np.all(C[:,0]==0):raise ArithmeticError('initial physical surface changed')
        idx=report['choice']
        rows=report['measurements' if MODE=='free_amplitudes' else 'trials']
        if idx is None or not np.any(C[idx,-1]):
            ids=[i for i,x in enumerate(C) if np.any(x[-1])]
            if not ids:return None,den,None,None
            # Price the physically changed endpoint with the smallest observed amplitude gap.
            # Its separate full-geometry and fixed-tensor comparison remain those in the parent.
            idx=min(ids,key=lambda i:rows[i]['wave_amp_end'])
        return C[idx,-1].copy(),den,int(idx),rows[idx]['labels' if MODE=='free_amplitudes' else 'clock']


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    num,den,idx,label=validate_input(p)
    if num is None:
        (out/RESULT).write_text(json.dumps(dict(changed_endpoint=False,old_obstruction=True)))
        print('all saved clocks have the original endpoint; original strict comparison applies',flush=True)
        return
    rec=old_data(p);base,tv,amp=changed_pole(p,out,[F(int(x),den) for x in num])
    src=spline.CPP.replace('int main(int argc,char**argv){','int original_spline_main(int argc,char**argv){')
    for a,b in [('constexpr int n=81,m=73','constexpr int n=81,m=89'),('world/world-time-spline-sites.bin','previous/quartic-actual-endpoint-raw-coefficients.bin'),('world/registered-chart-spline-sites.bin','previous/quartic-trial-endpoint-lift-coefficients.bin')]:
        if a not in src:raise ArithmeticError('changed biquintic source')
        src=src.replace(a,b)
    energy=directed_hodge.SOURCE.split('Measure whole(int t){')[0]
    code=src+energy+original.EXTRA.split('int run(){')[0]+EXTRA
    Path('changed_modes.cpp').write_text(code)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','changed_modes.cpp','-o','changed_modes'],check=True)
    subprocess.run(['./changed_modes'],check=True)
    raw=[[F(float(a)),F(float(b))] for a,b in np.loadtxt(out/'terminal-changed-weighted-harmonic-integrals.txt')]
    modes=np.atleast_2d(np.loadtxt(p/'quartic-selected-harmonic-frequencies.txt',dtype=int))
    def result_interval(lo,hi):return [float(np.nextafter(float(lo),-np.inf)),float(np.nextafter(float(hi),np.inf))]
    data=[]
    for j,(k,l) in enumerate(modes):
        oldlo,oldhi,_=rec[(0,k,l)];old_err=rec[(1,k,l)][2]
        if old_err<base:raise ArithmeticError('old positive upper-error decomposition')
        rad=amp*(old_err-base)+tv
        z=raw[1+2*j:3+2*j]
        lower=sum(max(F(0),x,-y)**2 for x,y in z)
        upper=sum(max(abs(x),abs(y))**2 for x,y in z)
        qr=plusroot(lower)-F(1,2**72) if lower else F(0)
        lo=qr/raw[0][1]-rad;hi=plusroot(upper)/raw[0][0]+rad
        gap=max(F(0),oldlo-hi,lo-oldhi)
        # The old unit-area flat lattice is exactly unchanged by these real conformal maps.
        # This is a conservative bound for all epsilon<=46 ppm (pi<22/7).
        slope=2+2*F(22,7)*F(72,10)*plusroot(14*F(int(k*k+l*l)))*F(1000001,1000000)
        eps=min(F(46,10**6),gap/slope)
        data.append(dict(k=[int(k),int(l)],actual_range=result_interval(lo,hi),gap_lower=result_interval(gap,gap)[0],
                         relative_error_lower=max(0.,result_interval(eps,eps)[0])))
    result=dict(changed_endpoint=True,index=idx,clock=label,terminal_numerators=num.tolist(),denominator=den,
                trial_transport_upper=result_interval(amp,amp)[1],density_difference_upper=result_interval(tv,tv)[1],waves=data)
    (out/RESULT).write_text(json.dumps(result))
    print('certified harmonic amplitude windows for a genuinely changed physical pole',result,flush=True)

if __name__=='__main__':
    main()
