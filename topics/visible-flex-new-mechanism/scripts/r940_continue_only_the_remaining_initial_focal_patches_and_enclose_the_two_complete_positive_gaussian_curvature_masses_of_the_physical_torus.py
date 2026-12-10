"""Continue the unresolved initial contact cells and integrate signed Gauss mass on two real sections."""
import json,subprocess
from pathlib import Path
import numpy as np
from flint import arb,ctx
import initial_normal_support_cover as base
from raw_first_slab_support_curvature import FOOT,BANK,SELECTION,F,fr,coefficients,RAW_DEN,exact_parameter,Parent,report

RUN=48549634325
ZIP='eff66aa91df145fff6462532a557e7005c53fdec17f7a84f84f954b89b374bd2'
COVER='complete_initial_material_coverage_or_directed_focal_exclusions_for_the_actual_odd_support_torus.json'
ADDRESSES='actual-initial-odd-focal-cell-addresses.txt'


def replaced(s,a,b):
    if s.count(a)!=1:raise ArithmeticError('unexpected pinned C++ body')
    return s.replace(a,b)


def compile_run(name,source,K,o):
    Path(name+'.cpp').write_text(base.strings()[0]+source)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off',name+'.cpp','-o',name],check=True)
    if np.max(abs(K))>=2**53:raise ArithmeticError('raw integer bank outside binary64')
    bank=o/'world-time-spline-sites.bin';(K.astype('<f8')/RAW_DEN).tofile(bank)
    try:subprocess.run(['./'+name],check=True)
    finally:bank.unlink(missing_ok=True)


def remaining(A,p,o,sel,z,receipt):
    prior=receipt['coverage'];old=json.loads((p/FOOT).read_text())
    if prior['gain']!=.125 or prior['positive']!=900934 or prior['pending']!=4837:
        raise ArithmeticError('wrong unresolved initial cover')
    addr=(p/ADDRESSES).read_text().splitlines()
    if len(addr)!=prior['pending'] or len(set(addr))!=len(addr):raise ArithmeticError('incomplete unresolved cell set')
    b=list(map(fr,exact_parameter(A.B.g['maps'],0.)))
    s0=arb(A.B.proof['physical_s0'][0]).union(arb(A.B.proof['physical_s0'][1]))
    r=arb(old['true_initial_raw_diameter_lower']).lower().union(arb(old['upper']).upper())/10
    pair=[*base.endpoints(r),*base.endpoints(s0)]
    for u in b:pair+=base.endpoints(u)
    fields=[' '.join(format(x,'.17g') for x in pair),str(len(z['modes']))]
    for row,coef in zip(z['modes'],coefficients(0.,z)):
        v=np.array([arb(int(q)) for q in row[1:]],object);v=v/(v@v).sqrt()
        arr=[x for u in [*v,coef*fr(F(.125))] for x in base.endpoints(u)]
        fields.append(str(int(row[0]))+' '+' '.join(format(x,'.17g') for x in arr))
    Path('odd-initial-input.txt').write_text('\n'.join(fields)+'\n')
    src=replaced(base.CPP,'if(level>=22||visits>=1800000)','if(level>=30||visits>=14000000)')
    src=replaced(src,'for(int i=0;i<n*m;i++){',r'''ifstream todo("previous/actual-initial-odd-focal-cell-addresses.txt"); int i,lev,cx,cy,num=0;
    while(todo>>i>>lev>>cx>>cy){++num; if(i<0||i>=n*m||lev<0||lev>22)throw 14;''')
    src=replaced(src,'check(z,i,0,0,0);',r'''int nx=(lev+1)/2,ny=lev/2;
        for(int h=0;h<lev;h++){int axis=h%2; int bit=axis?((cy>>(--ny))&1):((cx>>(--nx))&1); Bank a,b;
            for(int k=0;k<6;k++)divideP(z.src[k],a.src[k],b.src[k],axis);z=bit?b:a;}
        check(z,i,lev,cx,cy);''')
    src=replaced(src,'}pending_file.close();','}if(num!=4837)throw 15;pending_file.close();')
    compile_run('continue-initial-focal',src,A.B.K[0],o)
    row=(o/'actual-initial-odd-focal-cell-counts.txt').read_text().split()
    res=dict(prior_positive=prior['positive'],original_unresolved=prior['pending'],visits=int(row[0]),new_positive=int(row[1]),remaining=int(row[2]),least_scaled_det=float(row[3]),gain=.125)
    report(o,'continued_initial_focal_cells_of_the_actual_positive_one_eighth_gauss_supported_torus.json',res)
    print('continued actual initial focal cover',res,flush=True)


