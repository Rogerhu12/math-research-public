'use strict';
// See the proof for the long circular bend. Fixed stationary cut to outer rim.
// Side distances use an angular covector. End visits are priced separately.
const pi=3.141592653589793,B=2.93,F=3.65,G=1.92,b=1.004,H=2.69,h=.24;
const D=B*F,Q=pi*b,R=B+b,r=B-b,H0=H-h,U=2*H0+Q,T=F*R,W=D+b*G;
function root(x) {
  const y = Math.sqrt(x);
  if (!(y >= 0 && Math.abs(y*y-x) <= 2e-14*(1+x))) throw Error('root');
  return y;
}
function hypot(x,y,z=0) { return root(x*x+y*y+z*z); }
function trig(x,m) {
  if (!(x >= -1e-9 && x <= 7.0)) throw Error('angle');
  let a = m ? x : 1, value = a;
  for (let j=2+m;j<=42+m;j+=2) {
    a *= -x*x/(j*(j-1));
    value += a;
  }
  return value;
}
const sin = x=>trig(x,1), cos = x=>trig(x,0);


function radius(u){return B+b*cos(Math.min(pi,Math.max(0,(u-H0)/b)))}
function one(V,A) {
 const end=A+pi/2-1,d=V*V+A*(A-2);
 if(d< -1e-10 || (V<.999999 && A>1.000001))return end;
 const z=root(Math.max(0,d));
 const x=Math.max(0,1-A+V*z),y=Math.max(0,V-(1-A)*z);
 const m=Math.min(x,y)/Math.max(x,y);
 const t=m/(1+root(1+m*m));
 let val=t,w=t;
 for(let j=3;j<=23;j+=2){w *= -t*t;val+=w/j;}
 return Math.max(end,z+(x<y?pi/2-2*val:2*val));
}

const splits=[.5,.2,.8,.1,.9,.35,.65,.05,.95];


function outer(m,t){
 if(m<=D+b*t){
   const k=D/t+b,a=m/k,s=sin(a),c=cos(a);
   return {x:k*s,z:k*(1-c)-b,s,c};
 }
 const a=(m-D)/b,s=sin(a),c=cos(a);
 return {x:D/t*sin(t)+b*s,z:D/t*(1-cos(t))-b*c,s,c};
}
function price(m,d,t,alt){
 const {x,z:zz,s,c}=outer(m,t);
 const a=Math.max(0,Math.min(pi,(d-H0)/b)),r=-cos(a),u=sin(a);
 const z=zz-b*r,y=-Math.min(d,H0,U-d)-b*u;
 const wa=Math.abs(x*s-z*c),va=hypot(x*c+z*s,y),wb=Math.abs(z*r+y*u),vb=hypot(x,z*u-y*r);
 const vals=splits.map(f=>one(f*va,f*wa)+one((1-f)*vb,(1-f)*wb));
 if(alt){
    const v=hypot(m,d),g=.60*m/v;
    const X=x-c*g,Z=z-s*g,Y=y+.60*d/v;
    vals.push(.60+one(hypot(X,Z*u-Y*r),Math.abs(Z*r+Y*u)));
 }
 return vals;
}

const N=4096,K=512,step=Q/N;
const rho=Float64Array.from({length:N+1},(_,i)=>radius(H0+step*i));
const P=Array.from({length:K+1},(_,i)=>Math.max(0,i*R/K-1e-9)).concat([r-1e-9]).sort((a,b)=>a-b);
const table=P.map(p=>{
 const A=new Float64Array(N+1);
 for(let i=1;i<=N;i++)A[i]=A[i-1]+step*root(Math.max(0,1-(p/rho[i])**2));
 const pre=root(Math.max(0,1-(p/R)**2)),post=root(Math.max(0,1-(p/r)**2));
 return d=>{
   if(d<=H0)return pre*d;
   if(d>=H0+Q)return H0*pre+A[N]+(d-H0-Q)*post;
   const k=(d-H0)/step,i=Math.min(N-1,Math.floor(k));
   return pre*H0+A[i]+(A[i+1]-A[i])*(k-i);
 }
});
let scans=0;
function low(m,d){
 const om=m/R;
 let best=d<=H0?hypot(m,d):100;
 function query(i,j){
   scans++;
   const q=Math.max(d,H0+i*step),v=rho[j];
   let y=hypot(om*v,2*q-d);
   if(y>=best)return y;
   function dual(k){
    const g=table[k];
    if(!(P[k]<v-4e-10))throw Error('range');
    return P[k]*om+2*g(q)-g(d);
   }
   let lo=0,hi=P.length;
   while(lo+1<hi){
     const a=(lo+hi)>>1;
     if(P[a]<v-4e-10)lo=a;else hi=a;
   }
   const h=lo;lo=0;hi=h;
   while(lo+1<hi){
     const a=(lo+hi)>>1;
     if(dual(a)<dual(a+1))lo=a;else hi=a;
   }
   y=Math.max(y,dual(lo),dual(hi));
   if(y>=best)return y;
   if(j<=i+1){best=y;return y;}
   const mid=(i+j)>>1;
   return Math.min(query(i,mid),query(mid,j));
 }
 const first=Math.min(N,Math.max(0,Math.floor((d-H0)/step)));
 return query(first,N);
}

