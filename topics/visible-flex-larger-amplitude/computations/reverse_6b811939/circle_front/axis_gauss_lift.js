'use strict';
const {FFT}=require('../r389_receiver_core');
const dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0);
function window(t,flat,end){const sign=t<0?-1:1,t0=Math.abs(t);if(t0<=flat||t0>=end)return[t0<=flat?1:0,0,0];const z=(t0-flat)/(end-flat),h=end-flat,a=Math.exp(-1/z),b=Math.exp(-1/(1-z)),f=a/(a+b);if(f===0||f===1)return[1-f,0,0];const l=z**-2+(1-z)**-2,g=-2/z**3+2/(1-z)**3;return [1-f,-sign*f*(1-f)*l/h,-f*(1-f)*((1-2*f)*l*l+g)/(h*h)];}
function apply(data,model,{full=.055,release=.18,angularFlat=.24,angularEnd=.67,sub=6}={}){
 const Q=data.Q,fft=new FFT(Q),records=[],s0=data.release;let denom=Infinity,polar=false;
 for(const row of data.gs){if(row.s>s0+release+.05)break;const g=model.at(row.s),p=row.pts.map(a=>a.base),world=(i,j)=>{const q=2*Math.PI*i/Q,c=Math.cos(q),s=Math.sin(q),v=p[i][j];return[c*v[0]-s*v[1],s*v[0]+c*v[1],v[2]];};
  const ext=Array.from({length:Q},(_,i)=>{let k=i,x=1,y=1;if(k>Q/2){k=Q-k;y=-1;}if(k>Q/4){k=Q/2-k;x=-1;}const v=world(k,3);return [x*v[0],y*v[1],v[2]];});const xxq=[0,1].map(j=>fft.op(ext.map(v=>v[j]),1));
  const pairs=[0,Q/4].map((i,k)=>{const q=k*Math.PI/2,er=[Math.cos(q),Math.sin(q),0],et=[-er[1],er[0],0],ww=[0,1,2,3,4,5].map(j=>world(i,j)),a=ww[5].map(v=>v*row.r**2);
     return {er,et,ax:[dot(ww[0],er),ww[0][2]],du:[dot(ww[1],er),ww[1][2]],dd:[dot(ww[3],er),ww[3][2]],u:dot(ww[2],et)*row.r,ut:dot(ww[4],et)*row.r,utt:et[0]*xxq[0][i]+et[1]*xxq[1][i],a:[dot(a,er),a[2]]};});
  records.push({t:row.s,g,pairs});}
 const states=records[0].pairs.map(w=>[...w.ax,Math.atan2(w.du[1],w.du[0])]);const coeff=new Map(),weights=[1,2,2,1],term=(u,v,h)=>u.map((z,j)=>z+h*v[j]);
 function rate(g,A,y){const c=Math.cos(y[2]),s=Math.sin(y[2]),h=dot([-s,c],A);denom=Math.min(denom,h);if(h<=1e-6)throw Error('nonpositive hoop normal curvature on controlled mirror');return[g.h*c,g.h*s,g.h*g.K*g.r*g.r/h];}
 for(let i=0;i<records.length;i++){const {t,g,pairs}=records[i];if(t-s0>release)break;
  if(i){const old=records[i-1],dt=(t-old.t)/sub;for(let k=0;k<2;k++){const a=old.pairs[k].a,b=pairs[k].a;
   for(let l=0;l<sub;l++){const get=(f,z)=>{const x=(l+f)/sub,A=a.map((v,j)=>v+x*(b[j]-v));return rate(model.at(old.t+(l+f)*dt),A,z);},y=states[k],c0=get(0,y),c1=get(.5,term(y,c0,dt/2)),c2=get(.5,term(y,c1,dt/2)),c3=get(1,term(y,c2,dt));for(let j=0;j<3;j++)y[j]+=dt*(c0[j]+2*c1[j]+2*c2[j]+c3[j])/6;}}}
  const tube=window(t-s0,full,release),w=pairs.map((v,k)=>{const y=states[k],c=Math.cos(y[2]),s=Math.sin(y[2]),[u,z,beta]=rate(g,v.a,y),dd=g.h*g.dhLog,acc=[dd*c-g.h*beta*s,dd*s+g.h*beta*c],b=[y[0]-v.ax[0],y[1]-v.ax[1],g.r-v.u],bt=[u-v.du[0],z-v.du[1],g.h*g.p-v.ut],btt=[acc[0]-v.dd[0],acc[1]-v.dd[1],g.h*g.dhLog*g.p-g.h*g.h*g.K*g.r-v.utt];return [b.map(z=>tube[0]*z),bt.map((z,j)=>tube[0]*z+tube[1]*b[j]),btt.map((z,j)=>tube[0]*z+2*tube[1]*bt[j]+tube[2]*b[j])];});coeff.set(t,w);}
 const sd=[0,1,0,2,1,0],qd=[0,0,1,0,1,2];
 const gs=data.gs.map(row=>{if(!coeff.has(row.s))return row;const w=coeff.get(row.s);return {...row,pts:row.pts.map((pt,i)=>{const q=i*2*Math.PI/Q,c=Math.cos(q),s=Math.sin(q);
  const base=pt.base.map((v,j)=>{const out=v.slice();for(let k=0;k<=1;k++){const ang=k*Math.PI/2,del=q-ang,[H,P,T]=window(del,angularFlat,angularEnd),h=[H,P,T][qd[j]],d=[del*H,H+del*P,2*P+del*T][qd[j]],b=w[k][sd[j]],dx=(k?0:1)*h*b[0]-(k?1:0)*d*b[2],dy=(k?1:0)*h*b[0]+(k?0:1)*d*b[2],scale=1/row.r**qd[j];out[0]+=scale*(c*dx+s*dy);out[1]+=scale*(-s*dx+c*dy);out[2]+=scale*h*b[1];}return out;});return {...pt,base};})};});return {data:{...data,gs},minDenom:denom,core:s0,full,release};}
module.exports={apply};