'use strict';
// The closed C1,1 unit offset. Use: node script.js t N K > pose.obj
const {sin,cos,tan,abs,max,min,hypot,sqrt,PI}=Math;
const Q=PI/2,A=4.70,C=1.46,b=4.20,e=.80,L=6.84,B=b-1;
const W=.79,w=.33;
function ordinary(a){
 const B=b-e-1;
 function solve(u){
   const p=u>0?2:0,l=(B-p*sin(u))/cos(u),v=L-e-Q-p*u-l;
   return {x:v+p*cos(u)+1-p-l*sin(u),u,d:abs(u)+l}
 }
 let left=-.96,right=.63;
 for(let i=0;i<52;i++){
  const u=(left+right)/2;
  if(solve(u).x>a)left=u;else right=u
 }
 return solve((left+right)/2)
}

function quarter(p,central=false){
 const {u,d}=ordinary(p),l=d-abs(u),v=L-e-d-Q-u;
 const seq=central?[[A+C-p-1,0],[Q,-1],[p-1,0]]:
      [[e,0],[abs(u),Math.sign(u)],[l,0],[Q+u,-1],[v,0]];
 const length=central?A+C-2+Q:L;
 function at(s){
  let x=p,y=0,f=0;
  for(let [a,k] of seq){
   const z=min(max(s,0),a),g=f+k*z;
   if(k){x+=(cos(f)-cos(g))/k;y+=(sin(g)-sin(f))/k}
   else {x+=z*sin(f);y+=z*cos(f)}
   f=g;s-=z
  }
  return [x,y]
 }
 const slope=tan(u),t1=e+2*sin(u),r1=p+1-2*cos(u);
 function jet(y){
   if(y<=e)return [p-1,0];
   if(u<=0)return [p-1+(y-e)*slope,slope];
   if(y>=t1)return [r1+(y-t1)*slope,slope];
   const h=sqrt(4-(y-e)**2);return [p+1-h,(y-e)/h]
 }
 function clip(range,X){
   const h=X-1;
   if(u<=0){
     if(h>p-1)return false;
     if(h>v&&u<0)range[1]=min(range[1],e+(h-(p-1))/slope)
   }else{
     if(h>v)return false;
     if(h>p-1)range[0]=max(range[0],h<r1?e+sqrt(max(0,4-(p+1-h)**2)):t1+(h-r1)/slope)
   }
   return range[0]<=range[1]
 }
 return {at,jet,clip,length,u,l,v}
}
function model(t){
 const a=A+(C-A)*t,c=A+C-a,P=quarter(a,true),Q1=quarter(a),Q2=quarter(c);
 function inside(X,Y,Z){
   const R=[max(0,Y-1),min(B,Y+1)];
   if(R[0]>R[1]||!Q1.clip(R,X)||!Q2.clip(R,Z))return false;
   let [l,h]=R;
   for(let j=0;j<39;j++){
     const u=(l+h)/2,[p,f]=Q1.jet(u),[q,g]=Q2.jet(u);
     if(u-Y-max(X-p,0)*f-max(Z-q,0)*g<0)l=u;else h=u
   }
   const u=(l+h)/2;
   return (u-Y)**2+max(X-Q1.jet(u)[0],0)**2+max(Z-Q2.jet(u)[0],0)**2<=1
 }
 function project(dir){
   const point=s=>[w+s*dir[0],W+s*dir[1],w+s*dir[2]];
   let lo=0,hi=18;
   for(let j=0;j<44;j++){
    const x=(lo+hi)/2;if(inside(...point(x)))lo=x;else hi=x
   }
   return point((lo+hi)/2)
 }
 return {P,Q1,Q2,a,c,inside,project}
}
function mesh(t,N=24,K=20){
 if(!(t>=0&&t<=1&&Number.isSafeInteger(N)&&N>=1&&Number.isSafeInteger(K)&&K>=1))throw Error('parameters');
 const {P,Q1,Q2,a,c,project}=model(t);
 const vertices=[],faces=[],cache=new Map();
 function index(p){
  const key=p.map(x=>Math.round(x*1e9)).join(',');
  if(cache.has(key))return cache.get(key);
  vertices.push(p);cache.set(key,vertices.length);return vertices.length
 }
 function part(kind,T,w,start,stop,prefix,suffix){
  const s=Array.from({length:N+1},(_,j)=>start+(stop-start)*j/N);
  if(prefix)s.unshift(0);if(suffix)s.push(T.length);
  const arc=s.map(u=>T.at(u));
  for(const α of [1,-1])for(const β of [1,-1]){
    const rows=arc.map(([r,s])=>[-w,0,w].map(h=>
      index(kind===0?[α*r,h,β*s]:kind===1?[α*r,β*s,h]:[h,β*s,α*r])));
    const reverse=α*β*(kind===1?1:-1)<0;
    for(let k=1;k<rows.length;k++)for(let j=0;j<2;j++){
      const x=rows[k-1][j],y=rows[k][j],z=rows[k][j+1],q=rows[k-1][j+1];
      if(reverse)faces.push([x,z,y],[x,q,z]);else faces.push([x,y,z],[x,z,q])
    }
  }
 }
 part(0,P,W,w,P.length-w,true,true);
 part(1,Q1,w,W,L-w,false,true);
 part(2,Q2,w,W,L-w,false,false);
 const boundary=[];
 for(let side=0;side<3;side++)for(let j=0;j<N;j++){
   const d=j/N,u=W+(L-W-w)*d,v=L-w-(L-W-w)*d,s=P.length-w-(P.length-2*w)*d;
   if(!side){const [x,y]=Q1.at(u);boundary.push([x,y,w])}
   else if(side===1){const [z,y]=Q2.at(v);boundary.push([w,y,z])}
   else{const [x,z]=P.at(s);boundary.push([x,W,z])}
 }
 const directions=boundary.map(([x,y,z])=>{
   const p=[x-w,y-W,z-w].map(u=>max(0,u)),q=p[0]+p[1]+p[2];return p.map(u=>u/q)
 });
 const rings=[[project([1/3,1/3,1/3])]];
 for(let i=1;i<K;i++)rings.push(directions.map(p=>project(p.map(x=>1/3+i/K*(x-1/3)))));
 rings.push(boundary);
 for(let x of [1,-1])for(let y of [1,-1])for(let z of [1,-1]){
  const code=p=>index([x*p[0],y*p[1],z*p[2]]);
  const face=(a,b,c)=>faces.push(x*y*z>0?[a,b,c]:[a,c,b]);
  const o=code(rings[0][0]);let prev;
  for(let i=1;i<=K;i++){
    const row=rings[i].map(code);
    for(let j=0;j<3*N;j++){
      const k=(j+1)%(3*N);
      face(i===1?o:prev[j],row[j],row[k]);
      if(i>1)face(prev[j],row[k],prev[k])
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
 const stats={t,a,c,chi,vertices:vertices.length,faces:faces.length,area,volume,minimum};
 return {stats,vertices,faces}
}
if(typeof module!=='undefined'&&require.main===module){
 if(process.argv[2]===undefined)console.log(JSON.stringify([0,.25,.5,.75,295/324,1].map(t=>mesh(t).stats)));
 else{
  const out=mesh(Number(process.argv[2]),Number(process.argv[3]||24),Number(process.argv[4]||20));
  for(const p of out.vertices)console.log('v '+p.join(' '));
  for(const f of out.faces)console.log('f '+f.join(' '))
 }
}
