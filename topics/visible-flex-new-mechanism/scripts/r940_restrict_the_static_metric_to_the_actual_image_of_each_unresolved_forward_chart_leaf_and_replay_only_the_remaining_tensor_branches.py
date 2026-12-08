"""Replay the original unresolved subtrees with exact recentering of the static metric on the actual material image boxes."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import ast
import subprocess
import numpy as np
import new_chart_gram

FIELDS=r'''
vector<P> target_net;
struct R2{V s2[3];};vector<R2> target_second;
array<I,6> weights1(int deg,I t){
    array<I,6>a{};a[0]=I(1);
    for(int j=1;j<=deg;j++)for(int k=j;k>=0;k--)
        a[k]=(k==j?I(0):(1-t)*a[k])+(k==0?I(0):t*a[k-1]);
    return a;
}
V point_value(const P&p,int du,int dv,I x,I y){
    auto a=weights1(5-du,x),b=weights1(5-dv,y);V out{};
    for(int i=0;i<6-du;i++){
        V l{};for(int j=0;j<6-dv;j++){
            V v=p[i][j];
            if(du)v=scalev(5,subv(p[i+1][j],v));
            if(dv)v=scalev(5,subv(p[i][j+1],v));
            l=addv(l,scalev(b[j],v));
        }
        out=addv(out,scalev(a[i],l));
    }return out;
}
I fraction(I d,const Partition&z,int i){return I(.5)+d/width(z,i);}
V recentered(const Part&a,const Part&b,double shear){
    int idx=a.i*m+b.i;const P &p=target_net[idx];
    I x=fraction(a.dx,A,a.i),y=fraction(b.dx,B,b.i);
    I cx(mid(x)),cy(mid(y)),rx=x-cx,ry=y-cy;
    V val=transformed(point_value(p,0,0,cx,cy),I(shear));
    V dx=transformed(point_value(p,1,0,cx,cy),I(shear));
    V dy=transformed(point_value(p,0,1,cx,cy),I(shear));
    V xx=transformed(target_second[idx].s2[0],I(shear));
    V xy=transformed(target_second[idx].s2[1],I(shear));
    V yy=transformed(target_second[idx].s2[2],I(shear));
    return addv(addv(val,addv(scalev(rx,dx),scalev(ry,dy))),
                addv(addv(scalev(sq(rx)/2,xx),scalev(rx*ry,xy)),scalev(sq(ry)/2,yy)));
}
bool local_fields(const Slab&U,double,double,Bound&out){
    V q=range(U);auto x=pieces(q[0],A),y=pieces(q[1],B);if(x.empty()||y.empty())return false;
    Locus p=snap(mid(q[0]),mid(q[1]));
    V g=point_value(target_net[p.i*m+p.j],0,0,fraction(displacement(p.x,A,p.i),A,p.i),fraction(displacement(p.y,B,p.j),B,p.j));
    out.shear=mid(g[1])/mid(g[0]);if(!isfinite(out.shear))return false;bool first=true;
    for(auto &a:x)for(auto &b:y){V box=recentered(a,b,out.shear);if(first)out.g=box;else cover(out.g,box);first=false;}
    return true;
}
'''
DRIVER=r'''
int more=0;long long newly=0,old_proved=0,checked=0,remain=0,per_patch=0;
ofstream diagnostic,newleft;
void replay(const Slab&x,const Slab&u,long long addr,int lv,double lo,double hi,array<int,3>dep,
            const map<long long,int>&trie, bool previous_leaf, int added,int t,int cell){
    checked++;per_patch++;MetricPair pp;
    auto info=trie.find(addr);
    if(!previous_leaf&&info==trie.end())throw 39;
    int mask=previous_leaf?0:info->second;
    bool final=previous_leaf||mask==0;
    if(test(x,u,lo,hi,pp)){newly++;if(final)old_proved++;return;}
    if(final&&(added>=6||lv>=19||per_patch>2600)){
        remain++;int bound=0;for(int q:{500,550,600,650,700,800,900,975,1050,1300,2000,4000,8000})
            if(fits(pp,I(q)/1000)){bound=q;break;}
        newleft<<t<<" "<<cell<<" "<<lv<<" "<<addr<<" "<<bound<<"\n";
        if(remain<=3&&pp.ready){
            diagnostic<<t<<" "<<cell<<" "<<lv<<" bounds ";for(I y:pp.g)diagnostic<<y.l<<","<<y.h<<" ";for(I y:pp.G)diagnostic<<y.l<<","<<y.h<<" ";diagnostic<<"\n";
        }
        return;
    }
    int d=0;
    if(final){
        d=dep[0]<=dep[1]?0:1;if(dep[0]+dep[1]>=4*(dep[2]+1))d=2;
        mask=3<<(2*d);
    }else{
        for(int k=0;k<3;k++)if(mask&(3<<(2*k)))d=k;
        if(mask&~(3<<(2*d)))throw 43;
    }
    Slab x0,x1,u0,u1;divideS(x,x0,x1,d);divideS(u,u0,u1,d);double mi=.5*(lo+hi);dep[d]++;
    if(mask&(1<<(2*d)))replay(x0,u0,addr*8+2*d,lv+1,lo,d==2?mi:hi,dep,trie,final,added+int(final),t,cell);
    if(mask&(2<<(2*d)))replay(x1,u1,addr*8+2*d+1,lv+1,d==2?mi:lo,hi,dep,trie,final,added+int(final),t,cell);
}
int inspect(int begin,int finish){
    setup();is_chart=false;eps=I(480)/1000;
    Bank atlas("previous/complete-forward-area-shear-material-charts.bin",81,73,68),g("world/target-control-two.bin",81,73,1);
    target_net=g.evaluate(0);target_second.resize(n*m);
    for(int k=0;k<n*m;k++){auto z=jets(target_net[k]);for(int j=0;j<3;j++)target_second[k].s2[j]=z[j+2];}
    ifstream in("previous/unresolved-common-metric-"+to_string(begin)+".txt");if(!in)throw 41;
    newleft.open("world/remaining-forward-chart-"+to_string(begin)+".txt");
    diagnostic.open("world/forward-chart-recentered-bounds-"+to_string(begin)+".txt");
    ofstream counts("world/forward-chart-recentered-counts-"+to_string(begin)+".txt");
    int tt,cell,level,price;long long address,inputs=0;bool have=bool(in>>tt>>cell>>level>>address>>price);
    auto X=loadphase(begin),U=atlas.evaluate(begin);add_identity(U);
    for(int t=begin;t<finish;t++){
        auto Y=loadphase(t+1),V=atlas.evaluate(t+1);add_identity(V);
        for(int p=0;p<n*m;p++)if(have&&tt==t&&cell==p){
            map<long long,int> masks;while(have&&tt==t&&cell==p){
                long long code=(1LL<<(3*level))+address;masks[code]=0;
                while(code>1){int j=code%8;code/=8;masks[code]|=1<<j;}inputs++;
                have=bool(in>>tt>>cell>>level>>address>>price);
            }
            per_patch=0;replay(Slab{{X[p],Y[p]}},Slab{{U[p],V[p]}},1,0,0,1,{0,0,0},masks,false,0,t,p);
        }
        X=move(Y);U=move(V);counts<<t<<" "<<inputs<<" "<<checked<<" "<<newly<<" "<<remain<<"\n";counts.flush();
        cout<<"new material image enclosure on prior remaining leaves "<<t<<" input "<<inputs<<" checks "<<checked<<" pass "<<newly<<" remaining "<<remain<<endl;
    }
    if(have)throw 42;
    return 0;
}
}
int main(int argc,char**argv){return registered_metric::inspect(stoi(argv[1]),stoi(argv[2]));}
'''
def main():
    # Reuse its source preparation through the generated C++ unit, before any compilation or evaluation.
    p=Path('new_chart_gram.py').read_text();tree=ast.parse(p)
    func=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='main')
    stop=next(i for i,x in enumerate(func.body) if isinstance(x,ast.Expr) and
              isinstance(x.value,ast.Call) and ast.unparse(x.value.func)=='subprocess.run')
    func.body=func.body[:stop]
    ns=dict(vars(new_chart_gram));exec(compile(ast.fix_missing_locations(ast.Module(body=[func],type_ignores=[])),'<mesh-source-preparation>','exec'),ns)
    ns['main']();s=Path('forward_gram.cpp').read_text()
    a=s.index('bool local_fields(');b=s.index('D firsts(',a);s=s[:a]+FIELDS+s[b:]
    a=s.index('long long ok,pending,calls,start');s=s[:a]+DRIVER
    Path('replay.cpp').write_text(s)
    subprocess.run(['g++','-O3','-ffp-contract=off','-fno-fast-math','-std=c++17','replay.cpp','-o','replay'],check=True)
    def go(i):subprocess.run(['./replay',str(i),str(i+17)],check=True)
    with ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(go,(0,17,34,51)))
    rows=[]
    for f in Path('world').glob('forward-chart-recentered-counts-*.txt'):
        a=np.loadtxt(f,dtype=np.int64);rows.append(a[-1,1:])
    print('recentered all true chart original residual branches', np.sum(rows,axis=0).tolist(),flush=True)
if __name__=='__main__':main()
