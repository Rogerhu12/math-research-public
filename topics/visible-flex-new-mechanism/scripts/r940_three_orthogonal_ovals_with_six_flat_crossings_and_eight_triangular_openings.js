'use strict';
// Node without arguments prints diagnostics. With a time and a positive subdivision
// count the script writes a welded OBJ of the prescribed bands to standard output.
const {sin,cos,abs,max,min,hypot,PI}=Math,Q=PI/2,eps=.00001;
const b=4.10,e=.90,L=6.82,A=4.70,C=1.46;
const points=[.09501250983763744,.2816035507792589,.4580167776572274,.6178762444026438,
              .755404408355003,.8656312023878318,.9445750230732326,.9894009349916499];
const weights=[.1894506104550685,.1826034150449236,.16915651939500254,.14959598881657673,
               .12462897125553388,.09515851168249278,.06225352393864789,.027152459411754096];
function integrate(cuts,fn,n,end){
 const s=new Array(n).fill(0);let a=0;
 for(const d of cuts){
  const f=min(d,end);if(f<=a)continue;
  const h=(f-a)/2;
  for(let i=0;i<8;i++)for(const sign of [-1,1]){
   const q=fn(a+h*(1+sign*points[i]));
   for(let j=0;j<n;j++)s[j]+=h*weights[i]*q[j]
  }
  a=f;if(a===end)break
 }
 return s
}
function ramp(x){return x<=-eps?0:x>=eps?x:(x+eps)**2/(4*eps)}
function derivative(x){return x<=-eps?0:x>=eps?1:(x+eps)/(2*eps)}
function knots(q,end){return [end,...q.flatMap(x=>[x-eps,x+eps])].sort((a,b)=>a-b)}
function ordinary(a){
 const B=b-e-1;
 function solve(u){
   const p=u>0?2:0,l=(B-p*sin(u))/cos(u),v=L-e-Q-p*u-l;
   return {x:v+p*cos(u)+1-p-l*sin(u),u,d:abs(u)+l}
 }
 let left=-1,right=.73;
 for(let i=0;i<52;i++){
  const u=(left+right)/2;
  if(solve(u).x>a)left=u;else right=u
 }
 return solve((left+right)/2)
}
function transverse(a){
 let {u,d}=ordinary(a);
 function formula(){
  const j=e+abs(u),k=e+d,l=k+Q+u,sgn=Math.sign(u),cuts=knots([e,j,k,l],L);
  const angle=s=>sgn*(ramp(s-e)-ramp(s-j))-ramp(s-k)+ramp(s-l);
  const value=s=>{
   const w=angle(s),x=sin(w),y=cos(w),du=derivative(s-j)-derivative(s-l),dd=derivative(s-k)-derivative(s-l);
   return [x,y,y*du,y*dd,-x*du,-x*dd]
  };
  return {angle,value,cuts}
 }
 let gap;
 for(let i=0;i<5;i++){
  const {value,cuts}=formula();
  const [x,y,xu,xd,yu,yd]=integrate(cuts,value,6,L),X=x+a,Y=y-b;
  gap=hypot(X,Y);if(gap<1e-14)break;
  const det=xu*yd-xd*yu;
  u-=(X*yd-Y*xd)/det;d-=(Y*xu-X*yu)/det
 }
 if(!(gap<1e-11))throw Error('end positions');
 const {value,cuts,angle}=formula();
 return {length:L,gap,u,d,at(s){
  const [x,y]=integrate(cuts,value,2,s);return [a+x,y,angle(s)]
 }}
}
function central(a){
 const θ=x=>-ramp(x)+ramp(x-Q);
 const turn=integrate(knots([eps,Q+eps],Q+2*eps),s=>[cos(θ(s-eps))],1,Q+2*eps)[0];
 const length=A+C-2*turn+Q+2*eps;
 const start=A+C-a-turn+eps,angle=s=>θ(s-start),ticks=knots([start,start+Q],length);
 function at(s){
  const [x,y]=integrate(ticks,s=>[sin(angle(s)),cos(angle(s))],2,s);
  return [a+x,y,angle(s)]
 }
 const [x,y]=at(length);return {length,gap:hypot(x,y-(A+C-a)),at}
}
function surface(t,N=96){
 if(!(t>=0&&t<=1&&Number.isSafeInteger(N)&&N>=1))throw Error('time or subdivisions');
 const a=A+(C-A)*t,c=A+C-a,P=central(a),Q1=transverse(a),Q2=transverse(c);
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
 part(0,P,.25,.10,P.length-.10,true,true);
 part(1,Q1,.10,.25,L-.10,false,true);
 part(2,Q2,.10,.25,L-.10,false,false);
 const edges=new Map();
 for(const f of faces)for(let i=0;i<3;i++){
   const a=f[i],b=f[(i+1)%3],key=min(a,b)+','+max(a,b);
   if(a===b)throw Error('collapsed facet');
   if(edges.has(key)){
     if(edges.get(key)!==-Math.sign(a-b))throw Error('orientation or multiplicity');
     edges.set(key,0)
   }else edges.set(key,Math.sign(a-b))
 }
 const graph=new Map();
 for(const [key,sign] of edges)if(sign){
  const [a,b]=key.split(',').map(Number),u=sign<0?a:b,v=sign<0?b:a;
  if(graph.has(u))throw Error('multiple boundary branches');graph.set(u,v)
 }
 let boundaries=0;
 while(graph.size){
  let a=graph.keys().next().value,u=a;boundaries++;
  do{if(!graph.has(u))throw Error('boundary');let v=graph.get(u);graph.delete(u);u=v}while(u!==a)
 }
 const chi=vertices.length-edges.size+faces.length;
 if(chi!==-6||boundaries!==8)throw Error('topology');
 const stats={t,a,c,gap:max(P.gap,Q1.gap,Q2.gap),area:2*P.length+1.6*L-.48,vertices:vertices.length,faces:faces.length,chi,boundaries,
  radius:vertices.reduce((r,v)=>max(r,hypot(...v)),0)};
 return {stats,vertices,faces}
}
if(typeof module!=='undefined'&&require.main===module){
 if(process.argv[2]===undefined)console.log(JSON.stringify([0,.25,.5,.75,25/27,1].map(t=>surface(t).stats)));
 else{
  const out=surface(Number(process.argv[2]),Number(process.argv[3]||96));
  for(const p of out.vertices)console.log('v '+p.join(' '));
  for(const f of out.faces)console.log('f '+f.join(' '))
 }
}