function row(){
 let visits=0,leaves=0,nodes=0,samples=0,least=100;
 function cover(x0,x1,y0,y1,alt){
   const cache=new Map();
   function cell(m,d){
     if(!cache.has(m))cache.set(m,new Map());
     const line=cache.get(m);
     if(!line.has(d)){
        nodes++;
        const base=low(m,d),data=new Map();
        line.set(d,t=>{
           if(!data.has(t)){samples++;data.set(t,price(m,d,t,alt).map(v=>base-v))}
           return data.get(t);
        });
     }
     return line.get(d);
   }
   function knot(mode,m){return mode===0?[G,F]:mode===1?[G,(m-D)/b]:[(m-D)/b,F]}
   function recur(m,u,d,e,mode,w,z,depth){
    visits++;
    const dx=u-m,dy=e-d,dw=z-w;
    const xerr=(mode?250:alt?4:3)*dx*dx/8;
    const yerr=(alt?38:34)*dy*dy/8;
    const [s0,s1]=knot(mode,m),[t0,t1]=knot(mode,u),span=Math.max(s1-s0,t1-t0);
    let Hess=95;
    if(!mode){
     const p=D/(W*W),q=2*b*p/W,v=p*u,j=q*u;
     Hess=(u*(v*v/3+j/2)+v*v*u+(j+v*v)*18);
     if(alt)Hess+=.6*(j+v*v);
    }
    const terr=Hess*span*span*dw*dw/8;
    const y=new Float64Array(splits.length+(alt?1:0)).fill(100);
    for(const x of [m,u]){
      const [l,r]=knot(mode,x);
      for(const v of [d,e]){const c=cell(x,v);
        for(const a of [w,z]){
          const vals=c(l+a*(r-l));
          for(let j=0;j<vals.length;j++)y[j]=Math.min(y[j],vals[j]);
        }
      }
    }
    const gap=Math.max(...y)-xerr-yerr-terr;
    if(gap>.00015){leaves++;least=Math.min(least,gap);return;}
    if(depth>50||Math.max(xerr,yerr,terr)<.000006)throw Error([m,u,d,e,mode,w,z,depth,gap,visits,nodes,samples]);
    if(yerr>=xerr&&yerr>=terr){
       const h=(d+e)/2;
       recur(m,u,d,h,mode,w,z,depth+1);recur(m,u,h,e,mode,w,z,depth+1);
    }else if(xerr>=terr){
       const h=(m+u)/2;
       recur(m,h,d,e,mode,w,z,depth+1);recur(h,u,d,e,mode,w,z,depth+1);
    }else{
       const h=(w+z)/2;
       recur(m,u,d,e,mode,w,h,depth+1);recur(m,u,d,e,mode,h,z,depth+1);
    }
   }
   for(const mode of x0>=W?[1,2]:[0])recur(x0,x1,y0,y1,mode,0,1,0);
 }
 const ys=[0,H0,H0+.60,H0+.75,H0+.9,H0+1,H0+Q,U],start=[4.7,1.8,1.50,1.2,.75,0,0];
 for(let i=0;i<start.length;i++){
    const a=start[i],v=ys[i],w=ys[i+1];
    if(a<2)cover(a,2,v,w,true);
    cover(Math.max(2,a),W,v,w,false);
    cover(W,T,v,w,false);
 }
 return [visits,leaves,nodes,samples,scans,Math.floor(least*1e6)];
}

