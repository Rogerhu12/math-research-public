from pathlib import Path
import subprocess,concurrent.futures,hashlib,json,sys
JS=r"""
'use strict';
let D=31, I=x=>x,Z=0,plus=(a,b)=>a+b,neg=a=>-a,sub=(a,b)=>a-b,mul=(a,b,...c)=>c.reduce((x,y)=>x*y,a*b),div=(x,y)=>x/y,root=Math.sqrt;
function series(){return Array(D+1).fill(0)}
function total(a){let z=0;for(let j=0;j<=D;j++)z+=a[j];return z}
function add(a,b){let z=series();for(let j=0;j<=D;j++)z[j]=a[j]+b[j];return z}
function scale(a,b){let z=series();for(let j=0;j<=D;j++)z[j]=a[j]*b;return z}
function conv(a,b,r=0){let z=series();for(let j=r;j<=D;j++){let x=0;for(let i=0;i<=j;i++)x+=a[i]*b[j-i];z[j-r]=x}return z}
function ode(j,L,r,u0,v0,a=series(),b=series()){
 // derivatives j*h*v + h*a and j*h*L*u + h*b
 const x=series(),y=series(),J=mul(j,r),K=mul(J,L);
 x[0]=I(u0);y[0]=I(v0);
 for(let l=1;l<=D;l++){
   x[l]=div(plus(mul(J,y[l-1]),mul(r,a[l-1])),l);
   y[l]=div(plus(mul(K,x[l-1]),mul(r,b[l-1])),l);
 }
return [x,y]}
function run(t,b,N,detail=false){
 const cells=t;
 let finite=[],blocks=[],F=I(1),P=Z,z=Z,w=I(1),v=Z;
 function forward(x,y,c,s,L){
   return [plus(mul(x,c),mul(y,div(s,L))),plus(mul(y,c),mul(x,s))]
 }
 for(let [a,d,k] of cells){
   let l=mul(a,b);let dir=l>0?1:-1;l=mul(l,dir);
   let L=mul(dir,l,l),r=div(d,mul(l,k));
   for(let i=0;i<k;i++){
     let [f,p]=ode(1,L,r,F,P),[c,s]=ode(1,L,r,1,0);
     let h={L,r,g:conv(p,p),fp:conv(f,p),basis:[],data:[]};
     h.g[0]=plus(h.g[0],1);
     let f1=total(f),p1=total(p);
     z=plus(z,div(total(s),mul(L,F,f1)));
     F=f1;P=p1;
     for(let j=1;j<=(detail?Math.max(N,6):Math.ceil(N/2));j++){
       let [a,b]=ode(2*j,L,r,1,0);h.basis[j]=[a,b,total(a),total(b)];
     }
     [w,v]=forward(w,v,...h.basis[1].slice(2),L);
     finite.push(h);
     if(i===k-1)blocks.push([F,P,z])
   }
 }
 let q=div(neg(v),w),Q=mul(q,q);
 if(q<=0)throw Error("end");
 let a=div(plus(F,div(P,q)),2),c=div(sub(F,div(P,q)),2);
 let tail={L:Q,fp:series(),g:series(),data:[],end:true};
 tail.g[0]=mul(Q,a,a);tail.g[1]=sub(1,mul(2,Q,a,c));tail.g[2]=mul(Q,c,c);
 tail.fp[0]=mul(q,a,a);tail.fp[2]=mul(-1,q,c,c);
 function source(h,d,k){
  let H=series(),qH=series(),r=h.end?1:0;
  for(let e=1;e<d;e++)for(let i=-e;i<=e;i+=2){
    let j=k-i,f=d-e;if(Math.abs(j)>f)continue;
    let x=h.data[e][Math.abs(i)],y=h.data[f][Math.abs(j)];
    H=add(H,scale(conv(x.U,y.U),h.L));
    if(i&&j)H=add(H,scale(conv(x.V,y.V),-Math.sign(i*j)));
    if(f>1)qH=add(qH,conv(x.U,y.H))
  }
  if(d>2)H=add(H,scale(conv(h.g,qH,r),-1));

  return {H,A:scale(conv(h.fp,H,r),-1),B:scale(conv(h.g,H,r),-2*k)}
 }
 let J=Z,C=Z,M=Z,R={};
 for(let d=1;d<=N;d++){
   for(let h of [...finite,tail])h.data[d]=[];
   for(let k=d%2;k<=Math.min(d,N+1-d);k+=2){
     let x=d===1?div(-1,2):Z,y=Z,l=2*k,m=I(1),n=Z;
     for(let h of finite){
       let {H,A,B}=source(h,d,k),[U,V]=ode(l,h.L,h.r,x,y,A,B);
       h.data[d][k]={U,V,H};x=total(U);y=total(V);
       if(k>1)[m,n]=forward(m,n,...h.basis[k].slice(2),h.L)
     }
     let {H,A,B}=source(tail,d,k),U=series(),V=series();
     for(let j=1;j<D;j++){
       let w=div(neg(plus(B[j],mul(q,A[j]))),mul(q,2*j+l));
       let zz=sub(mul(q,A[j]),B[j]);

       let v=j===k?Z:div(zz,mul(q,2*j-l));
       U[j]=div(sub(w,v),mul(2,q));V[j]=div(plus(w,v),2);
     }
     let delta=sub(plus(y,mul(q,x)),plus(total(V),mul(q,total(U))));
     let s=k>1?div(neg(delta),plus(n,mul(q,m))):Z;
     let inc=sub(plus(x,mul(m,s)),total(U));
     if(k>0){U[k]=plus(U[k],inc);V[k]=sub(V[k],mul(q,inc))}
     tail.data[d][k]={U,V,H};
     if(k>1){
       let X=s,Y=Z;
       for(let h of finite){
         let z=h.data[d][k],[A,B,c,dd]=h.basis[k];
         z.U=add(z.U,add(scale(A,X),scale(B,div(Y,h.L))));
         z.V=add(z.V,add(scale(A,Y),scale(B,X)));
         [X,Y]=forward(X,Y,c,dd,h.L)
       }
     }
     if(k>1&&d===k)R['d'+l]=n+q*m;if(d===2&&k===2)C=sub(1,mul(2,s));
     if(d===3&&k===1)M=delta;
     if(k===1){R['r'+d]=delta;J=delta}
   }
 }
 const out={q,b,C,M,J,...R};
 if(detail){
  let top=plus(z,div(1,mul(F,plus(P,mul(q,F)))));
  Object.assign(out,{top,phi:w});
  blocks.forEach(([f,p,z],i)=>{out['f'+i]=f;out['p'+i]=p;out['z'+i]=z});
  for(let j=2;j<=Math.max(N,6);j++){
   let a=I(1),c=Z;
   for(let h of finite)[a,c]=forward(a,c,...h.basis[j].slice(2),h.L);
   out['d'+(2*j)]=plus(c,mul(q,a))
  }
 }
 return out
}
function solve(t,N=7,details=false){
 const A=run(t,1,3).M,B=mul(8,run(t,div(1,2),3).M);
 let b=root(sub(1,div(mul(3,A),mul(4,sub(A,B)))));
 if(!details)return {...run(t,b,N,details),A,B};
 let g=run(t,1,3,true),out={b,A,B,phi:g.phi,q:mul(b,g.q),C:mul(b,b,g.C),top:div(g.top,b)};
 for(let j=0;j<3;j++){
   out['f'+j]=g['f'+j];out['p'+j]=mul(b,g['p'+j]);out['z'+j]=div(g['z'+j],b)
 }
 for(let j=2;j<=6;j++)out['d'+(2*j)]=mul(b,g['d'+(2*j)]);
 return out
}
function geom(t,a){
 let F=1,P=0,Z=0,maxC=0,D=0,maxx,whereC;
 for(let i=0;i<=t.length;i++){
   let [A,phase]=i===t.length?[a.q/a.b,6]:t[i],l=A*a.b,L=l*Math.abs(l);
   for(let j=0;j<101;j++){
    let u=phase*j/100,c=L>0?Math.cosh(u):Math.cos(u),s=L>0?Math.sinh(u):Math.sin(u),f=F*c+P*s/Math.abs(l),p=P*c+l*F*s,z=Z+s/(Math.abs(l)*F*f);
    if(!(f>0))throw Error("bad f")
    let R=f/Math.hypot(1,p),k=L*R**3;
    if(Math.max(R,Math.abs(k))>maxC){maxC=Math.max(R,Math.abs(k));whereC=[i,j]}
    if(Math.hypot(1/f,z)>D){D=Math.hypot(1/f,z);maxx=[i,j]}
    if(j===100){F=f;P=p;Z=z}
   }
 }
 let top=Z+1/(F*(P+a.q*F));D=2*Math.max(D,top)
 return {D,maxC,whereC,maxx,top,rho:1/(D*maxC)}
}
const fs=require('fs'),cfg=JSON.parse(fs.readFileSync(process.argv[2],"utf8")),idx=+process.argv[3];
let seed=817123+idx*166655;
function rand(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
const rows=[];
let start=Date.now(),calls=0;
function log(a,z){console.log(a+' '+JSON.stringify({...z,idx,calls,seconds:(Date.now()-start)/1000}))}
function direct(t,N=11){calls++;let z=solve(t,N);if(!Number.isFinite(z.J)||!(z.b>.2&&z.b<3&&z.q>.12&&z.q<5))throw Error("bound");return z}
function point(t,N=13){let a=direct(t,N);return {...a,...geom(t,a)}}
function initialize(group){
 const phase=cfg.blocks[group];
 // The last rate and its phase can vary independently.
 return phase.flatMap(([a,h,n])=>Array.from({length:n},()=>[a,h/n,1]))
}
function move(t,path,c){
 let tx=t.map(([a,h,n],i)=>[a+path[i][0]*c,h+path[i][1]*c,n])
 if(tx.some(([a,h,n],i)=>!(a*t[i][0]>0&&Math.abs(a)>.13&&Math.abs(a)<4.&&h>.008&&h<.31)))throw Error("domain")
 return tx
}

const seeds=JSON.parse(fs.readFileSync("seeds.json","utf8"));
let vars;
function perturb(t,r,u){
 let [i,j]=r,a=t[i].slice(),z=t.slice();
 a[j]+=u;z[i]=a;return z
}

const names=["r5","r7","r9","r11"],tol=[4e-10,1e-8,3e-7,6e-6];
function gauss(v){
 let z=v.map((a,i)=>a.concat(v.map((_,j)=>Number(i===j)))),det=1;
 for(let j=0;j<v.length;j++){
   let p=j;
   for(let i=j+1;i<v.length;i++)if(Math.abs(z[p][j])<Math.abs(z[i][j]))p=i;
   [z[p],z[j]]=[z[j],z[p]];
   let s=z[j][j];if(!s)return {det:0};det*=s;
   z[j]=z[j].map(v=>v/s);
   for(let i=0;i<z.length;i++)if(i!==j)z[i]=z[i].map((v,k)=>v-z[j][k]*z[i][j])
 }
 return {det:Math.abs(det),inv:z.map(t=>t.slice(v.length))}
}
function columns(t,a,rows){
 let h=2.e-7;return rows.map(r=>{
  let c=direct(perturb(t,r,h));return names.map(k=>(c[k]-a[k])/h)
 })
}
function choose(t,a){
 let rows=t.map((_,i)=>[i,0]);rows.push([11,1],[0,1],[3,1],[7,1]);
 let q=columns(t,a,rows),m=-1,r;
 for(let i=0;i<13;i++)for(let j=i+1;j<14;j++)for(let k=j+1;k<15;k++)for(let l=k+1;l<16;l++){
  let cost=gauss([q[i],q[j],q[k],q[l]]).det*[i,j,k,l].reduce((s,i)=>s*(i>=12?.17:1),1);
  if(cost>m){m=cost;r=[rows[i],rows[j],rows[k],rows[l]]}
 }
 return r
}
function derivative(t,a){
 let {det,inv}=gauss(columns(t,a,vars));
 if(!(det>1.e-9))throw Error("singular");
 return b=>b.map((_,j)=>b.reduce((s,u,i)=>s+u*inv[i][j],0))
}
function tangent(t,path){
 let a=direct(t),h=2e-7,c=direct(move(t,path,h)),inverse=derivative(t,a);
 let r=inverse(names.map(k=>(a[k]-c[k])/h));
 let p=path.map(z=>z.slice());vars.forEach(([i,j],l)=>p[i][j]+=r[l]);
 return p
}
function restore(t,steps=10){
 for(let j=0;j<steps;j++){
  let a=direct(t);
  if(names.every((v,i)=>Math.abs(a[v])<tol[i]))return t;
  let r=derivative(t,a)(names.map(v=>-a[v]));
  if(r.some(x=>!Number.isFinite(x)||Math.abs(x)>.072))throw Error("jump");
  for(let i=0;i<4;i++)t=perturb(t,vars[i],r[i]);
 }
 throw Error("convergence")
}
if(idx===0)for(let {w,trial} of seeds)log('PREVIOUS_PROFILE',{trial,w,vars:choose(w,direct(w))});
function corridor(t){return t.rho>.097&&t.C>-.5&&Math.abs(t.C)<24&&t.D<7}
function cross(t,a,z,b,trial){
 let h=0,k=1,t0=t,t1=z,answer=null;
 for(let j=0;j<33;j++){
  let d=Math.max(.15,Math.min(.85,a.r13/(a.r13-b.r13)));
  let w=restore(t0.map(([x,y,n],i)=>[x*(1-d)+d*t1[i][0],y*(1-d)+d*t1[i][1],n]))
  let u=point(w);if(!corridor(u))break;
  if(Math.abs(u.r13)<5e-5){
    let old=D;D=39;
    try{
     let p=point(w,15)
     if(Math.abs(p.r13)<4.e-4&&Math.abs(p.r11)<3.e-5){
       answer={w,p,trial};rows.push({hit:answer});log("FOURTEENTH_ROOT",{trial,row:rows.length-1,detail:p,w,vars})
     }
    }finally{D=old}
    break
  }
  if(Math.sign(u.r13)===Math.sign(a.r13)){a=u;t0=w}else{b=u;t1=w}
 }
 return !!answer
}

for(let trial=0;trial<cfg.trials;trial++){
 let j=0,t=seeds[j].w,a;
 try{vars=choose(t,direct(t));t=restore(t);a=point(t);if(trial===0)log('PRE_GO',{trial,a})}catch(e){continue}
 let t0=trial<22?(Math.floor(trial/2)+1+idx*4)%12:1+Math.floor(11*rand());
 let sign=trial<22?1-2*(trial%2):rand()<.5?-1:1;
 let w=trial<22?.28:.4*rand()+.33,L=trial<22?.09:rand()*2.;
 let path=t.map(([x,h],i)=>[sign*(Math.exp(-Math.pow((i-t0)/w,2))+(trial<22?0:L*(rand()-.5))),
                        trial<22?0:.08*(rand()-.5)]);
 vars.forEach(([u,v])=>path[u][v]=0)
 let s=.016,r=[],got=false,fail='',best=999,track;
 for(let it=0;it<cfg.steps;it++){
  let p;try{p=tangent(t,path)}catch(e){fail=e.message;break}
  let scale=Math.max(1,...p.map(r=>Math.max(Math.abs(r[0])/.8,Math.abs(r[1])/.28)));
  let z,b;
  while(s>.00009){
    try{z=restore(move(t,p,s/scale));b=point(z);if(Math.abs(b.C-a.C)>.87)throw Error("fourth");break}
    catch(e){s*=.5;fail=e.message;z=null}
  }
  if(!z||!corridor(b))break
  r.push({z,b})
  if(Math.sign(a.r13)!==Math.sign(b.r13)){
   try{got=cross(t,a,z,b,trial)}catch(e){fail=e.message}
   if(got)break
  }
  if(Math.abs(b.r13)<best){best=Math.abs(b.r13);track=b}
  a=b;t=z;s=Math.min(.04,s*1.38)
 }
 rows.push({trial,path,r,got,fail})
 if(trial%4===0)log('CONTINUED',{trial,seed:j,steps:r.length,got,best,near:track&&[track.C,track.D,track.rho,track.r13]})
 if(Date.now()-start>cfg.seconds*1000)break
}
fs.writeFileSync(process.argv[4],JSON.stringify(rows))
"""
cfgfile=Path(sys.argv[1]).absolute()
dst=Path(sys.argv[2]);dst.mkdir(exist_ok=True)
src=Path("extend.cjs")
src.write_text(JS)
def calculate(i):
    name=dst/f'high{i}.json'
    subprocess.run(["node",str(src),str(cfgfile),str(i),str(name)],check=True)
    print("HIGH_DATA",json.dumps(dict(index=i,sha=hashlib.sha256(name.read_bytes()).hexdigest())),flush=True)
if __name__=="__main__":
    cfg=json.loads(cfgfile.read_text())
    seeds=[]
    for i,expected in enumerate(cfg["input"]):
        raw=Path(f'high{i}.json').read_bytes()
        assert hashlib.sha256(raw).hexdigest()==expected
        for t in json.loads(raw):
            if 'hit' in t and t['hit']['p']['rho']>.1001:
                seeds.append(t['hit'])
    assert len(seeds)==1
    Path("seeds.json").write_text(json.dumps(seeds))
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        list(pool.map(calculate,range(4)))
