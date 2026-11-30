"use strict";
const ends=require('./3f95_strong_unequal_packet_whole_marked_endpoints.cjs');
const {weights}=require('./3f95_strong_unequal_packet_full_shifted_tensor_jets.cjs'),{radial}=require('./3f95_strong_unequal_packet_positive_radial_sections.cjs');
const zero=()=>[0,0,0],ex=[1,0,0],ey=[0,1,0],add=(a,b)=>a.map((q,k)=>q+b[k]),sub=(a,b)=>a.map((q,k)=>q-b[k]),scale=(a,s)=>a.map(q=>q*s),dot=(a,b)=>a.reduce((v,q,k)=>v+q*b[k],0),mix=(a,b,t)=>a.map((q,k)=>(1-t)*q+t*b[k]);
function canonical(p){
 const H=p.grip_center_in_static_shell,d=scale(p.grip_basis[1],1/Math.hypot(...p.grip_basis[1])),Y=p.Y,N=p.X.length-1,G=[.0046172,.0050828];
 function angle(i,y,j,h){const core=v=>v>=G[0]&&v<=G[1];
  function grip(v){return [sub(add(H,scale(d,v-.005)),[0,v,0]),sub(d,ey),zero()];}
  if(i===0&&core(y))return grip(y);const end=k=>i===0&&core(Y[k])?grip(Y[k]):p.rows[i][k],tab=[...end(j),...end(j+1)];
  return h.map(r=>r.reduce((v,q,l)=>add(v,scale(tab[l],q)),zero()).map((v,k)=>i===0&&k===0?0:v));
 }
 function sample(x,ys){const abs=Math.abs(x),sg=x<0?-1:1,R=radial(Math.max(.111,Math.min(.42,abs)),N);return ys.map(y=>{
  if(abs>=.42||y<=-.0388||y>=.0388)return [[x,y,0],ex,ey,zero(),zero(),zero()];
  let j=0,k=Y.length-1;while(k-j>1){const m=(j+k)>>1;if(y<Y[m])k=m;else j=m;}
  const h=weights(y,Y[j],Y[j+1]),memo=new Map(),row=i=>{if(!memo.has(i))memo.set(i,angle(i,y,j,h));return memo.get(i);},control=(i,b)=>i<=1?row(0)[b]:i>=N-1?zero():scale(add(row(i)[b],row(i+1)[b]),.5);
  return [[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]].map(([a,b],l)=>{const f=abs<=.111?(a?zero():row(0)[b]):R.ids.reduce((v,i,k)=>add(v,scale(control(i,b),R.w[a][k])),zero());
   return add(f.map((v,k)=>v*(k===0?sg:1)*(a===1?sg:1)),l===0?[x,y,0]:l===1?ex:l===2?ey:zero());});});}
 return {sample,H,d};}
function graph(f,X,Y){
 let x=X,y=Y,j;
 for(let t=0;t<8;t++){j=f.sample(x,[y])[0];const dx=X-j[0][0],dy=Y-j[0][1];if(Math.max(Math.abs(dx),Math.abs(dy))<1e-15)break;x+=dx;y+=dy;}
 j=f.sample(x,[y])[0];const [p,v,u,a,b,c]=j,D=v[0]*u[1]-u[0]*v[1],iX=[u[1]/D,-v[1]/D],iY=[-u[0]/D,v[0]/D],grad=[dot(iX,[v[2],u[2]]),dot(iY,[v[2],u[2]])],
 C=[a,b,c].map(q=>q[2]-grad[0]*q[0]-grad[1]*q[1]),h=(v,w)=>v[0]*w[0]*C[0]+(v[0]*w[1]+v[1]*w[0])*C[1]+v[1]*w[1]*C[2];
 return {z:p[2],grad,H:[h(iX,iX),h(iX,iY),h(iY,iY)],inverseResidual:Math.max(Math.abs(p[0]-X),Math.abs(p[1]-Y))};}
function step(x,a,b){if(x<=a)return [0,0,0];if(x>=b)return [1,0,0];const s=(x-a)/(b-a),d=b-a;return [s**3*(10-15*s+6*s*s),30*s*s*(1-s)**2/d,60*s*(1-s)*(1-2*s)/(d*d)];}
function bump(x,y){const r=step(Math.abs(x),.111,.42),L=y<=.0046172?step(y,-.0388,.0046172):y>=.0050828?step(-y,-.0388,-.0050828):[1,0,0],w=y-.005;
 const a=[1-r[0],-(x<0?-1:1)*r[1],-r[2]],b=[L[0],(y>=.0050828?-1:1)*L[1],L[2]];
 return [a[0]*b[0]*w,a[1]*b[0]*w,a[0]*(b[0]+w*b[1]),a[2]*b[0]*w,a[1]*(b[0]+w*b[1]),a[0]*(2*b[1]+w*b[2])];}
function make(nx=64,ny=24,nfit=200){
 const src=ends.source().make(nx,ny,nfit),a=canonical(src.phase(0)),b=canonical(src.phase(Math.PI));
 function phase(t){if(t<0||t>Math.PI)throw Error('phase');const s=t/Math.PI,ma=a.d[2]/a.d[1],mb=b.d[2]/b.d[1],m=(1-s)*ma+s*mb,c=1/Math.hypot(1,m),delta=c-((1-s)*a.d[1]+s*b.d[1]),Y=(1-s)*a.H[1]+s*b.H[1],z=(1-s)*(a.H[2]+ma*(Y-a.H[1]))+s*(b.H[2]+mb*(Y-b.H[1]));
  function sample(x,ys){if(s===0)return a.sample(x,ys);if(s===1)return b.sample(x,ys);const va=a.sample(x,ys),vb=b.sample(x,ys);
   return ys.map((y,i)=>{const w=bump(x,y),q=va[i].map((r,j)=>{const v=mix(r,vb[i][j],s);return [v[0],v[1]+w[j]*delta];}),f=graph(a,...q[0]),g=graph(b,...q[0]),p=mix(f.grad,g.grad,s),h=mix(f.H,g.H,s),H=(u,v)=>u[0]*v[0]*h[0]+(u[0]*v[1]+u[1]*v[0])*h[1]+u[1]*v[1]*h[2];
   const zz=[(1-s)*f.z+s*g.z,dot(p,q[1]),dot(p,q[2]),dot(p,q[3])+H(q[1],q[1]),dot(p,q[4])+H(q[1],q[2]),dot(p,q[5])+H(q[2],q[2])];return q.map((v,k)=>[...v,zz[k]]);});}
  return {sample,t,grip_center_in_static_shell:[0,Y,z],grip_basis:[ex,[0,c,m*c],[0,-m*c,c]]};
 }
 return {phase};}
module.exports={make,canonical,graph,bump};
