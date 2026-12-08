"""Bound both true harmonic-period matrices and test every integral registration."""
import ast
import hashlib
import json
import math
import subprocess
from fractions import Fraction as F
from pathlib import Path
import r940_construct_two_degree_one_periodic_quartic_dirichlet_trials_on_all_exact_quintic_patches_of_the_certified_torus as trial

SPLINE=('r940_enclose_the_spatial_curvature_and_positive_material_maps_of_every_time_slab_on_a_complete_quintic_spline_torus.py',
    '4ae5afe0478702ff5587cb45c1f0b08593678588')
CORE=('r940_enclose_the_spatial_curvature_of_the_complete_case_two_bour_spine_on_every_pitch_and_angle_rectangle.cpp',
    'f86868e5f51f6079c0934655b5700fd077976347')
ENERGY=('r940_enclose_the_actual_endpoint_marked_dirichlet_energies_of_the_proved_thick_torus_on_every_quintic_cell.py',
    '658567b2a298173796f1fcd3f56af26f8b5b0216')


def pinned(pair):
    raw=Path('scripts',pair[0]).read_bytes()
    if hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()!=pair[1]:
        raise ValueError('incorrect original arithmetic source '+pair[0])
    return raw.decode()


def constant(src,key):
    for a in ast.parse(src).body:
        if isinstance(a,ast.Assign) and any(isinstance(t,ast.Name) and t.id==key for t in a.targets):
            return ast.literal_eval(a.value)
    raise KeyError(key)


MAIN=r'''
int64_t take(ifstream &f){int64_t z;f.read((char*)&z,sizeof(z));if(!f)throw 5;return z;}
I binary_integer(int64_t z){if(z<=-(int64_t(1)<<53)||z>=(int64_t(1)<<53))throw 6;return I(double(z));}
int close_trial(){
  setup();gauss_setup();ofstream out("actual-rational-torus-directed-period-energies.txt");
  out<<setprecision(17);
  for(int frame:{0,47}){
    ifstream in("dirichlet-input-"+to_string(frame)+".bin",ios::binary);
    int m0=int(take(in)),m1=int(take(in));
    if(m0!=96||m1!=32)throw 7;
    I dx=binary_integer(take(in)),da=binary_integer(take(in));
    vector<P> x(m0*m1);
    for(auto &p:x)for(auto &row:p)for(auto &z:row)for(auto &w:z)w=binary_integer(take(in))/dx;
    visits=leaves=height=0;Measure m{};
    for(int i=0;i<m0;i++)for(int j=0;j<m1;j++){
      P u{};
      for(int k=0;k<6;k++)for(int l=0;l<6;l++){
        u[k][l][0]=binary_integer(take(in))/da+(I(i)+I(k)/5)/I(m0);
        u[k][l][1]=binary_integer(take(in))/da+(I(j)+I(l)/5)/I(m1);
      }
      Measure e=integrate(x[i*m1+j],u,0);
      for(int k=0;k<3;k++)m[k]=m[k]+e[k];
      if((i*m1+j+1)%512==0)cout<<"DIRECTED MATERIAL CELL "<<frame<<" "<<i*m1+j+1<<" leaves "<<leaves<<endl;
    }
    if(in.peek()!=EOF)throw 9;
    out<<frame;for(I t:m)out<<" "<<t.l<<" "<<t.h;
    out<<" "<<visits<<" "<<leaves<<" "<<height<<endl;
  }
  return 0;
}
}
int main(){return marked_energy::close_trial();}
'''


def interval(m,a,b):
    return (m[0][0]*a*a+min(m[1][0]*2*a*b,m[1][1]*2*a*b)+m[2][0]*b*b,
            m[0][1]*a*a+max(m[1][0]*2*a*b,m[1][1]*2*a*b)+m[2][1]*b*b)


def determinant_upper(m):
    lo,hi=m[1]
    return m[0][1]*m[2][1]-(0 if lo<=0<=hi else min(abs(lo),abs(hi))**2)


def separation(M):
    det=[determinant_upper(m) for m in M]
    if min(det)<1:raise ValueError('impossible trial determinant')
    cap=F(3,2)
    tr=M[1][0][1]+M[1][2][1]
    norms=[cap*tr*M[0][d][1] for d in (0,2)]
    def column(z):
        n=math.isqrt(z.numerator//z.denominator)
        return [(a,b) for a in range(-n,n+1) for b in range(-n,n+1)
                if 0<a*a+b*b<=z and math.gcd(a,b)==1]
    rays=[(a,b) for a in range(17) for b in range(-16,17)
          if math.gcd(a,b)==1 and (a>0 or b>0)]
    v0={v:interval(M[0],*v) for v in rays}
    seen=[];identity=None
    for (a,b) in column(norms[0]):
        for (c,d) in column(norms[1]):
            if abs(a*d-b*c)!=1:continue
            best=F(1);arg=None
            for i,j in rays:
                lo,hi=v0[i,j]
                l1,h1=interval(M[1],i*a+j*c,i*b+j*d)
                if min(lo,l1)<=0:continue
                for side,q in enumerate((l1/(det[1]*hi),lo/(det[0]*h1))):
                    if q>best:best=q;arg=(i,j,side)
            row=dict(first=[a,b],second=[c,d],ratio=str(best),ray=arg)
            seen.append(row)
            if (a,b,c,d)==(1,0,0,1):identity=best
    if identity is None:
        identity=cap
    best=min([cap]+[F(d['ratio']) for d in seen])
    return dict(bounds=norms,harmonic_identity_lower=(identity-1)/(identity+1),
        every_GL2Z_lower=(best-1)/(best+1),det=det,matrices=seen)


def main():
    audit=trial.write_inputs()
    Path('core.hpp').write_text(pinned(CORE))
    base=constant(pinned(SPLINE),'CPP').replace('int main(int argc,char**argv){',
        'int unused_original_spline_main(int argc,char**argv){')
    extra=constant(pinned(ENERGY),'SOURCE').split('Measure whole(int t){')[0]
    if base.count('int unused_original_spline_main')!=1 or 'Measure integrate(' not in extra:
        raise ValueError('unexpected solver layout')
    Path('rational-period.cpp').write_text(base+extra+MAIN)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','rational-period.cpp','-o','rational-period'],check=True)
    subprocess.run(['./rational-period'],check=True)
    rows=Path('actual-rational-torus-directed-period-energies.txt').read_text().splitlines()
    M=[];work=[]
    for j,line in enumerate(rows):
        tok=line.split()
        if int(tok[0])!=(0,47)[j] or len(tok)!=10:raise ArithmeticError('missing certified phase')
        v=[F.from_float(float(n)) for n in tok[1:7]]
        M.append([(v[i],v[i+1]) for i in (0,2,4)])
        work.append(list(map(int,tok[7:])))
    if len(M)!=2:raise ArithmeticError('need both true endpoints')
    answer=separation(M)
    result=dict(identity=float(answer['harmonic_identity_lower']),all_classes=float(answer['every_GL2Z_lower']),
        determinants=list(map(float,answer['det'])),enumerated=len(answer['matrices']),
        integration=work,trial=audit,energy=[[[float(a),float(b)] for a,b in matrix] for matrix in M])
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)
    with open('actual-rational-torus-complete-harmonic-metric-separation.json','w') as f:
        json.dump(dict(summary=result,certificate=answer),f,default=str)
if __name__=='__main__':main()