const I=F*r,m0=T-1.9*R;
function controls(){
 let a=100,c=0;
 for(let j=1;j<=512;j++){
   let s=.8+(Q-.8)*(j-1)/512,t=.8+(Q-.8)*j/512,p=radius(H0+s);
   let g=H0*root(1-(p/R)**2);
   for(let i=1;i<=256;i++)g+=s/256*root(Math.max(0,1-(p/radius(H0+s*i/256))**2));
   a=Math.min(a,g-1.90*(R-radius(H0+t)));
   c+=U/1024*root(1-(r/radius(U*j/1024))**2);
 }
 if(!(a>.01&&c>3.45))throw Error([a,c]);
 return [Math.floor(a*1e6),Math.floor(c*1e6)];
}
function supplement(d){return Math.max(0,Math.min(1.20,.54*(4.70-d)))}
function bend(q,t,sign){
 const f=D/t+b*sign,s=sin(q/f),c=cos(q/f);
 return {x:f*s,z:D/t-f*c,y:0,n:s,k:-c,w:0};
}
function edge(id,a,t){
 if(id==='M'){
    const c=Math.max(0,Math.min(pi,(a-H0)/b));
    return {x:0,z:-b*cos(c),y:Math.min(H0,a,U-a)+b*sin(c),n:0,k:-cos(c),w:sin(c)};
 }
 if(id==='I'||id==='c')return bend(id==='I'?a:I+Q-a,t,-1);
 if(id==='O'||id==='L'||id==='H')return bend(a,t,1);
 const p=outer(id==='C'?T+a:a,t);
 return {x:p.x,z:p.z,y:0,n:p.s,k:-p.c,w:0};
}
function pairs(p,q){
 const x=p.x-q.x,y=p.y-q.y,z=p.z-q.z;
 function cross(a){return hypot(y*a.k-z*a.w,z*a.n-x*a.k,x*a.w-y*a.n)}
 function dot(a){return Math.abs(x*a.n+z*a.k+y*a.w)}
 const v=cross(p),w=cross(q),a=dot(p),b_=dot(q);
 return splits.map(f=>one(v*f,a*f)+one(w*(1-f),b_*(1-f)));
}
function part(id){
  const y=4.7-1.20/.54;
  switch(id){
    case 'O':return [['O',0,D,b],['o',D,T,0,b]];
    case 'L':return [['L',0,m0]];
    case 'H':return [['H',m0,D,b],['o',D,T,0,b]];
    case 'C':return [['C',0,Q-b*F,b],['c',Q-b*F,Q,0,b]];
    case 'I':return [['I',0,I]];
    case 'M':return [['M',0,H0],['M',H0,y],['M',y,4.70],['M',4.70,H0+Q],['M',H0+Q,U]];
  }
}
function span(a,x,t){
 const [id,l,r,b=0,c=0]=a;
 return (1-x)*(l+c*t)+x*(r+b*t);
}
function direct(id,name,cost){
 let visits=0,nodes=0,leaves=0,best=100;
 function block(a,b){
  const cache=new Map();
  function vertex(x,y,t){
   if(!cache.has(x))cache.set(x,new Map());
   const s=cache.get(x);
   if(!s.has(y))s.set(y,new Map());
   const r=s.get(y);
   if(!r.has(t)){
     nodes++;
     const m=span(a,x,t),n=span(b,y,t),u=edge(a[0],m,t),v=edge(b[0],n,t),z=cost(m,n);
     r.set(t,pairs(u,v).map(p=>z-p));
   }
   return r.get(t);
  }
  function spread(a,t,s){return Math.max(span(a,1,t)-span(a,0,t),span(a,1,s)-span(a,0,s))}
  function prove(x,h,y,k,t,s,depth){
   visits++;
   const dx=(h-x)*spread(a,t,s),dy=(k-y)*spread(b,t,s);
   const ex=31*dx*dx/8,ey=31*dy*dy/8,et=310*(s-t)**2/8;
   const d=new Float64Array(splits.length).fill(100);
   for(const m of [x,h])for(const n of [y,k])for(const z of [t,s]){
     const vals=vertex(m,n,z);
     for(let i=0;i<d.length;i++)d[i]=Math.min(d[i],vals[i]);
   }
   const gap=Math.max(...d)-ex-ey-et;
   if(gap>.0010){best=Math.min(best,gap);leaves++;return;}
   if(depth>48||Math.max(ex,ey,et)<.0001)throw Error([name,a,b,x,h,y,k,t,s,depth,gap]);
   if(et>=ex&&et>=ey){const w=(s+t)/2;
     prove(x,h,y,k,t,w,depth+1);prove(x,h,y,k,w,s,depth+1);
   }else if(ex>=ey){const w=(x+h)/2;
     prove(x,w,y,k,t,s,depth+1);prove(w,h,y,k,t,s,depth+1);
   }else{const w=(y+k)/2;
     prove(x,h,y,w,t,s,depth+1);prove(x,h,w,k,t,s,depth+1);
   }
  }
  prove(0,1,0,1,G,F,0);
 }
 for(const a of part(name[0]))for(const b of part(name[1]))block(a,b);
 return [id,visits,leaves,nodes,Math.floor(best*1e6)];
}
const memo=new Map();
function endpoint(d){if(!memo.has(d))memo.set(d,low(T,d));return memo.get(d)}
const pairspec=[
 ['OI',(m,n)=>hypot(U,r*m/R-n)],
 ['LI',(m,n)=>r*(F-m/R)+Q+I-n],
 ['OO',(m,n)=>r*(2*F-(m+n)/R)+Q+3.45],
 ['OC',(m,u)=>r*(F-m/R)+3.45+Q-u],
 ['LC',(m,u)=>T-m],
 ['LM',(m,d)=>I+Q+r*(F-m/R)],
 ['HM',(m,d)=>I+Q+supplement(d)+T-m],
 ['IM',(n,d)=>2*I+Q-n],
 ['CM',(u,d)=>hypot(I+Q-u,U-d)],
 ['CM',(u,d)=>I+supplement(d)+hypot(H0,Q-u)],
 ['CM',(u,d)=>endpoint(d)]
];

console.log(JSON.stringify({controls:controls(),side:row(),pairs:pairspec.map((v,i)=>direct(i,...v))}));
