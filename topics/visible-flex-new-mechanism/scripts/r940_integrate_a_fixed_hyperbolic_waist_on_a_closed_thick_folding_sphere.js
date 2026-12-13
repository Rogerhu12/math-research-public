'use strict';
// node script.js [time N slices] > sphere.obj
// N is the angular resolution of the characteristic grid.
const {sin,cos,atan,hypot,abs,max,min,floor,ceil,PI}=Math;
const C=1.0477,K=.2,H=.21,W=.12,U=.48,eps=.001;
const add=(a,b,h=1)=>a.map((x,i)=>x+h*b[i]);
function rk(F,t,x,h){
 const a=F(t,x),b=F(t+h/2,add(x,a,h/2)),c=F(t+h/2,add(x,b,h/2)),d=F(t+h,add(x,c,h));
 return x.map((y,i)=>y+h*(a[i]+d[i]+2*(b[i]+c[i]))/6)
}
function sample(t,N){
 if(!(0<=t&&t<=1&&Number.isSafeInteger(N)&&N%4===0&&N>=384))throw Error('t,N');
 const modes=[1.2862+.004*t,.6673,.2500,.0567,.0038];
 function waist(x){
   let a=x,q=1;
   for(let j=0;j<5;j++){
     const k=2*(j+1);a+=modes[j]*sin(k*x)/k;q+=modes[j]*cos(k*x)
   }
   return [a,atan(q/(C*K))]
 }
 const full=2*PI,M=N*4,ds=full/M;
 const rate=x=>{const [a,b]=waist(x);return [C/cos(b),-C*sin(a),C*cos(a)]};
 function sim(x,h){
   const a=rate(x),b=rate(x+h/2),c=rate(x+h);
   return a.map((v,j)=>h*(v+4*b[j]+c[j])/6)
 }
 const tab=[[0,0,0]];
 for(let i=0;i<M;i++)tab.push(add(tab[i],sim(i*ds,ds)));
 const L=tab[M][0],du=L/N,P=-tab[M/4][1],Q=tab[M/4][2];
 function lookup(x){
   if(x<0||x>full)x-=full*floor(x/full);
   const i=min(M-1,floor(x/ds));
   return add(tab[i],sim(i*ds,x-i*ds))
 }
 function origin(u){
   u-=L*floor(u/L);
   let a=0,b=M;
   while(b-a>1){const j=floor((a+b)/2);if(tab[j][0]>u)b=j;else a=j}
   let x=(a+(u-tab[a][0])/(tab[b][0]-tab[a][0]))*ds;
   for(let j=0;j<3;j++)x=max(0,min(full,x+(u-lookup(x)[0])/rate(x)[0]));
   const [f,h]=waist(x),[w,y,z]=lookup(x);
   return {x,h,X:[y+P,z,0,-sin(f),cos(f),0,0,0,1,-cos(f),-sin(f),0]}
 }
 const J=ceil(.6/du)+4;
 const beta=[Array.from({length:N},(_,i)=>origin(i*du).h)];
 for(let j=0;j<J;j++){
   const z=beta[j];
   beta.push(z.map((x,i)=>{
     const p=z[(i+1)%N]+z[(i+N-1)%N]-du*du*K*K*sin(x)*cos(x);
     return j?p-beta[j-1][i]:p/2
   }))
 }
 function weights(q){return [-q*(q-1)*(q-2)/6,(q+1)*(q-1)*(q-2)/2,-(q+1)*q*(q-2)/2,(q+1)*q*(q-1)/6]}
 function slopes(q){return [(-3*q*q+6*q-2)/6,(3*q*q-4*q-1)/2,(-3*q*q+2*q+2)/2,(3*q*q-1)/6]}
 function field(u,v){
   const x=u/du,y=v/du,i=floor(x),j=floor(y),a=weights(x-i),b=weights(y-j),c=slopes(x-i),d=slopes(y-j);
   let h=0,hu=0,hv=0;
   for(let n=0;n<4;n++)for(let m=0;m<4;m++){
     const p=beta[abs(n+j-1)][(i+10*N+m-1)%N];
     h+=p*a[m]*b[n];hu+=p*c[m]*b[n];hv+=p*a[m]*d[n]
   }
   return [h,hu/du,hv/du]
 }
 // State is (u,v,angle), followed by the position and the T,E,N axes.
 function motion(y,alongV){
   const [u,v,q]=y,[h,hu,hv]=field(u,v),p=cos(h),s=sin(h);
   const a=alongV?0:-sin(q)/p,b=alongV?1:cos(q)/s,w=hv*a+hu*b;
   const z=[a,b,-w];
   for(let j=0;j<3;j++){
     const T=y[6+j],E=y[9+j],D=y[12+j];
     z[3+j]=a*p*T+b*s*E;
     z[6+j]=w*E+a*K*s*D;
     z[9+j]=-w*T-b*K*p*D;
     z[12+j]=-a*K*s*T+b*K*p*E
   }
   return z
 }
 function start(s){
   const u=lookup(s+PI*t/2)[0];
   return [u,0,0,...origin(u).X]
 }
 function flow(y,h,vertical=false){return rk((t,p)=>motion(p,vertical),0,y,h)}
 function fermi(s,r){
   let y=start(s),n=ceil(abs(r)*22/du);
   for(let i=0;i<n;i++)y=flow(y,r/n);
   return y
 }
 return {P,Q,L,du,field,start,flow,fermi}
}

