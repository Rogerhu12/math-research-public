"""Enclose harmonic amplitudes at the genuinely changed endpoints using the original fixed trial lifts."""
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
int changed_end(int endpoint){
    setup();gauss_setup();make_table();
    ifstream mf("previous/quartic-selected-harmonic-frequencies.txt");
    for(auto &k:wave)mf>>k[0]>>k[1];if(!mf)throw 4;
    ifstream pf("previous/quartic-endpoint-linear-and-mobius-parameters.bin",ios::binary);
    pf.seekg(endpoint*12*sizeof(double));I mat[3][3];
    for(auto &r:mat)for(auto &v:r){double b;pf.read((char*)&b,sizeof(b));v=I(b);}
    if(!pf)throw 4;
    ifstream pb("world/changed-pole-"+to_string(endpoint)+".txt");
    for(auto &v:pole){double lo,hi;pb>>lo>>hi;v=I(lo,hi);}if(!pb)throw 4;
    is_chart=false;auto Y=loadphase(endpoint);is_chart=true;auto U=loadphase(endpoint);Block V{};mv=ml=0;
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
    ofstream out("world/changed-weighted-harmonic-integrals-"+to_string(endpoint)+".txt");out<<setprecision(17);
    for(auto v:V)out<<v.l<<" "<<v.h<<"\n";
    cout<<"changed physical endpoint quadrature visits "<<mv<<" leaves "<<ml<<endl;return 0;
}
}
int main(int n,char**v){if(n!=2)return 99;try{return marked_energy::changed_end(atoi(v[1]));}catch(int e){cerr<<"changed moment failure "<<e<<endl;return e;}}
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


def changed_pole(p,out,b,endpoint):
    if endpoint:
        line=np.atleast_2d(np.loadtxt(out/'actual-normal-clock.txt'))[-1]
        sl,su=map(F,[line[-3],line[-2]])
    else:sl=su=F(1)
    pars=np.fromfile(p/'quartic-endpoint-linear-and-mobius-parameters.bin','<f8').reshape(2,12)
    old=list(map(F,pars[endpoint,-3:]))
    lo=[x+min(sl*y,su*y) for x,y in zip(old,b)]
    hi=[x+max(sl*y,su*y) for x,y in zip(old,b)]
    pair=np.array([[np.nextafter(float(x),-np.inf),np.nextafter(float(y),np.inf)] for x,y in zip(lo,hi)])
    np.savetxt(out/('changed-pole-%d.txt'%endpoint),pair,fmt='%.17g')
    M=F(261,100);old_aa=F(78,10**6);ob=F(1,40)
    bmax=plusroot(sum(max(abs(x),abs(y))**2 for x,y in zip(lo,hi)))
    aa=old_aa if endpoint else F(0)
    if M*bmax>=1:raise ArithmeticError('pole approaches raw sphere')
    u=M*bmax*aa/(1-M*bmax);u0=M*ob*old_aa/(1-M*ob)
    if u>=1:raise ArithmeticError('unknown affine image enters the pole')
    baseline=((1+old_aa)/(1-old_aa))**2*((1+u0)/(1-u0))**4-1
    rootratio=(1+aa)/(1-aa)*((1+u)/(1-u))**2
    tv=2*(rootratio-1)/(rootratio+1)
    z=M*su*plusroot(sum(x*x for x in b))/(1-M*ob)
    if z>=1:raise ArithmeticError('pole-weight comparison requires subdivision')
    # Recover an L2(m_old) bound from the old Poincare calculation and use Cauchy-Schwarz.
    amplify=((1+z)/(1-z))**2
    return baseline,tv,amplify


