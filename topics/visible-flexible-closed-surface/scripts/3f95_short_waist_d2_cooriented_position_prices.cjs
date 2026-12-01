'use strict';
const P=require('./3f95_short_waist_d2_cooriented_position_fit.cjs');
const O=require('./3f95_short_waist_d2_prefix_position_exchange.cjs');
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
const cross=(a,b)=>a.map((_,i)=>a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3]);
function state(D,c) {
 return D.data.map(s=>{const raw=P.cart(s,c),out=P.act(s,raw);return {raw,out,flat:out.flat()};});
}
function rays(D,X) {
 const bins=new Map();
 for(let i=0;i<X.length;i++){
   const s=D.data[i],z=X[i].out,[p,v,u,ss,su,uu]=z;
   const E=dot(v,v),F=dot(v,u),G=dot(u,u),w=cross(v,u),area=Math.hypot(...w),nn=w.map(x=>x/area);
   const L=dot(nn,ss),M=dot(nn,su),N=dot(nn,uu),density=Math.hypot(...p);
   const put=(kind,sign,value,rest)=>{
     const key=[kind,sign,s.chart,Math.floor(s.s/D.L*32),Math.floor(s.n/4)].join('/');
     if(!bins.has(key)||value>bins.get(key).b)bins.set(key,{i,kind,sign,b:value,...rest});
   };
   put('D',1,(density-1.9)/.14,{n:p.map(z=>z/density)});
   for(const kind of ['G','K']){
      const [e,f,g,l,m,n]=kind==='G'?[s.eg,s.fg,s.gg,E-s.eg,F-s.fg,G-s.gg]:[E,F,G,L,M,N];
      const H=f/e,gap=g-f*H,A=l/e,B=(m-H*l)/Math.sqrt(e*gap),C=(n-2*m*H+H*H*l)/gap;
      for(const sign of [1,-1]){
        const angle=.5*Math.atan2(sign*2*B,sign*(A-C)),co=Math.cos(angle),si=Math.sin(angle);
        const a=co/Math.sqrt(e)-H*si/Math.sqrt(gap),b=si/Math.sqrt(gap);
        const value=a*a*l+2*a*b*m+b*b*n, V=v.map((x,j)=>a*x+b*u[j]);
        if(kind==='G')put(kind,sign,sign*value,{a,beta:b,V});
        else {
          const acc=ss.map((x,j)=>a*a*x+2*a*b*su[j]+b*b*uu[j]),t=acc.map((x,j)=>x-value*nn[j]);
          const dv=cross(u,t).map((x,j)=>x/area-2*value*a*V[j]),du=cross(t,v).map((x,j)=>x/area-2*value*b*V[j]);
          put(kind,sign,(sign*value-2.57)/.30,{a,beta:b,n:nn,dv,du});
        }
      }
   }
 }
 const chosen=[];
 for(const kind of ['G','K','D'])for(const sign of (kind==='D'?[1]:[1,-1]))
  chosen.push(...[...bins.values()].filter(t=>t.kind===kind&&t.sign===sign).sort((a,b)=>b.b-a.b).slice(0,kind==='G'?22:16));
 return chosen.map(r=>{
   const s=D.data[r.i],raw=X[r.i].raw,J=new Float64Array(D.cols.length);
   for(let j=0;j<J.length;j++){
     const d=P.act(s,raw,P.column(s,j));
     if(r.kind==='D')J[j]=dot(r.n,d[0])/.14;
     else if(r.kind==='G')J[j]=2*r.sign*(r.a*dot(r.V,d[1])+r.beta*dot(r.V,d[2]));
     else{const a=r.a,b=r.beta;J[j]=r.sign*(a*a*dot(r.n,d[3])+2*a*b*dot(r.n,d[4])+b*b*dot(r.n,d[5])+dot(r.dv,d[1])+dot(r.du,d[2]))/.30;}
   }
   return {b:r.b,kind:r.kind,J};
 });
}
function line(D,X,dc) {
 return D.data.map((s,i)=>{
   const S=X[i].raw,zero=[s.P,s.V,s.U,s.Pss,s.Psu,s.Puu];
   const d=P.cart(s,dc).map((p,j)=>p.map((x,k)=>x-zero[j][k]));
   const lin=P.act(s,S,d).flat(),one=P.act(s,S.map((v,j)=>v.map((x,k)=>x+d[j][k]))).flat();
   return [lin,one.map((x,k)=>x-X[i].flat[k]-lin[k])];
 });
}
function trial(D,X,l,a) {
 const mixed=l.map(([v,w])=>v.map((x,i)=>x+a*w[i]));
 return O.fastScore(X.map(q=>q.flat),mixed,a,D);
}
function solve(A,B,regular,origin,count) {
 const inv=O.riesz(regular);let c=Float64Array.from(origin),old=P.observe(A,c),other=P.observe(B,c),history=[{old,other}];
 for(let it=0;it<count;it++){
   const X=state(A,c),Y=state(B,c),rows=rays(A,X).concat(rays(B,Y));
   const fit=P.proposal(A,c,old,it%5,8e-5);let best;
   for(const gain of [0,.5,1]) {
     const seed=fit.map(v=>gain*v), priced=rows.map(r=>{
       let b=r.b;for(let k=0;k<c.length;k++)b+=r.J[k]*seed[k];
       return {...r,b};
     });
     for(const trust of [.8,4]){
       const green=O.direction(priced,inv,trust),dc=seed.map((x,i)=>x+green[i]);
       const ax=line(A,X,dc),bx=line(B,Y,dc);
       for(const alpha of [1,.6,.3,.12,.04,.014]){
          const p=trial(A,X,ax,alpha);
          if(!(p.gram<old.gram-1e-8&&p.K<2.607&&p.D<3.835))continue;
          const q=trial(B,Y,bx,alpha);
          if(!(q.gram<other.gram-1e-8&&q.K<2.607&&q.D<3.835))continue;
          const cost=Math.max(p.gram,q.gram);
          if(!best||cost<best.cost)best={cost,alpha,dc,gain,trust};
       }
     }
   }
   if(!best)break;
   const cn=c.map((x,j)=>x+best.alpha*best.dc[j]),p=P.observe(A,cn),q=P.observe(B,cn);
   if(!(p.gram<old.gram&&q.gram<other.gram&&p.K<2.607&&q.K<2.607&&p.D<3.835&&q.D<3.835))break;
   c=cn;old=p;other=q;history.push({old,other,alpha:best.alpha,gain:best.gain,trust:best.trust});
 }
 return {c:[...c],history};
}
module.exports={state,rays,line,trial,solve};
