"use strict";
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const central=require('./3f95_strong_unequal_packet_shifted_nonruled_grip.cjs');
const original='2da6ef5fd681e385e9f91df89f2bdfb704bfac0221f5e235d68f75c35f61af4e';
function mount(){
 const p=path.join(__dirname,'3f95_strong_unequal_packet_complete_shifted_sections.cjs'),s=fs.readFileSync(p,'utf8');
 if(crypto.createHash('sha256').update(s).digest('hex')!==original)throw Error('literal full-section source');
 const before='function make(n=64,nFit=200){\n const model=grip.make(nFit,n),';
 const after='function make(n=64,nFit=200,model){\n if(model.x.length!==n)throw Error("extended longitudinal knots");const ';
 if(s.split(before).length!==2)throw Error('section assembly');
 return Function('module','require',s.replace(before,after)+'\nreturn module.exports;')({},require);
}
const zero=()=>[0,0,0],ex=[1,0,0],ey=[0,1,0],add=(v,w)=>v.map((q,j)=>q+w[j]),sub=(v,w)=>v.map((q,j)=>q-w[j]),scale=(v,b)=>v.map(q=>q*b);
const low=-.0388,high=.0388,ga=.0046172,gb=.0050828;
function weights(x,L,R){
 const h=R-L,u=(x-L)/h,v=1-u,us=u*u,vs=v*v;
 // Flat jets through order two at the opposite endpoint.
 const shapes=[
 [vs*v*(1+3*u+6*us),-30*us*vs,-60*u*v*(1-2*u)],
 [h*u*vs*v*(1+3*u),h*(1-18*us+32*us*u-15*us*us),h*(-36*u+96*us-60*us*u)],
 [.5*h*h*us*vs*v,.5*h*h*u*vs*(2-5*u),.5*h*h*v*(2-16*u+20*us)],
 [us*u*(10-15*u+6*us),30*us*vs,60*u*v*(1-2*u)],
 [h*us*u*(-4+7*u-3*us),h*us*(-12+28*u-15*us),h*u*(-24+84*u-60*us)],
 [.5*h*h*us*u*vs,.5*h*h*us*v*(3-5*u),.5*h*h*u*(6-24*u+20*us)]];
 return [0,1,2].map(d=>shapes.map(q=>q[d]/h**d));
}
function find(x,z){let l=0,h=z.length-1;while(h-l>1){const j=(l+h)>>1;if(x<z[j])h=j;else l=j;}return l;}
function derivativeRules(nodes){
 return nodes.map((p,i)=>{if(i===0||i===nodes.length-1)return [[],[]];const start=Math.max(0,Math.min(nodes.length-5,i-2)),ids=Array.from({length:5},(_,k)=>start+k);
 const sc=nodes[start+4]-nodes[start],rs=ids.map(j=>(nodes[j]-p)/sc);
 return [1,2].map(d=>ids.map((j,k)=>{let P=[1];for(let l=0;l<5;l++)if(l!==k){
  const h=rs[k]-rs[l],q=Array(P.length+1).fill(0);P.forEach((a,n)=>{q[n]-=a*rs[l]/h;q[n+1]+=a/h;});P=q;}
  return [j,(d===2?2:1)*P[d]/sc**d];}));});
}
function combine(rows,coef){const out=[0,0,0];for(let k=0;k<coef.length;k++){if(!coef[k])continue;for(let j=0;j<3;j++)out[j]+=coef[k]*rows[k][j];}return out;}
function make(nx=64,ny=160,fit=200){
 const init=central.make(fit,nx),X=[.111,...init.x,.420],S={x:X,section(t,ys,opt){
  const v=init.section(t,ys,opt),H=v.grip_center_in_static_shell,d=v.grip_basis[1],J=ys.map((y,k)=>[[add(add(H,[.111,0,0]),scale(d,y-.005)),ex,d,zero(),zero(),zero()],...v.jets[k],[[.420,y,0],ex,ey,zero(),zero(),zero()]]);
  return {...v,x:X,jets:J};}};
 const f=mount().make(X.length,fit,S),xRules=derivativeRules(X);
 const Y=[...new Set([...Array.from({length:ny+1},(_,i)=>low+(high-low)*i/ny),...Array.from({length:8},(_,j)=>[0,.00714,.46886,.476,.524,.53114,.99286,1].map(u=>.0097*(j-4+u))).flat(),ga,gb,ga-.0006,gb+.0006,.00465,.005,.00505].map(y=>+y.toFixed(13)))].sort((u,v)=>u-v);
 function phase(t,opts={}){
 const native=f.frame(t,Y,opts),H=native.grip_center_in_static_shell,d=native.grip_basis[1];
 const row=native.jets.map((q,i)=>q.map((s,j)=>{const y=Y[j];
  if(i===X.length-1||j===0||j===Y.length-1)return [zero(),zero(),zero()];
  if(i===0&&y>=ga&&y<=gb)return [sub(add(H,scale(d,y-.005)),[0,y,0]),sub(d,ey),zero()];
  return [sub(s[0],[X[i],y,0]),sub(s[1],ey),s[2]];}));
 function angular(i,y,j,w){if(i===X.length-1)return [zero(),zero(),zero()];
  if(i===0&&y>=ga&&y<=gb)return [sub(add(H,scale(d,y-.005)),[0,y,0]),sub(d,ey),zero()];
  const a=[...row[i][j],...row[i][j+1]];return w.map(v=>combine(a,v));}
 function sample(x,ys){
 const sgn=x<0?-1:1,ax=Math.abs(x),a=Math.max(.111,Math.min(.420,ax)),i=find(a,X),wx=weights(a,X[i],X[i+1]);
 return ys.map(y=>{if(y<low||y>high||ax>=.420)return [[x,y,0],ex,ey,zero(),zero(),zero()];
  if(ax<=.111&&y>=ga&&y<=gb)return [add(add(H,[x,0,0]),scale(d,y-.005)),ex,d,zero(),zero(),zero()];
  const j=find(y,Y),wy=weights(y,Y[j],Y[j+1]),cache=new Map();
  function node(k){if(!cache.has(k))cache.set(k,angular(k,y,j,wy));return cache.get(k);}
  const dv=(k,order,b)=>{const rr=xRules[k][order];return rr.length?combine(rr.map(z=>node(z[0])[b]),rr.map(z=>z[1])):zero();};
  const derivative=(dx,dy)=>{if(ax<=.111)return dx?zero():node(0)[dy];
   const A=[],B=[];for(const k of [i,i+1]){A.push(node(k)[dy],dv(k,0,dy),dv(k,1,dy));}
   return combine(A,wx[dx]).map((z,k)=>z*(k===0?sgn:1)*(dx===1?sgn:1));};
  return [[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]].map(([dx,dy],k)=>add(derivative(dx,dy),k===0?[x,y,0]:k===1?ex:k===2?ey:zero()));});
 }
 return {t,sample,grip_center_in_static_shell:H,grip_basis:native.grip_basis,section_stats:native.stats};}
 return {xKnots:X,yKnots:Y,phase};}
module.exports={make,weights,derivativeRules};
if(require.main===module){const p=make(+(process.argv[2]||48),+(process.argv[3]||128));for(const t of [0,Math.PI/2,Math.PI]){const q=p.phase(t),sites=[-.3312,-.111,0,.111,.2141,.42];
 console.log(JSON.stringify({t,knots:[p.xKnots.length,p.yKnots.length],actual_grip:q.grip_center_in_static_shell,zero_rim:Math.max(...sites.flatMap(x=>q.sample(x,[low,high]).map((r,k)=>Math.hypot(...sub(r[0],[x,k?high:low,0])))))}));}}
