"""Revisit only the union of the retained material-time focal cells with
the new strictly enclosed rational areas on sixteen intervals per piece.
A shared address tree skips complete proven sets at their first success."""
from pathlib import Path
import json,subprocess
import numpy as np
from flint import arb,ctx
from complete_rational_geometry import bound
from real_rational_slabs import prepare,source
DRIVER=r'''
struct Address{int child[6]{},number=0;bool leaf=false;};vector<Address> addr(1);map<int,int> roots[208];ofstream midAreaAddressOutput,stats2;
I heights[208][65],semi[208];int parts=0,now=-1;double sraw;long long covered=0,evaluate=0,extra=0,midAreaPassCount=0,unresolved=0;
int node(){addr.emplace_back();return int(addr.size())-1;}
I ratio(const Coord&c){
 I old=raw_radius(c);double amax=0;
 for(int i=0;i<parts;i++){
    double lo=max(c.lo,double(i)/parts),hi=min(c.hi,double(i+1)/parts);if(hi<lo)continue;
    I l=I(lo)*parts-i,h=I(hi)*parts-i,dx=heights[now][i+1]-heights[now][i];
    I z=heights[now][i]+I(l.l,h.h)*dx;
    double l0=max(0.,l.l),r0=min(1.,h.h);
    double qm=.25;if(l0>.5)qm=(I(l0)*(1-I(l0))).h;else if(r0<.5)qm=(I(r0)*(1-I(r0))).h;
    amax=max(amax,(z+I(qm)*semi[now]/(2*parts*parts)).h);
 }
 if(amax<=0)throw 9;return I(max(sraw,min(old.h,(rq*root(I(amax)/amin0)).h)));
}
void descend(const Mixed&q,const Coord&c,int axis,Mixed&l,Mixed&h,Coord&cl,Coord&ch){
 cl=ch=c;if(axis==2){cl.hi=ch.lo=.5*(c.lo+c.hi);return;}
 splitj(q.a,l.a,h.a,axis);splitj(q.b,l.b,h.b,axis);divideP(q.d,l.d,h.d,axis);
 if(axis==0){cl.a++;ch.a++;cl.ia=2*c.ia;ch.ia=2*c.ia+1;}else{cl.b++;ch.b++;cl.ib=2*c.ib;ch.ib=2*c.ib+1;}
}
void extend(const Mixed&q,const Coord&c,int key,string path,int depth,int& budget){
 extra++;budget--;r=ratio(c);auto d=decide(q,c);
 if(d.pass){midAreaPassCount++;return;}
 if(depth>=32||budget<=0){unresolved++;midAreaAddressOutput<<now<<" "<<key<<" "<<path<<'\n';return;}
 int axis=d.split;
 if(c.hi-c.lo>1./4096 && depth%3==0)axis=2;
 if((axis==0?c.a:c.b)>=26&&axis<2)axis=2;
 Mixed l,h;Coord cl,ch;descend(q,c,axis,l,h,cl,ch);extend(axis==2?q:l,cl,key,path+char('0'+2*axis),depth+1,budget);extend(axis==2?q:h,ch,key,path+char('1'+2*axis),depth+1,budget);
}
void descend_tree(int ix,const Mixed&q,const Coord&c,int key,string path){
 evaluate++;r=ratio(c);if(decide(q,c).pass){covered+=addr[ix].number;midAreaPassCount++;return;}
 if(addr[ix].leaf){covered++;int budget=60000;extend(q,c,key,path,0,budget);return;}
 for(int a=0;a<3;a++){
    int low=addr[ix].child[2*a],hi=addr[ix].child[2*a+1];if(!low&&!hi)continue;
    Mixed l,h;Coord cl,ch;descend(q,c,a,l,h,cl,ch);
    if(low)descend_tree(low,a==2?q:l,cl,key,path+char('0'+2*a));if(hi)descend_tree(hi,a==2?q:h,ch,key,path+char('1'+2*a));
 }
}
int main(){
 setup();ifstream g("previous/remaining-addresses-after-the-certified-interior-areas.txt");
 int ph,id;string path;int nold=0;
 while(g>>ph>>id>>path){
   if(ph<0||ph>=208||id<0||id>=n*m||path.empty())return 3;auto&rt=roots[ph][id];if(!rt)rt=node();int ix=rt;addr[ix].number++;
   for(char c:path){int a=c-'0';if(a<0||a>=6||addr[ix].leaf)throw 4;int ch=addr[ix].child[a];if(!ch){ch=node();addr[ix].child[a]=ch;}ix=ch;addr[ix].number++;}
   if(addr[ix].number!=1)return 7;addr[ix].leaf=true;nold++;
 }if(!g.eof()||nold!=17)return 8;
 ifstream nf("intermediate-area-nodes.txt");int npieces;nf>>parts>>npieces;if(parts!=16)return 2;
 for(int k=0;k<npieces;k++){double v;nf>>ph>>v;semi[ph]=v;for(int j=0;j<=parts;j++){nf>>v;heights[ph][j]=v;}}
 if(!nf)return 9;ifstream f("rational-geometry-metadata.txt");double rr,al;f>>rr>>al>>nx>>ny;rq=rr;amin0=al;ifstream sc("prior-schur-radius.txt");if(!(sc>>sraw))return 18;
 for(int i=0;i<nx;i++)for(int j=0;j<ny;j++)f>>coeff[i][j];for(int i=0;i<4;i++)for(int j=0;j<4;j++){double v;f>>v;derivlim[i][j]=v;}
 midAreaAddressOutput.open("world/remaining-addresses-after-the-final-seventeen-focal-cells.txt");stats2.open("world/rational-focal-cover-after-the-interior-time-area-integrals.txt");
 for(int i=0;i<208;i++){double a,b,s;if(!(f>>a>>b>>s))return 14;areaL=a;areaR=b;areaC=s;if(roots[i].empty())continue;now=i;
 auto A=readnet(2*i),B=readnet(2*i+1);long long before=covered,prev=unresolved;
 for(auto cell:roots[i]){Mixed q;int id=cell.first;net6(A[id],q.a.data());net6(B[id],q.b.data());for(int x=0;x<6;x++)for(int y=0;y<6;y++)q.d[x][y]=subv(B[id][x][y],A[id][x][y]);Coord c;c.ia=id/m;c.ib=id%m;descend_tree(cell.second,q,c,id,"");}
 cout<<"last-17-phase "<<i<<" "<<covered-before<<" "<<unresolved-prev<<endl;stats2<<i<<" "<<covered-before<<" "<<unresolved-prev<<" "<<evaluate<<" "<<extra<<endl;}
 cout<<"new-area-focal-coverage "<<nold<<" "<<covered<<" "<<evaluate<<" "<<extra<<" "<<midAreaPassCount<<" "<<unresolved<<endl;if(covered!=nold)return 15;return 0;
}
'''
def main():
 ctx.prec=176;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
 ar=json.loads((p/'proved-interior-rational-area-upper-banks-on-the-retained-focal-pieces.json').read_text())
 ph={int(v.split()[0]) for v in (p/'remaining-addresses-after-the-certified-interior-areas.txt').read_text().splitlines()};assert 0<len(ph)<=17
 lines=[str(ar['parts'])+' '+str(len(ph))]
 for i in sorted(ph):
    b=ar['records'][str(i)];vals=[b['negative_second_area_derivative_upper'],*b['node_upper']]
    lines.append(str(i)+' '+' '.join(format(bound(v,1),'.17g') for v in vals))
 Path('intermediate-area-nodes.txt').write_text('\n'.join(lines)+'\n')
 w0=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
 ff=np.load(p/'integer_material_translations_and_rational_world_rotations_for_all_five_actual_sections.npz')
 g=json.loads((p/'accurate_real_area_and_certified_surviving_focal_and_ball_ratios_on_actual_positive_pairs.json').read_text())
 aa=json.loads((p/'all_true_raw_area_bounds_on_the_208_unbowed_material_rational_pairs.json').read_text())
 tight=json.loads((p/'complete-tight-areas-of-the-incident-actual-rational-focal-knots.json').read_text())
 D=json.loads((p/'true-initial-diameter-after-four-parameter-stationarity.json').read_text())
 if not D['proved_cap']:raise ArithmeticError('initial diameter required')
 raw=arb(int(w0['dnum']))/(10*int(w0['dden']))*(arb(aa['raw_area_range'][0])/arb(g['initial_area'][1])).sqrt()
 old=float(np.nextafter(float(raw.lower()),-np.inf));Path('prior-schur-radius.txt').write_text(format(old,'.17g'))
 for row in aa['time_bounds']:
    i=int(row['index'])
    if i in ph:row['area0']=tight[str(i)];row['area1']=tight[str(i+1)]
 w={a:w0[a] for a in ('controls','denominator','material_weight_controls')};w['dnum']=D['numerator'];w['dden']=D['denominator']
 prepare(w,ff,g,aa,ph)

 sourceb=source(w['controls']);sourceb=sourceb[:sourceb.rindex('int main(){')]
 Path('interior-area-focal.cpp').write_text(sourceb+DRIVER);subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','interior-area-focal.cpp','-o','interior-focal'],check=True)
 subprocess.run(['./interior-focal'],check=True)
if __name__=='__main__':main()
