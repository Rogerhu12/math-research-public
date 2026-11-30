"use strict";
// A new physical surface obtained by positive radial B-spline approximation of complete sections.
const parent=require('./3f95_strong_unequal_packet_three_moment_tensor.cjs');
const zero=()=>[0,0,0],ex=[1,0,0],ey=[0,1,0],add=(a,b)=>a.map((v,k)=>v+b[k]),sub=(a,b)=>a.map((v,k)=>v-b[k]),scale=(a,s)=>a.map(v=>v*s);
const a=.111,b=.420;
function radial(x,n){const h=(b-a)/n,z=(x-a)/h,i=Math.min(n-1,Math.max(0,Math.floor(z))),u=z-i,v=1-u;
 return {ids:[i-1,i,i+1,i+2],w:[[v**3/6,(3*u**3-6*u*u+4)/6,(-3*u**3+3*u*u+3*u+1)/6,u**3/6],
 [-v*v/2,(1.5*u-2)*u,(-1.5*u+1)*u+.5,u*u/2].map(q=>q/h),[v,3*u-2,1-3*u,u].map(q=>q/(h*h))]};}
function make(nx=96,ny=512,fit=200){const M=parent.make(nx,ny,fit),X=M.xKnots;
 function phase(t,opts={}){const p=M.phase(t,opts),cache=new WeakMap();
 function sample(x,Y){const v=Math.abs(x),sign=x<0?-1:1;
 if(v<=a||v>=b)return p.sample(x,Y);let memo=cache.get(Y);if(!memo){memo=new Map();cache.set(Y,memo);}
 function row(j){if(!memo.has(j)){const xi=X[j],r=p.sample(xi,Y).map((z,k)=>[sub(z[0],[xi,Y[k],0]),sub(z[2],ey),z[5]]);memo.set(j,r);}return memo.get(j);}
 function control(j,k,o){if(j<=1)return row(0)[k][o];if(j>=nx-1)return zero();return scale(add(row(j)[k][o],row(j+1)[k][o]),.5);}
 const {ids,w}=radial(v,nx);
 return Y.map((y,k)=>{if(y<=-.0388||y>=.0388)return [[x,y,0],ex,ey,zero(),zero(),zero()];
 return [[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]].map(([r,d],j)=>{let val=zero();for(let i=0;i<4;i++)val=add(val,scale(control(ids[i],k,d),w[r][i]));
 return add(val.map((z,i)=>z*(i===0?sign:1)*(r===1?sign:1)),j===0?[x,y,0]:j===1?ex:j===2?ey:zero());});});}
 return {...p,sample};}return {xKnots:Array.from({length:nx+1},(_,i)=>a+i*(b-a)/nx),yKnots:M.yKnots,phase};}
module.exports={make,radial};