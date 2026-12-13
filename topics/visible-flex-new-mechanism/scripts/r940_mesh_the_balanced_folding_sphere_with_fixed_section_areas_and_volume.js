'use strict';
// node script.js t [N] > balanced-shell.obj
const {abs,max,min,hypot,sin,cos,PI}=Math;
const A=10.10,R=1.007,B=PI/2,T0=R*B,H=.30,U=1.575,lipwidth=.001,fraction=1e-8;
const period=2*(A+2*T0);
const g=x=>x**4*(2.5-3*x+x*x);
function rot(k,s){
 const [x,y]=s;
 return k===0?[x,y]:k===1?[-y,x]:k===2?[-x,-y]:[y,-x]
}
// Integrate only the two short ramps numerically. The other pieces are exact.
function turn(angle,len,eps=len*fraction){
 const gap=0;
 const L=len-2*gap,K=angle/(L-eps);
 function angleAt(s){
   const u=min(L,max(0,s-gap));
   return K*(u<eps?eps*g(u/eps):u>L-eps?L-eps-eps*g((L-u)/eps):u-eps/2)
 }
 function integral(s){
   let x=0,y=0;
   const a=[0,gap,gap+eps,len-gap-eps,len-gap,len].map(z=>min(s,z));
   for(let i=1;i<a.length;i++){
      const b=a[i-1],d=a[i]-b;
      if(d<=0)continue;
      if(i===1||i===5){const f=angleAt(b);x+=d*cos(f);y+=d*sin(f)}
      else if(i===3){
        const f=angleAt(b+d/2),r=2*sin(d*K/2)/K;
        x+=r*cos(f);y+=r*sin(f)
      }else{
        for(let j=0;j<=16;j++){
          const f=angleAt(b+d*j/16),w=d/48*(j===0||j===16?1:j%2?4:2);
          x+=w*cos(f);y+=w*sin(f)
        }
      }
   }
   return [x,y,angleAt(s)]
 }
 return integral
}
const corner=turn(B,T0),rim=turn(B,U,lipwidth);
const qb=corner(T0),ra=rim(U),b=(qb[0]+qb[1])/2,a=(ra[0]+ra[1])/2;
function shape(t){
 if(!(t>=0&&t<=1))throw Error('t');
 const tau=max(0,2*t-1),beta=B+tau*(.46-B),T=beta*(R-.001*(B-beta)),bend=turn(beta,T);
 const [C,S]=tau?bend(T):[b,b],mid=max(0,1-2*t)*(A-4*T0)/2;
 const top=tau?2*(b*(T-T0)+2*b*b-b*C-C*S)/S:0,lead=(A-4*T-2*mid-top)/2;
 if(min(lead,mid,top)<-1e-10)throw Error('length');
 const p=2*C+mid*cos(beta),Y=2*S+mid*sin(beta),X=2*(lead+p)+top;
 function upper(s){
   const r=min(s,A-s),z=r-lead,L=2*T+mid;
   let x,y,f;
   if(z<=0){x=z;y=0;f=0}
   else if(z<=T){[x,y,f]=bend(z)}
   else if(z<=T+mid){x=C+(z-T)*cos(beta);y=S+(z-T)*sin(beta);f=beta}
   else if(z<=L){[x,y,f]=bend(L-z);x=p-x;y=Y-y}
   else{x=p+z-L;y=Y;f=0}
   return [(s<=A/2?1:-1)*(x+lead-X/2),y+b,s<=A/2?f:-f]
 }
 function plan(s){
   const flip=s>period/2,w=flip?s-period/2:s;
   let x,y,f;
   if(w<=A){[x,y,f]=upper(w)}
   else{
     const u=w-A,[r,z,h]=corner(min(u,2*T0-u));
     x=X/2+r;y=u<=T0?b-z:z-b;f=u<=T0?-h:h-PI
   }
   return flip?[-x,-y,f-PI]:[x,y,f]
 }
 return {beta,T,X,Y,mid,top,lead,plan}
}
function register(plan,initial,s0,r){
 if(r===0)return s0;
 const target=s0+r*initial(s0)[2];
 let lo=0,hi=period;
 for(let i=0;i<46;i++){
    const s=(lo+hi)/2;
    if(s+r*plan(s)[2]<target)lo=s;else hi=s
 }
 return (lo+hi)/2
}
function mesh(t,N=10){
 if(!Number.isSafeInteger(N)||N<2)throw Error('N');
 const {beta,T,X,Y,mid,top,lead,plan}=shape(t),initial=shape(0).plan;
 const vertices=[],faces=[],rows=[],nodes=[];
 for(const side of [0,period/2]){
   for(let i=0;i<8*N;i++)nodes.push(side+i*A/(8*N));
   for(let i=0;i<2*N;i++)nodes.push(side+A+i*T0/N)
 }
 function point(s0,v){
   const [z,r]=abs(v)<=H?[abs(v)-H,0]:rim(abs(v)-H);
   const s=register(plan,initial,s0,r),[x,y,f]=plan(s);
   return [x+r*sin(f),y-r*cos(f),Math.sign(v)*(H+z)]
 }
 const add=p=>vertices.push(p),M=nodes.length;
 for(let j=-2*N;j<=2*N;j++){
   const v=abs(j)<=N?H*j/N:Math.sign(j)*(H+U*(abs(j)-N)/N);
   const row=nodes.map(s=>add(point(s,v)));rows.push(row)
 }
 for(let j=1;j<rows.length;j++){
   const lo=rows[j-1],hi=rows[j];
   for(let i=0;i<M;i++){
     const k=(i+1)%M;
     faces.push([lo[i],hi[k],lo[k]],[lo[i],hi[i],hi[k]])
   }
 }
 // The two end planes use radial fans. Subdivide the radii for refinement.
 for(const sign of [-1,1]){
   const outer=sign<0?rows[0]:rows.at(-1),o=add([0,0,sign*(H+a)]);
   const face=(i,j,k)=>faces.push(sign>0?[i,k,j]:[i,j,k]);
   let prev;
   for(let j=1;j<=N;j++){
     const row=j===N?outer:outer.map(i=>{
        const [x,y,z]=vertices[i-1];return add([x*j/N,y*j/N,z])
     });
     for(let i=0;i<M;i++){
       const k=(i+1)%M;
       face(j===1?o:prev[i],row[i],row[k]);
       if(j>1)face(prev[i],row[k],prev[k])
     }
     prev=row
   }
 }
 const edges=new Map();
 for(const f of faces)for(let i=0;i<3;i++){
   const a=f[i],b=f[(i+1)%3],key=min(a,b)+','+max(a,b);
   if(a===b)throw Error('collapsed facet');
   if(edges.has(key)){
     if(edges.get(key)!==-Math.sign(a-b))throw Error('orientation or multiplicity');
     edges.set(key,0)
   }else edges.set(key,Math.sign(a-b))
 }
 const chi=vertices.length-edges.size+faces.length;
 if(chi!==2||Array.from(edges.values()).some(a=>a!==0))throw Error('unwelded boundary or Euler characteristic');
 let area=0,volume=0,minimum=100;
 for(const f of faces){
   const [p,q,r]=f.map(id=>vertices[id-1]),u=q.map((a,j)=>a-p[j]),v=r.map((a,j)=>a-p[j]);
   const n=[0,1,2].map(j=>u[(j+1)%3]*v[(j+2)%3]-u[(j+2)%3]*v[(j+1)%3]);
   const s=hypot(...n),h=p.reduce((t,a,j)=>t+a*n[j],0);
   area+=s/2;volume+=h/6;minimum=min(minimum,s/2)
 }
 if(!(minimum>0&&volume>0))throw Error('degenerate mesh');
 const stats={t,beta,T,a,b,X,Y,lead,mid,top,chi,vertices:vertices.length,faces:faces.length,area,volume,minimum};
 return {stats,vertices,faces}
}
if(typeof module!=='undefined'&&require.main===module){
 if(process.argv[2]===undefined)console.log(JSON.stringify([0,.25,.5,.75,1].map(t=>mesh(t).stats)));
 else{
   const {vertices,faces}=mesh(Number(process.argv[2]),Number(process.argv[3]||10));
   for(const p of vertices)console.log('v '+p.join(' '));
   for(const f of faces)console.log('f '+f.join(' '))
 }
}
