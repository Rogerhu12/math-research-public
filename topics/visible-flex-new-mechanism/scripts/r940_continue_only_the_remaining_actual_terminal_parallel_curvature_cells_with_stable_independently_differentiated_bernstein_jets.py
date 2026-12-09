"""Carry the original position net and all five differentiated nets
independently on the as-yet unpriced signed terminal curvature cells."""
from pathlib import Path
import json,subprocess,re
import numpy as np
from flint import arb,ctx
import spline,finite_cov
from whole_critical_sections import PRE
from true_changed_terminal_and_parallel_motion import qa
from actual_changed_terminal_full_grid import CPP as PAID
CPP=PAID[:PAID.index('long long totalgeo')]
CPP=CPP.replace('bool integral(const P&p,I&A,I&M,bool&hit)', 'bool integral(const P&p,const DJ&z,I&A,I&M,bool&hit)')
CPP=CPP.replace('auto J=jets(p);','V J[5];for(int k=0;k<5;k++){J[k]=z[0].v[k];for(int u=1;u<36;u++)cover(J[k],z[u].v[k]);}')
CPP+=r'''
long long price_count=0,price_ok=0,price_rem=0;ofstream still;
void next_box(const P&p,const DJ&z,int id,int oldd,unsigned long long oldc,string path,int&budget){
 price_count++;budget--;I a,h;bool hit=false;reg_pass=strict_pass=false;
 if(integral(p,z,a,h,hit)&&strict_pass){price_ok++;return;}
 if(path.size()>=19||budget<=0){price_rem++;still<<id<<" "<<oldd<<" "<<oldc<<" "<<(path.empty()?"-":path)<<'\n';return;}
 int axis=(oldd+path.size())%2;DJ zl,zh;P pl,ph;divideP(p,pl,ph,axis);splitj(z,zl,zh,axis);
 next_box(pl,zl,id,oldd,oldc,path+'0',budget);next_box(ph,zh,id,oldd,oldc,path+'1',budget);
}
int main(){
 setup();ifstream in("terminal-world-bumps.txt");int k;in>>k;
 for(int i=0;i<k;i++){Bump z;double v;in>>z.kind;for(V*p:{&z.c,&z.u,&z.d})for(auto&a:*p){in>>v;a=v;}in>>v;z.h=v;in>>v;z.a=v;fields.push_back(z);}
 double plusR,minusR,weakR;in>>plusR>>minusR>>weakR;if(!in||plusR<=0||minusR<=0||weakR<=0)return 7;rp=plusR;rm=minusR;reg_radius=weakR;
 auto X=loadphase(0);ifstream f("verified-signed-terminal-root-addresses.txt");
 still.open("world/remaining-stable-jet-signed-terminal-curvature-cells.txt");int id,dep,prior,nold=0;unsigned long long code;
 while(f>>id>>dep>>code>>prior){if(id<0||id>=int(X.size())||dep<0||dep>22||!prior)return 10;
   P a=X[id];DJ z;net6(a,z.data());for(int j=0;j<dep;j++){int bit=(code>>(dep-1-j))&1,ax=j%2;DJ zl,zh;P al,ah;
      divideP(a,al,ah,ax);splitj(z,zl,zh,ax);a=bit?ah:al;z=bit?zh:zl;}
   int budget=1800;next_box(a,z,id,dep,code,"",budget);nold++;
 }if(!f.eof()||nold!=3971)return 8;
 cout<<"stable-actual-terminal-focal "<<nold<<" "<<price_count<<" "<<price_ok<<" "<<price_rem<<endl;return 0;}
'''
def main():
 ctx.prec=192;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
 q=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
 k=np.load(p/'actual_world_endpoint_strains_curvature_pressure_and_the_registered_endpoint_mean.npz')
 res=np.load(p/'true_area_preserving_parallel_torus_schedule_and_one_positive_common_density.npz')
 K=q['controls'];D=int(q['denominator']);c=res['reference_controls'][-1];field=[]
 if not np.all(res['reference_controls'][0]==0):raise ArithmeticError('initial must be the original world')
 for i in np.flatnonzero(c):field.append((int(k['kind'][i]),k['center'][i],k['axis'][i],k['width'][i],k['direction'][i],c[i]))
 lines=[str(len(field))];fmt=lambda a:format(float(a),'.17g')
 for kind,o,v,h,d,a in field:lines.append(' '.join([str(kind),*map(fmt,o),*map(fmt,v),*map(fmt,d),fmt(h),fmt(a)]))

 earlier=json.loads((p/'complete-terminal-parallel-regularity-across-every-actual-cell.json').read_text())
 first=earlier['previously_passed_cells'];total_cells=K.shape[1]*K.shape[2]
 if first!=22 or earlier['all_material_cells']!=total_cells or earlier['regularity_pending'] or earlier['two_signed_pending']!=3971:raise ArithmeticError('whole-terminal proof identity')
 # The previous GCC write used a two-character C++ literal instead of LF.
 # Recover the exact original concatenation, and replay it byte for byte.
 raw=(p/'remaining-focused-terminal-cells-at-the-signed-parallel-thresholds.txt').read_text()
 sep=str((ord(chr(92))<<8)+ord('n'))
 rows=re.findall(r'(\d+) (\d+) (\d+) ([01])'+sep,raw)
 if ''.join(' '.join(row)+sep for row in rows)!=raw or len(rows)!=3971:raise ArithmeticError(('address decoding',len(rows),raw[:100]))
 for row in rows:
    cell,depth,route,reg=map(int,row)
    if not(22<=cell<total_cells and 0<=depth<=22 and 0<=route<2**depth and reg==1):raise ArithmeticError(row)
 if len(set(rows))!=len(rows):raise ArithmeticError('duplicate address')
 Path('verified-signed-terminal-root-addresses.txt').write_text(''.join(' '.join(row)+'\n' for row in rows))
 xs=(p/'complete-terminal-physical-integrals.txt').read_text().split()
 if int(xs[-1]):raise ArithmeticError('missing integral leaf')
 iv=lambda a,b:qa(float(a)).union(qa(float(b)))
 g=json.loads((p/'accurate_real_area_and_certified_surviving_focal_and_ball_ratios_on_actual_positive_pairs.json').read_text())
 old=json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text())['all_records'][-1]['areas'][-1]
 a0=arb(g['initial_area'][0]).union(arb(g['initial_area'][1]));A=arb(old[0]).union(arb(old[1]))+iv(*xs[:2]);S=(a0/A).sqrt()
 h=iv(*xs[2:4])/(S*A);d=qa(res['offset'][-1]);r=arb(263241983)/10**9;M=r*(1-2*d*h).sqrt()
 vals=[(M+d)/S,(M-d)/S,abs(d)/S];upp=[np.nextafter(float(z.upper()),np.inf) for z in vals]
 if not all(qa(v)>z and z>0 for z,v in zip(vals,upp)):raise ArithmeticError('sign thresholds')
 lines.append(' '.join(format(x,'.17g') for x in upp));Path('terminal-world-bumps.txt').write_text('\n'.join(lines)+'\n')
 (K[-1].astype(float)/D).tofile(out/'world-time-spline-sites.bin')
 code=spline.CPP.split('int main(int argc,char**argv){')[0].replace('constexpr int n=81,m=73;',f'constexpr int n={K.shape[1]},m={K.shape[2]};')
 Path('terminal-physical-focal.cpp').write_text(code+finite_cov.SOURCE.split('double nupper')[0]+PRE+CPP);subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','terminal-physical-focal.cpp','-o','terminal-focal'],check=True)

 result=subprocess.run(['./terminal-focal'],check=True,capture_output=True,text=True);print(result.stdout,flush=True);(out/'world-time-spline-sites.bin').unlink()
 val=list(map(int,result.stdout.strip().split()[-4:]));rr=dict(only_original_remaining=val[0],new_visits=val[1],new_signed_positive=val[2],remaining_signed=val[3],full_offset_regularity_previously_proved=True)
 (out/'signed-curvature-on-the-remaining-actual-parallel-endpoint-cells.json').write_text(json.dumps(rr))
if __name__=='__main__':main()
