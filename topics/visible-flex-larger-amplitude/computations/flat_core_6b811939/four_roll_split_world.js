'use strict';
/** Actual Cartesian collar audit, independent of the Gauss/weighted moments.
 * Entire physical x-roll and positive polar cuts determine the two end charts.
 * Panels end at each formula change in the Cartesian curvature basis. */
const fs=require('fs'),I=require('./four_roll_receiver'),P=require('./four_roll_positive_port'),
 B=require('./four_roll_bridge'),W=require('./four_roll_world'),canonical=require('./four_roll_canonical');
const X=[-.9602898564975363,-.7966664774136267,-.525532409916329,-.1834346424956498,.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],
 WT=[.1012285362903763,.2223810344533745,.3137066458778873,.362683783378362,.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
function leg(x){let p=[1,x];for(let k=1;k<8;k++)p.push(((2*k+1)*x*p[k]-k*p[k-1])/(k+1));return p;}
const pol=X.map(leg),S=pol.map((a,i)=>pol.map((b,j)=>{let v=1+X[i];for(let k=1;k<8;k++)v+=b[k]*(a[k+1]-a[k-1]);return v*WT[j]/2;}));
function quadrant(r,inp,Q,fn){
 let n=Q/4,cut=inp.a,span=inp.rho*(1-cut),list=Array.from({length:n+1},(_,i)=>i*Math.PI/(2*n));
 for(let t of [0,.025,.975,1.025]){let u=(inp.rho*cut+span*t)/r;if(u>0&&u<1)list.push(Math.acos(u));}
 list.sort((a,b)=>a-b);let kn=list.filter((q,i)=>i===0||q-list[i-1]>1e-14),pans=[],all=[];
 for(let i=1;i<kn.length;i++){let h=(kn[i]-kn[i-1])/2,m=kn[i]-h,vals=[];
  for(let j=0;j<8;j++){let z=fn(m+h*X[j]),k=z[1],p=z[2]/r,d=1-p*p,b=d+k*z[5]/r;if(!(d>0&&b>0))throw Error('quadrant loses positive rank');
   let e={kk:k*k,d,b:b/d,C:r*Math.sqrt(d),w:h*WT[j]};vals.push(e);all.push(e);}
  pans.push({b:kn[i],h,vals});}
 const f=E=>all.reduce((v,z)=>v+z.w*z.b/Math.sqrt(E*z.d-z.kk),-Math.PI/2);
 let lo=Math.max(...all.map(x=>x.kk/x.d))+1e-14,hi=Math.max(2,2*lo);if(!(f(lo)>0))throw Error('lower period bracket');while(f(hi)>0)hi*=2;
 for(let j=0;j<55;j++){let md=(lo+hi)/2;if(f(md)>0)lo=md;else hi=md;}
 let E=(lo+hi)/2,angle=0,x=0,y=0,xx=[0],yy=[0],jj=1;
 for(let {b,h,vals} of pans){let a=vals.map(z=>z.b/Math.sqrt(E*z.d-z.kk));
  for(let j=0;j<8;j++){let th=angle;for(let k=0;k<8;k++)th+=h*S[j][k]*a[k];
   x+=h*WT[j]*vals[j].C*Math.sin(th);y+=h*WT[j]*vals[j].C*Math.cos(th);}
  angle+=h*a.reduce((s,v,j)=>s+WT[j]*v,0);
  if(jj<=n&&Math.abs(b-jj*Math.PI/(2*n))<8e-14){xx.push(x);yy.push(y);jj++;}}
 if(jj!==n+1)throw Error('lost quadrant node');return {E,xy:xx.map((v,i)=>[x-v,yy[i]]),unwrappedAngleError:Math.abs(angle-Math.PI/2)};
}
function ring(cap,inp,v,r,Q,height){
 const n=Q/4,t=(r-inp.rho)/inp.span,p=v.p,chi=(p.gate?require('./four_roll_gated').gate(t,...p.gate)[0]:1)*t**4*(35+t*(-84+t*(70-20*t))),w=v.x.slice(1+v.m*(v.j+1)),port=P.wrap(cap,r,48,true),memo=new Map(),geom=new Map();
 if(inp.kx||inp.ky||p.axes.join(',')!=='x')throw Error('physical x-roll required');
 const ch=q=>{let z=[0,0,0,0,0,0];for(let k=0;k<w.length;k++){let b=B.rollBasisJet(r,q,inp,'x',k,p.deg);for(let j=0;j<6;j++)z[j]+=w[k]*b[j];}return z;};
 function pp(q){if(!memo.has(q))memo.set(q,port(q));return memo.get(q);}
 const rh=quadrant(r,inp,Q,height),rc=quadrant(r,inp,Q,ch),ro=quadrant(r,inp,Q,q=>{let z=pp(q);return [z.z,z.zr,z.zq,z.zrr,z.zrq,z.zqq];});
 const slope=x=>w.reduce((s,v,j)=>s+v*B.integralRoll(x,inp.rho,p.cut,j,p.deg)[1],0);
 function cx(x){let v=0,lo=0,a=inp.rho*p.cut,b=inp.rho-a;for(let h of [a,a+b*.025,a+b*.975,a+b*1.025,x]){let hi=Math.min(h,x);
  if(hi>lo)v+=B.gauss(u=>{let p=slope(u);if(!(Math.abs(p)<1))throw Error('core slope');return Math.sqrt(1-p*p);},lo,hi);lo=hi;if(lo===x)break;}return v;}
 let F=[],maxCorr=0;for(let i=0;i<=n;i++){let q=i*Math.PI/(2*n),o=pp(q),c=[cx(r*Math.cos(q)),r*Math.sin(q)],v=[];
  for(let k=0;k<2;k++){let d=(1-chi)*(c[k]-rc.xy[i][k])+chi*(o.cart[k][0]-ro.xy[i][k]);v.push(rh.xy[i][k]+d);maxCorr=Math.max(maxCorr,Math.abs(d));}
  v.push(height(q)[0]);F.push(v);}
 let full=Array.from({length:Q},(_,j)=>{const k=j<=n?j:j<=2*n?2*n-j:j<=3*n?j-2*n:4*n-j;return [F[k][0]*(j>n&&j<3*n?-1:1),F[k][1]*(j>2*n?-1:1),F[k][2]];});
 return {F:full,E:rh.E,correction:maxCorr};
}
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
function audit(cap,inp,v,Frozen,Q,N,dr){
 if(Q%4)throw Error('Q divisible by four');const H=v.p.gate?require('./four_roll_gated').heightProvider:W.heightProvider;const get=H(cap,inp,v.x,v.m,v.j,v.p),d1=new Float64Array(Q),d2=new Float64Array(Q);
 for(let i=0;i<Q;i++){let tt=2*Math.PI*i/Q;for(let k=1;k<Q/2;k++){d1[i]-=2*k*Math.sin(k*tt)/Q;d2[i]-=2*k*k*Math.cos(k*tt)/Q;}d2[i]-=(Q/2)**2*Math.cos((Q/2)*tt)/Q;}
 let max=0,C=0,at=[],comp=[0,0,0],corr=0,mn=1,change=0;
 for(let i=0;i<N;i++){let r=inp.rho+inp.span*(i+.37)/N;if(!(r-2*dr>=inp.rho&&r+2*dr<=inp.rho+inp.span))throw Error('external sample');
  const rows=Array.from({length:5},(_,k)=>{let u=r+(k-2)*dr;return ring(cap,inp,v,u,Q,get(u));}),E=Frozen?Frozen(r):rows[2].E,way=rows[2].F,fr=way.map(()=>[0,0,0]),rr=way.map(()=>[0,0,0]);
  change=Math.max(change,Math.abs(E-rows[2].E));corr=Math.max(corr,rows[2].correction);
  for(let j=0;j<Q;j++)for(let k=0;k<3;k++)for(let s=0;s<5;s++){let d=rows[s].F[j][k]-way[j][k];fr[j][k]+=[1,-8,0,8,-1][s]*d/(12*dr);rr[j][k]+=[-1,16,-30,16,-1][s]*d/(12*dr*dr);}
  for(let j=0;j<=Q/4;j++){let fq=[0,0,0],qq=[0,0,0],rq=[0,0,0];
   for(let l=0;l<Q;l++){let a=(Q+j-l)%Q;for(let k=0;k<3;k++){let d=way[l][k]-way[j][k];fq[k]+=d1[a]*d;qq[k]+=d2[a]*d;rq[k]+=d1[a]*(fr[l][k]-fr[j][k]);}}
   let ee=dot(fr[j],fr[j]),ff=dot(fr[j],fq),gg=dot(fq,fq),det=ee*gg-ff*ff,nu=cross(fr[j],fq).map(w=>w/Math.sqrt(det)),l=dot(rr[j],nu),m=dot(rq,nu),n=dot(qq,nu),
    H=(gg*l+ee*n-2*ff*m)/(2*det),K=(l*n-m*m)/det,a=ee/E-1,b=ff/(r*Math.sqrt(E)),c=gg/(r*r)-1,G=Math.abs((a+c)/2)+Math.hypot((a-c)/2,b);
   if(G>max){max=G;at=[r,j*2*Math.PI/Q,a,b,c];}for(let d=0;d<3;d++)comp[d]=Math.max(comp[d],Math.abs([a,b,c][d]));
   C=Math.max(C,Math.abs(H)+Math.sqrt(Math.max(0,H*H-K)));mn=Math.min(mn,Math.sqrt(det)/r);}
 }return {Q,N,dr,gram:max,C,minCross:mn,at,componentBounds:comp,maxCorrection:corr,maxTrialMetricChange:change};
}
module.exports={quadrant,ring,audit};
if(require.main===module){let [warm,reference='-',qq='64',nn='12',step='.00005']=process.argv.slice(2);
 const word=JSON.parse(fs.readFileSync(warm)),inp={...I.INPUT,kx:0,ky:0,a:word.p.cut,span:word.p.span},cap=P.positiveCap('n',word.capJ,word.capNr,word.chart).cap;
 let target=null;if(reference!=='-'){const v=JSON.parse(fs.readFileSync(reference)),c=P.positiveCap('n',v.capJ,v.capNr,v.chart).cap;const makeTarget=v.p.gate?require('./four_roll_gated').canonical:canonical;target=makeTarget(c,inp,v.x,v.m,v.j,v.p,160);}
 console.log(JSON.stringify(audit(cap,inp,word,target,+qq,+nn,+step)));}