def mass(A,o):
    src=base.CPP[:base.CPP.index('    V dx=subv(scalev(bb,x),b)')]
    src=replaced(src,'bool pay(const Bank& z){','bool density(const Bank& z,I& out){')
    src+=r'''
    I E=length_sq(e),F=dot3(e,f),G=length_sq(f);
    I h=2*dot3(subv(scalev(bb,x),b),normal)/w;
    I t=((B[0]+h*E)*(B[2]+h*G)-sq(B[1]+h*F))/(root(J2)*i1*i2);
    out=I(max(0.,t.l),max(0.,t.h));return true;
}
I accum;long long loose,refined;
void quadrature(const Bank& z,int level){
    ++visits;I v;bool regular=density(z,v);
    bool tight=regular && v.h-v.l<=.8/(n*m);
    if(regular && (tight||level>=22||visits>=16000000)){
        accum=accum+I(ldexp(1.,-level))*v;++ok;if(!tight)++loose;return;
    }
    if(level>=38)throw 17;Bank a,c;int ax=level&1;
    for(int j=0;j<6;j++)divideP(z.src[j],a.src[j],c.src[j],ax);
    ++refined;quadrature(a,level+1);quadrature(c,level+1);
}
int run(){
    setup();ifstream input("two-marked-mass-fields.txt");ofstream out("world/directed-total-gauss-masses.txt");
    for(int phase=0;phase<2;phase++){
        for(auto& q:b){double low,hi;input>>low>>hi;q=I(low,hi);}if(!input)throw 18;bb=length_sq(b);
        visits=ok=loose=refined=0;accum=I(0);auto patches=loadphase(phase);
        for(int i=0;i<n*m;i++){
            Bank z;z.src[0]=patches[i];z.src[1]=derivative(z.src[0],0);z.src[2]=derivative(z.src[0],1);
            z.src[3]=derivative(z.src[1],0);z.src[4]=derivative(z.src[1],1);z.src[5]=derivative(z.src[2],1);
            quadrature(z,0);
        }
        out<<phase<<" "<<hexfloat<<accum.l<<" "<<accum.h<<defaultfloat<<" "<<visits<<" "<<ok<<" "<<loose<<"\n";out.flush();
        cout<<"signed Gauss positive mass whole phase "<<phase<<" "<<setprecision(17)<<accum.l<<" "<<accum.h<<" "<<visits<<" "<<loose<<endl;
    }return 0;
}
}
int main(){return odd_initial::run();}
'''
    balls=[fr(x) for t in (0.,1.) for x in exact_parameter(A.B.g['maps'],t)]
    Path('two-marked-mass-fields.txt').write_text(' '.join(format(v,'.17g') for x in balls for v in base.endpoints(x))+'\n')
    compile_run('two-gauss-masses',src,A.B.K[[0,-1]],o)
    result=[]
    for row in (o/'directed-total-gauss-masses.txt').read_text().splitlines():
        i,l,h,vis,ok,wide=row.split()
        result.append(dict(section=int(i),lower_hex=l,upper_hex=h,lower=float.fromhex(l),upper=float.fromhex(h),visits=int(vis),leaves=int(ok),wide_leaves=int(wide)))
    if len(result)!=2:raise ArithmeticError('two physical sections required')
    lo=arb(result[0]['lower'])-arb(result[1]['upper'])
    report(o,'two_complete_directed_gaussian_positive_masses_of_the_raw_torus_sections_preserved_under_odd_support_changes.json',dict(sections=result,lower_difference=str(lo.lower()),separated=bool(lo.lower()>0)))
    print('positive curvature mass difference on the actual two complete sections',str(lo.lower()),flush=True)


def main():
    ctx.prec=198;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    A=Parent(p,expected=RUN)
    if A.B.bound['sha256']!=ZIP or A.h>=0:raise ArithmeticError('inconsistent preserved physical Gauss map')
    sel=json.loads((p/SELECTION).read_text());receipt=json.loads((p/COVER).read_text())
    if sel['base_raw']!=A.rec['source_world'] or receipt['raw']!=sel['base_raw']:raise ArithmeticError('incorrect original complete torus')
    remaining(A,p,o,sel,np.load(p/BANK),receipt);mass(A,o)


if __name__=='__main__':main()
