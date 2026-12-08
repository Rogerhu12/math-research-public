"""Check the saved thirteen thousand material-time addresses on the new forward chart."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess
import numpy as np
import recentered as original

RESIDUAL=r'''
long long checked=0, passed=0, leftn=0;
ofstream leftover,stats,prices;
void leaf(const Slab&x,const Slab&u,double a,double b,array<int,3>dep,int t,int cell,
          long long code,int depth,int extra,unsigned int suffix){
    checked++;MetricPair pp;
    if(test(x,u,a,b,pp)){passed++;return;}
    if(extra==12){
        int limit=0;for(int q:{485,490,500,520,550,600,650,750,850,950,1000,1100,1500})
            if(fits(pp,I(q)/1000)){limit=q;break;}
        leftn++;leftover<<t<<" "<<cell<<" "<<code<<" "<<depth<<" "<<extra<<" "<<suffix<<" "<<limit<<"\n";
        return;
    }
    int d=dep[0]<=dep[1]?0:1;
    if(dep[0]+dep[1]>=4*(dep[2]+1))d=2;
    Slab x0,x1,u0,u1;divideS(x,x0,x1,d);divideS(u,u0,u1,d);
    double mi=.5*(a+b);dep[d]++;
    leaf(x0,u0,a,d==2?mi:b,dep,t,cell,code,depth,extra+1,(suffix<<1));
    leaf(x1,u1,d==2?mi:a,b,dep,t,cell,code,depth,extra+1,(suffix<<1)|1);
}
int inspect(int begin,int finish){
    setup();is_chart=false;eps=I(480)/1000;
    Bank atlas("previous/complete-forward-area-shear-material-charts.bin",81,73,68),g("world/target-control-two.bin",81,73,1);
    target_net=g.evaluate(0);target_second.resize(n*m);
    for(int k=0;k<n*m;k++){auto z=jets(target_net[k]);for(int j=0;j<3;j++)target_second[k].s2[j]=z[j+2];}
    ifstream in("previous/remaining-forward-chart-"+to_string(begin)+".txt");if(!in)throw 51;
    leftover.open("world/remaining-forward-images-"+to_string(begin)+".txt");
    stats.open("world/truly-local-forward-image-counts-"+to_string(begin)+".txt");
    int tt,cell,level,price;long long address,inputs=0;bool have=bool(in>>tt>>cell>>level>>address>>price);
    auto X=loadphase(begin),U=atlas.evaluate(begin);add_identity(U);
    for(int t=begin;t<finish;t++){
        auto Y=loadphase(t+1),V=atlas.evaluate(t+1);add_identity(V);
        while(have&&tt==t){
            if(cell<0||cell>=n*m||level<0||level>19||address<0)throw 53;
            Slab x{{X[cell],Y[cell]}},u{{U[cell],V[cell]}};double lo=0,hi=1;
            long long copy=address;int letters[20];array<int,3>dep{0,0,0};
            for(int j=level-1;j>=0;j--){letters[j]=copy%8;copy/=8;}
            if(copy!=1)throw 54;
            for(int j=0;j<level;j++){
                int e=letters[j],d=e/2;if(d>2)throw 55;dep[d]++;
                Slab x0,x1,u0,u1;divideS(x,x0,x1,d);divideS(u,u0,u1,d);
                x=e%2?x1:x0;u=e%2?u1:u0;if(d==2){if(e%2)lo=.5*(lo+hi);else hi=.5*(lo+hi);}
            }
            leaf(x,u,lo,hi,dep,t,cell,address,level,0,0);
            inputs++;have=bool(in>>tt>>cell>>level>>address>>price);
        }
        X=move(Y);U=move(V);
        stats<<t<<" "<<inputs<<" "<<checked<<" "<<passed<<" "<<leftn<<"\n";stats.flush();
        cout<<"local new-chart images "<<t<<" input "<<inputs<<" checked "<<checked<<" pass "<<passed<<" still "<<leftn<<endl;
    }
    return have?56:0;
}
}
int main(int argc,char**argv){return registered_metric::inspect(stoi(argv[1]),stoi(argv[2]));}
'''
def main():
    # Compile the identical physical and material enclosure, replacing only the saved-address driver.
    import ast
    tree=ast.parse(Path(original.__file__).read_text())
    f=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='main')
    stop=next(i for i,x in enumerate(f.body) if isinstance(x,ast.Expr) and isinstance(x.value,ast.Call)
              and ast.unparse(x.value.func)=='subprocess.run')
    f.body=f.body[:stop];scope=dict(vars(original))
    exec(compile(ast.fix_missing_locations(ast.Module(body=[f],type_ignores=[])),'<retained-height>','exec'),scope)
    scope['main']()
    p=Path('replay.cpp').read_text();p=p[:p.index('int more=0;')]+RESIDUAL
    Path('images.cpp').write_text(p)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','images.cpp','-o','images'],check=True)
    def run(i):subprocess.run(['./images',str(i),str(i+17)],check=True)
    with ThreadPoolExecutor(max_workers=2) as workers:list(workers.map(run,(0,17,34,51)))
    rows=[np.loadtxt(f,dtype=np.int64)[-1,1:] for f in Path('world').glob('truly-local-forward-image-counts-*.txt')]
    totals=np.sum(rows,axis=0).tolist()
    if totals[0]!=13908:raise ValueError(totals)
    print('all new material image residual final',totals,flush=True)
if __name__=='__main__':main()
