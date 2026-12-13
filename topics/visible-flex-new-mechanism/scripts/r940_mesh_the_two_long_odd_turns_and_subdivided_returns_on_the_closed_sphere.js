'use strict';
// node script.js t [N] > double-odd-stadium.obj
const {abs,max,min,hypot,sin,cos,PI}=Math;
const S=10.10,T=1.593,Q=3.184,H=.30,U=1.575,eps=.001,W=.01,period=2*(S+Q+W);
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

function geom(t,M=1){
 let β=1.569*(1-.95*t),f=turn(β,T),A=S/2;
 let [x0,y0]=f(T),x=2*x0+(A-2*T)*cos(β),y=2*y0+(A-2*T)*sin(β);
 function upper(u){
   const v=min(u,S-u),w=min(v,A-v),[p,q,a]=w<=T?f(w):[x0+(w-T)*cos(β),y0+(w-T)*sin(β),β];
   return [(u<=A?1:-1)*(v<=A/2?p-x:-p),b+(v<=A/2?q:y-q),u<=A?a:-a]
 }
 let step=Q/(M+1),d=W/M,k=PI/(M+1),f1=turn(k,step,eps/(M+1));
 let b=0,z=0,tab=[];
 for(let i=0;i<=M;i++){
   let [u,v]=f1(step),a=i*k,c=cos(a),s=sin(a);
   tab.push([z,b]);
   z+=c*u-s*v;b+=s*u+c*v;
   if(i<M){z+=d*cos((i+1)*k);b+=d*sin((i+1)*k)}
 }
 b/=2;
 function endcap(u){
   let i=min(M,Math.floor(u/(step+d))),v=u-i*(step+d),[p,q]=tab[i],[X,Y,h]=f1(min(v,step)),φ=i*k;
   p+=cos(φ)*X-sin(φ)*Y+max(0,v-step)*cos(φ+k);q+=sin(φ)*X+cos(φ)*Y+max(0,v-step)*sin(φ+k);
   return [x+p,b-q,-φ-h]
 }
 function planar(s){
   const half=S+Q+W,i=s>=half,u=i?s-half:s,[x,y,h]=u<=S?upper(u):endcap(u-S);
   return i?[-x,-y,sin(h),-cos(h)]:[x,y,-sin(h),cos(h)]
 }
 return {β,x,y,b,upper,endcap,planar}
}
function mesh(t,N=12,M=1){
 if(!(t>=0&&t<=1&&[N,M].every(Number.isSafeInteger)&&N>=2&&M>=1))throw Error('parameters');
 const {β,x,y,b,planar}=geom(t,M),rim=turn(PI/2,U,0),nodes=[],half=S+Q+W;
 const side=[0,T,S/2-T,S/2,S/2+T,S-T,S];
 for(let j=0;j<6;j++)for(let i=0;i<N;i++)nodes.push(side[j]+(side[j+1]-side[j])*i/N);
 const n=nodes.length,k=Math.ceil(2*N/(1+M)),step=Q/(M+1),d=W/M;
 for(let j=0;j<=M;j++){
   const base=S+j*(step+d);
   for(let i=0;i<k;i++)nodes.push(base+i*step/k);
   if(j<M)nodes.push(base+step)
 }
 const h=nodes.length;
 for(let i=0;i<h;i++)nodes.push(nodes[i]+half);
 const vertices=[],faces=[],ring=[],C=nodes.map(planar);
 const add=p=>vertices.push(p);
 for(let j=-2*N;j<=2*N;j++){
   const [z,r]=abs(j)<=N?[H*abs(j)/N,0]:rim(U*(abs(j)-N)/N);
   ring.push(C.map(([a,b,u,v])=>add([a-r*u,b-r*v,Math.sign(j)*(z+(abs(j)>N?H:0))])))
 }
 for(let j=1;j<ring.length;j++)for(let i=0;i<h*2;i++){
   const a=ring[j-1],b=ring[j],k=(i+1)%(2*h);
   faces.push([a[i],b[k],a[k]],[a[i],b[i],b[k]])
 }
 const lerp=(a,b,f)=>a.map((x,i)=>x+f*(b[i]-x));
 for(const sign of [-1,1]){
   const rim=sign<0?ring[0]:ring.at(-1),rows=[],unit=(a,b,c)=>faces.push(sign<0?[a,c,b]:[a,b,c]);
   const start=Array.from({length:n+1},(_,i)=>rim[h+n-i]),end=rim.slice(0,n+1);
   for(let j=0;j<=2*N;j++)rows.push(j===0?start:j===2*N?end:start.map((p,i)=>add(lerp(vertices[p-1],vertices[end[i]-1],j/(2*N)))));
   for(let j=1;j<=2*N;j++)for(let i=0;i<n;i++){
     const l=rows[j-1],r=rows[j];unit(l[i],l[i+1],r[i+1]);unit(l[i],r[i+1],r[i]);
   }
   for(let side=0;side<2;side++){
     const i=side?0:n,o=rows[N][i],s=side?-1:1;
     let prev;
     for(let j=1;j<=N;j++){
       const row=[rows[N+s*j][i]];
       for(let k=n+1;k<h;k++){
         const u=rim[side*h+k];
         row.push(j===N?u:add(lerp(vertices[o-1],vertices[u-1],j/N)))
       }
       row.push(rows[N-s*j][i]);
       for(let k=1;k<row.length;k++){
         unit(j===1?o:prev[k-1],row[k],row[k-1]);
         if(j>1)unit(prev[k-1],prev[k],row[k])
       }
       prev=row
     }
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
 const stats={t,M,beta:β,X:2*x,Y:y,b,chi,vertices:vertices.length,faces:faces.length,area,volume,minimum};
 return {stats,vertices,faces}
}
if(typeof module!=='undefined'&&require.main===module){
 if(process.argv[2]===undefined)console.log(JSON.stringify([0,.25,.5,.75,1].map(t=>mesh(t).stats)));
 else{
   const {vertices,faces}=mesh(Number(process.argv[2]),Number(process.argv[3]||12),Number(process.argv[4]||1));
   for(const p of vertices)console.log('v '+p.join(' '));
   for(const f of faces)console.log('f '+f.join(' '))
 }
}
