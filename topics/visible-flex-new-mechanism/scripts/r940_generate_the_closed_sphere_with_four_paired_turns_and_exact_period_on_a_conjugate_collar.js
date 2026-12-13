'use strict';
// node script.js t [N] > paired-turns.obj
const {abs,max,min,hypot,sin,cos,PI}=Math;
const S=5.20,T=.80,Q=1.595,H=1.10,U=1.575,eps=.001,period=4*(S+Q);
const g=x=>x**4*(2.5-3*x+x*x);
function rot(k,s){
 const [x,y]=s;
 return k===0?[x,y]:k===1?[-y,x]:k===2?[-x,-y]:[y,-x]
}
// Integrate only the two short ramps numerically. The other pieces are exact.
function turn(angle,len,gap=eps){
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
function shape(t){
 if(!(t>=0&&t<=1))throw Error('t');
 const beta=.003+.779*t,sideStart=turn(beta,T),corner=turn(PI/2,Q),rim=turn(PI/2,U,0);
 const [cx,cy]=corner(Q),[ax,ay]=rim(U),c=(cx+cy)/2,a=(ax+ay)/2;
 const [fx,fy]=sideStart(T),X=2*fx+(S-2*T)*cos(beta),Y=2*fy+(S-2*T)*sin(beta);
 const d=(X+Y)/2,m=(X-Y)/2;
 function side(z){
   const s=min(z,S-z);
   const [x,y,f]=s<=T?sideStart(s):[fx+(s-T)*cos(beta),fy+(s-T)*sin(beta),beta];
   return z<=S/2?[x,y,f]:[X-x,Y-y,f]
 }
 // Return the horizontal position and unit outward normal.
 function contour(u){
   const l=S+Q,k=min(3,Math.floor(u/l)),s=u-k*l;
   let p,n;
   if(s<=S){
     const [x,y,h]=side(s);
     if(k%2){p=[m+c+y,-m+x];n=[cos(h),-sin(h)]}
     else {p=[-d+x,-d-c+y];n=[sin(h),-cos(h)]}
     if(k>=2){p=rot(2,p);n=rot(2,n)}
   }else{
     const [x,y,h]=corner(s-S),r=k%2?d:m;
     p=rot(k,[r+x,-r-c+y]);n=rot(k,[sin(h),-cos(h)])
   }
   return [...p,...n]
 }
 function point(u,v){
   const [x,y,p,q]=contour(u);
   if(abs(v)<=H)return [x,y,v];
   const [z,r]=rim(abs(v)-H);
   return [x-r*p,y-r*q,Math.sign(v)*(H+z)]
 }
 return {beta,a,c,X,Y,d,m,contour,point,rim}
}
function mesh(t,N=16){
 if(!(Number.isSafeInteger(N)&&N>=2))throw Error('N');
 const {beta,a,c,X,Y,d,m,contour,point}=shape(t),vertices=[],faces=[],rows=[];
 const nodes=[];
 for(let i=0;i<4;i++){
   const marks=[0,T,S-T,S,S+Q],pieces=[N,2*N,N,2*N];
   for(let j=0;j<4;j++)for(let k=0;k<pieces[j];k++)
     nodes.push(i*(S+Q)+marks[j]+(marks[j+1]-marks[j])*k/pieces[j])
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
     faces.push([lo[i],lo[k],hi[k]],[lo[i],hi[k],hi[i]])
   }
 }
 // The two end planes use radial fans. Subdivide the radii for refinement.
 for(const sign of [-1,1]){
   const outer=sign<0?rows[0]:rows.at(-1),o=add([0,0,sign*(H+a)]);
   const face=(i,j,k)=>faces.push(sign<0?[i,k,j]:[i,j,k]);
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
 const stats={t,beta,a,c,X,Y,d,m,chi,vertices:vertices.length,faces:faces.length,area,volume,minimum};
 return {stats,vertices,faces}
}
if(typeof module!=='undefined'&&require.main===module){
 if(process.argv[2]===undefined)console.log(JSON.stringify([0,.25,.5,.75,1].map(t=>mesh(t).stats)));
 else{
   const {vertices,faces}=mesh(Number(process.argv[2]),Number(process.argv[3]||16));
   for(const p of vertices)console.log('v '+p.join(' '));
   for(const f of faces)console.log('f '+f.join(' '))
 }
}
