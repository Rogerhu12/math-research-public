'use strict';
// Intended metric uses exact meridian-density integrals and their unique positive
// radial-moment scale k. This quadrature/ODE evaluator approximates that fixed
// continuous input; returned jets need integration-error control under refinement.

const step=x=>x<=0?0:x>=1?1:1/(1+Math.exp(1/x-1/(1-x)));
const glx=[-.9602898564975363,-.7966664774136267,-.525532409916329,-.1834346424956498,.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363];
const glw=[.1012285362903763,.2223810344533745,.3137066458778873,.362683783378362,.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
// Proper coordinate on the new cap starts at zero at the marked positive cut.
function create(front,opts={}){
 const cut=front.cut,a=cut+(opts.hard||.012),b=cut+(opts.blend||.060),H=front.at(cut),A=front.at(a),B=front.at(b);
 if(!(cut<a&&a<b&&b<front.end&&H.K>0))throw Error('positive-germ interval outside prescribed front');
 const q0=Math.acos(H.p),q1=Math.acos(A.p),q2=Math.acos(B.p),length0=A.proper-H.proper;
 if(!(q0<q1&&q1<q2&&q2<Math.PI/2))throw Error('strict increasing polar angle required at this overhanging cut');
 const samples=Array.from({length:257},(_,i)=>front.at(cut+(b-cut)*i/256));
 function find(y,key){let l=0,h=256;while(h-l>1){const k=(l+h)>>1;if(key(samples[k])<y)l=k;else h=k;}return [samples[l],samples[h]];}
 function inProper(s){const x=H.proper+s,[l,r]=find(x,z=>z.proper);let t=l.s+(r.s-l.s)*(x-l.proper)/(r.proper-l.proper);for(let j=0;j<2;j++){const v=front.at(t);t-=(v.proper-x)/v.h;}const f=front.at(t);return {r:f.r,rp:f.p,A:1,logAp:0,K:f.K};}
 const hardCache=new Map();
 function hR(q){if(hardCache.has(q))return hardCache.get(q);
   const [l,h]=find(q,z=>Math.acos(z.p)),t0=Math.acos(l.p),t1=Math.acos(h.p);let t=l.s+(h.s-l.s)*(q-t0)/(t1-t0);
   for(let j=0;j<2;j++){const z=front.at(t);t-=(Math.acos(z.p)-q)*Math.sqrt(1-z.p*z.p)/(z.h*z.K*z.r);}
   const z=front.at(t),v=Math.sin(q)/(z.K*z.r);hardCache.set(q,v);return v;}
 const start=opts.start??2.15,span=opts.span??.55,early=opts.early??.52,params=opts.params||[],sp=[[1.22,1.62],[1.33,1.95],[1.54,2.14],[1.85,2.40],[2.08,2.63]];
 function base(q){let y=early+(1-early)*step((q-start)/span),v=0;for(let j=0;j<params.length;j++){const [l,r]=sp[j],x=(q-l)/(r-l);
   if(x>0&&x<1)v+=params[j]*Math.exp(4-1/(x*(1-x)));}return y*Math.exp(v);}
 const tail=Math.max(start+span,...sp.map(z=>z[1]))+.02;if(!(q2<tail&&tail<Math.PI))throw Error('no round terminal interval');
 function quadrature(f,x,y){
   const m=(x+y)/2,h=(y-x)/2;let s=0;for(let i=0;i<8;i++)s+=glw[i]*f(m+h*glx[i]);return h*s;
 }
 const Ns=opts.N||320,n1=Math.max(32,Math.ceil(Ns/8)),nodes=Array.from({length:n1+1},(_,j)=>q1+(q2-q1)*j/n1);
 for(let i=1;i<=Ns;i++)nodes.push(q2+(tail-q2)*i/Ns);
 const mix=q=>step((q-q1)/(q2-q1)),hard=q=>q>=q2?0:(1-mix(q))*hR(q),soft=q=>(q>=q2?1:mix(q))*base(q);
 let hr=A.r,sr=-Math.sin(tail);for(let i=0;i<nodes.length-1;i++){
   const l=nodes[i],r=nodes[i+1];hr+=quadrature(q=>Math.cos(q)*hard(q),l,r);sr+=quadrature(q=>Math.cos(q)*soft(q),l,r);}
 const k=-hr/sr;if(!(k>0))throw Error('the polar radius moment has no positive scale');
 const dens=q=>hard(q)+k*soft(q),S=[length0],R=[A.r],Z=[0];for(let j=0;j<nodes.length-1;j++){
   const l=nodes[j],r=nodes[j+1];S.push(S[j]+quadrature(dens,l,r));R.push(R[j]+quadrature(q=>Math.cos(q)*dens(q),l,r));
   Z.push(Z[j]+quadrature(q=>Math.sin(q)*dens(q),l,r));}
 const sRound=S.at(-1),tip=sRound+k*(Math.PI-tail),domain=R.at(-1)-k*Math.sin(tail);
 function metric(s){
   if(s< -1e-12||s>tip+1e-12)throw Error('point outside the positive disk');
   s=Math.max(0,Math.min(tip,s));
   if(s<=length0)return inProper(s);
   if(s>=sRound){const q=(tip-s)/k;return {r:Math.max(0,k*Math.sin(q)),rp:-Math.cos(q),A:1,logAp:0,K:1/(k*k)};}
   let l=0,h=S.length-1;while(h-l>1){const j=(l+h)>>1;if(S[j]<s)l=j;else h=j;}
   let q=nodes[l]+(nodes[h]-nodes[l])*(s-S[l])/(S[h]-S[l]);
   for(let j=0;j<3;j++)q-=(S[l]+quadrature(dens,nodes[l],q)-s)/dens(q);
   const r=R[l]+quadrature(t=>Math.cos(t)*dens(t),nodes[l],q);
   return {r,rp:Math.cos(q),A:1,logAp:0,K:Math.sin(q)/(r*dens(q))};
 }
 const tipAfterJoin=Z.at(-1)+k*(1+Math.cos(tail));
 return {metric,tip,cut:0,scale:k,summary:{q0,q1,q2,k,length0,sRound,tip,tail,domain,tipAfterJoin}};
}
module.exports={create};