function turn(u,m=32){
 const rate=(PI/2)/(U-eps),g=x=>x**4*(2.5-3*x+x*x);
 const angle=s=>rate*(s<eps?eps*g(s/eps):s>U-eps?U-eps-eps*g((U-s)/eps):s-eps/2);
 let a=0,b=0;
 for(const [p,q] of [[0,eps],[eps,U-eps],[U-eps,U]]){
   const d=min(u,q)-p;
   if(d<=0)break;
   if(p===eps){const m=2*sin(rate*d/2)/rate,w=angle(p+d/2);a+=m*sin(w);b+=m*cos(w)}
   else for(let j=0;j<=m;j++){
     const v=d*(j===0||j===m?1:j%2?4:2)/(3*m),f=angle(p+d*j/m);
     a+=v*sin(f);b+=v*cos(f)
   }
 }
 return [a,b]
}
function mesh(t,N=768,n=8){
 if(!Number.isSafeInteger(n)||n<3)throw Error('mesh count');
 const model=sample(t,N),{flow,du,start}=model;
 const M=16*n,vertices=[],faces=[],cols=[];
 const rim=Array.from({length:2*n},(_,j)=>turn(U*(j+1)/(2*n),4*n));
 const zr=H+W+turn(U,4*n)[1];
 for(let i=0;i<M;i++){
   let y=start(2*PI*i/M),col=[y.slice(3,6)];
   function to(z,vertical){
     const h=du/(vertical?3:22);
     while(y[5]+1e-14<z){
       const test=flow(y,h,vertical);
       if(test[5]<=y[5])throw Error('height');
       if(test[5]<=z){y=test;continue}
       let a=0,b=h;
       for(let j=0;j<34;j++){const m=(a+b)/2;if(flow(y,m,vertical)[5]<z)a=m;else b=m}
       y=flow(y,(a+b)/2,vertical);break
     }
   }
   const sub=max(1,ceil(.2*22/(n*du)));
   for(let j=1;j<=n;j++){
     for(let k=0;k<sub;k++)y=flow(y,.2/(sub*n));
     col.push(y.slice(3,6))
   }
   to(H,false);col.push([y[3],y[4],H]);
   for(let j=1;j<=n;j++){
      const v=j/n;
      to(H+W*(v+sin(PI*v)/PI)/2,true);
      col.push([y[3],y[4],H+W*v])
   }
   const f=hypot(y[12],y[13]);
   for(const [a,b] of rim)col.push([y[3]+a*y[12]/f,y[4]+a*y[13]/f,H+W+b]);
   cols.push(col)
 }
 const rows=[],addVertex=p=>vertices.push(p),m=cols[0].length-1;
 for(let j=-m;j<=m;j++)rows.push(cols.map(col=>{
   const [x,y,z]=col[abs(j)];return addVertex([x,y,Math.sign(j)*z])
 }));
 for(let j=1;j<rows.length;j++){
   const lo=rows[j-1],hi=rows[j];
   for(let i=0;i<M;i++){
     const k=(i+1)%M;
     faces.push([lo[i],lo[k],hi[k]],[lo[i],hi[k],hi[i]])
   }
 }
 for(const sign of [-1,1]){
   const outer=sign<0?rows[0]:rows.at(-1),o=addVertex([0,0,sign*zr]);
   const face=(i,j,k)=>faces.push(sign>0?[i,j,k]:[i,k,j]);
   let prev;
   for(let j=1;j<=n;j++){
     const row=j===n?outer:outer.map(i=>{
        const [x,y,z]=vertices[i-1];return addVertex([x*j/n,y*j/n,z])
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

 const stats={t,N,n,chi,vertices:vertices.length,faces:faces.length,area,volume,minimum};
 return {stats,vertices,faces}
}
function check(t,N){
 const {P,Q,L,du,fermi}=sample(t,N);
 let error=0;
 for(let j=0;j<16;j++)for(let k=1;k<=3;k++){
   const x=2*PI*j/16,r=.2*k/3,h=du**.65/25;
   const D=(i,a)=>fermi(x+i*h*a,r+i*h*(1-a)).slice(3,6);
   function diff(a,d){
     const m=[D(-2,a),D(-1,a),D(1,a),D(2,a)];
     return [0,1,2].map(j=>(m[0][j]-8*m[1][j]+8*m[2][j]-m[3][j])/(12*h*d))
   }
   const u=diff(1,C*Math.cosh(K*r)),v=diff(0,1);
   const dot=(u,v)=>u.reduce((s,x,j)=>s+x*v[j],0);
   const e=dot(u,u)-1,f=dot(u,v),g=dot(v,v)-1;
   error=max(error,(abs(e+g)+hypot(e-g,2*f))/2)
 }
 return {t,N,P,Q,L,error}
}
if(typeof module!=='undefined'&&require.main===module){
 if(process.argv[2]===undefined){
   for(const N of [384,768,1536,3072])console.log(JSON.stringify(check(.25,N)));
   for(const t of [0,.5,1])console.log(JSON.stringify(mesh(t).stats))
 }else{
   const {vertices,faces}=mesh(Number(process.argv[2]),Number(process.argv[3]||768),Number(process.argv[4]||8));
   for(const p of vertices)console.log('v '+p.join(' '));
   for(const f of faces)console.log('f '+f.join(' '))
 }
}