def validate_input(p):
    read=lambda n:json.loads((p/n).read_text())
    bind=read('bound_complete_physical_parent.json')
    if (bind['run'],bind['sha256'])!=(ID,ZIP):raise ArithmeticError('actual conformal clock binding')
    if MODE=='both_ends':
        import release_both_endpoint_worlds_of_the_isoperiodic_quartic_movie as src
        file=src.PAR
    elif MODE=='free_amplitudes':
        import physically_fit_two_free_amplitudes_on_the_changed_quartic_world as src
        file=src.PAR
    elif MODE=='anchored':
        src=parent;file=src.FIELD
    else:raise ArithmeticError('unrecognized changed endpoint source')
    report=read(src.OUT)
    if not report['finished']:raise ArithmeticError('incomplete clock screen')
    with np.load(p/file,allow_pickle=False) as z:
        C=z['coefficients'];den=int(z['denominator'])
        if den!=parent.DEN:raise ArithmeticError('unexpected pole scale')
        idx=report['choice'];rows=report['trials' if MODE=='anchored' else 'measurements']
        if idx is None or not np.any(C[idx,[0,-1]]):
            ids=[i for i,x in enumerate(C) if np.any(x[[0,-1]])]
            if not ids:return None,den,None,None
            if MODE=='both_ends':
                direct=[i for i in ids if np.any(C[i,0]) and np.any(C[i,-1])]
                if direct:ids=direct
                def cost(i):
                    r=rows[i];d=r['endpoint_certificate']
                    valid=min(x[1] for x in d['signed'])>.3 and d['hausdorff']>0 and max(r['sampled_required_contacts'])<1
                    return (not valid,max(np.array(r['intrinsic_end'])/np.maximum(report['original']['intrinsic_end'],1e-8)))
                idx=min(ids,key=cost)
            else:idx=min(ids,key=lambda i:rows[i]['wave_amp_end'])
        return C[idx,[0,-1]].copy(),den,int(idx),rows[idx]['clock' if MODE=='anchored' else 'labels']


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    num,den,idx,label=validate_input(p)
    if num is None:
        (out/RESULT).write_text(json.dumps(dict(changed_endpoint=False,old_obstruction=True)))
        print('all saved clocks have the original endpoints; strict comparison persists',flush=True)
        return
    rec=old_data(p)
    allremote.setup_data()
    src=spline.CPP.replace('int main(int argc,char**argv){','int original_spline_main(int argc,char**argv){')
    for a,b in [('constexpr int n=81,m=73','constexpr int n=81,m=89'),('world/world-time-spline-sites.bin','previous/quartic-actual-endpoint-raw-coefficients.bin'),('world/registered-chart-spline-sites.bin','previous/quartic-trial-endpoint-lift-coefficients.bin')]:
        if a not in src:raise ArithmeticError('changed biquintic source')
        src=src.replace(a,b)
    energy=directed_hodge.SOURCE.split('Measure whole(int t){')[0]
    code=src+energy+original.EXTRA.split('int run(){')[0]+EXTRA
    Path('changed_modes.cpp').write_text(code)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','changed_modes.cpp','-o','changed_modes'],check=True)
    modes=np.atleast_2d(np.loadtxt(p/'quartic-selected-harmonic-frequencies.txt',dtype=int))
    def result_interval(lo,hi):
        return [float(np.nextafter(float(lo),-np.inf)),float(np.nextafter(float(hi),np.inf))]
    ends=[];meta=[]
    for t,b in enumerate(num):
        if not np.any(b):
            ends.append([rec[(t,k,l)][:2] for k,l in modes]);meta.append(dict(old_endpoint=True));continue
        baseline,tv,amp=changed_pole(p,out,[F(int(x),den) for x in b],t)
        subprocess.run(['./changed_modes',str(t)],check=True)
        raw=[[F(float(a)),F(float(b))] for a,b in np.loadtxt(out/('changed-weighted-harmonic-integrals-%d.txt'%t))]
        row=[]
        for j,(k,l) in enumerate(modes):
            old_err=rec[(t,k,l)][2]
            if old_err<baseline:raise ArithmeticError('old positive upper-error decomposition')
            rad=amp*(old_err-baseline)+tv
            z=raw[1+2*j:3+2*j]
            lower=sum(max(F(0),x,-y)**2 for x,y in z)
            upper=sum(max(abs(x),abs(y))**2 for x,y in z)
            qr=max(F(0),plusroot(lower)-F(1,2**72)) if lower else F(0)
            row.append((max(F(0),qr/raw[0][1]-rad),min(F(1),plusroot(upper)/raw[0][0]+rad)))
        meta.append(dict(old_endpoint=False,trial_transport_upper=result_interval(amp,amp)[1],density_difference_upper=result_interval(tv,tv)[1]))
        ends.append(row)
    data=[]
    for j,(k,l) in enumerate(modes):
        (al,au),(bl,bu)=ends[0][j],ends[1][j]
        gap=max(F(0),al-bu,bl-au)
        # Lattice bound applies to the unchanged conformal class for all epsilon<=46 ppm.
        slope=2+2*F(22,7)*F(72,10)*plusroot(14*F(int(k*k+l*l)))*F(1000001,1000000)
        eps=min(F(46,10**6),gap/slope)
        data.append(dict(k=[int(k),int(l)],initial_range=result_interval(al,au),terminal_range=result_interval(bl,bu),
                         gap_lower=max(0.,result_interval(gap,gap)[0]),relative_error_lower=max(0.,result_interval(eps,eps)[0])))
    result=dict(changed_endpoint=True,index=idx,clock=label,endpoint_numerators=num.tolist(),denominator=den,error_data=meta,waves=data)
    (out/RESULT).write_text(json.dumps(result))
    print('certified harmonic amplitudes of both repriced physical pole endpoints',result,flush=True)

if __name__=='__main__':
    main()
