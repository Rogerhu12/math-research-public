'use strict';
/* Open shoulder/cap diagnostic. Two true endpoint tensors and Codazzi are integrated
 * by scalar moments, while the full angular Gauss equation is optimized. This is
 * not a closed-surface certificate. Run with Node and both authentic public sources:
 * node positive_moment.js core.js positive_cap.js canonical J N radialModes shapeModes hardQuarterNodes iterations [absolute_runtime_seed.json]
 * canonical is the R1384 omega=.2, cos^6, unscaled smooth exponential .72/.75 cutoff.
 * canonical_scaled uses the normalized C-infinity cutoff with the same endpoints.
 * wide_scaled is a separate [.72,1.02] normalized smooth cutoff with shorter phase interval.
 * soft is a distinct numerical design, omega=.3, (1-.05 sin^2 q), monotone .35/.75 quintic.
 * Use absolute_runtime_seed.json or - after iterations; next optional argument is independent quarter mesh (must divide H-1 after subtracting one).
 * The optional last argument is the optimizer quarter-angle count (default 33); a second ray audit doubles its intervals. Both include added cutoff samples.\n * Output includes independently developed complete single-pose cap and omitted gap.
 */
const fs=require('node:fs'),crypto=require('node:crypto'),path=require('node:path');
const args=process.argv.slice(2),[base,capFile,kind='canonical']=args;
function pin(file,hash){const z=fs.readFileSync(file),got=crypto.createHash('sha1').update('blob '+z.length+String.fromCharCode(0)).update(z).digest('hex');if(got!==hash)throw Error('input blob mismatch '+file+' '+got);return z.toString('utf8')}
pin(capFile,'d430031dcdd1614f21db819d7e774a791b27ba7e');
const {mixedSphere,capLinearSolve,developHalf}=require(path.resolve(capFile));
function buildHard(n,kind){
 if((n-1)%64!==0)throw Error('hardQuarterNodes must be 1 mod 64');
 let raw=pin(base,'d324442220f44329012845c3d7ea073c26303b58'),om=kind==='soft'?.3:.2,rate=kind==='soft'?3.05:3.6,S=.02,mode=kind==='soft'?1:kind==='canonical_scaled'?2:kind==='wide_scaled'?3:0;
 if(!['canonical','canonical_scaled','wide_scaled','soft'].includes(kind))throw Error('unknown waist');
 let prep="const om="+om+", mode="+mode+", tab=[0], dt=Math.PI/65536;\n"+
 "function density(q){if(mode!==1){if(q<=.72)return Math.cos(q)**6;let hi=mode===3?1.02:.75;if(q>=hi)return 0;let z=(mode===3?.30:mode===2?.03:1)*(1/(hi-q)-1/(q-.72));return Math.cos(q)**6*(z>40?Math.exp(-z):z< -40?1:1/(1+Math.exp(z)))}let t=Math.max(0,Math.min(1,(.75-q)/.4));return (1-.05*Math.sin(q)**2)*t**3*(10-15*t+6*t*t)}\n"+
 "function sq(a,b){return (b-a)*(density(a)+4*density((a+b)/2)+density(b))/6}for(let i=0;i<32768;i++)tab.push(tab[i]+sq(i*dt,(i+1)*dt));const norm=(1-om)*Math.PI/(2*tab[32768]);\n"+
 "function waist(q,lambda){if(lambda!==0)throw Error('fixed shape');if(q>=(mode===3?1.02:.75))return [Math.PI/2+om*(q-Math.PI/2),om];let i=Math.floor(q/dt);return [om*q+norm*(tab[i]+sq(i*dt,q)),om+norm*density(q)]}\n";
 raw=raw.slice(0,raw.indexOf('function waist('))+prep+raw.slice(raw.indexOf('function profile('));raw=raw.slice(0,raw.indexOf("if(typeof module!=='undefined')"));raw=raw.replace('C=191/50,S=2527/20000','C='+rate+',S='+S).replace('r=R0+(1-c)/(2*C)','r=R0+om*(1-c)/C').replace('Math.sin(C*s)/2,-C*c/(2*r)','om*Math.sin(C*s),-om*C*c/r');
 const h=new Function(raw+';return {profile,march}')(),rows=h.march(n,0,12,Math.max(28,Math.ceil(n/12))),y=rows.at(-1)[1],Y=[];let maxR=0,measuredC=0;
 for(let [s,z] of rows){let K=h.profile(s)[2];for(let j=0;j<n;j++){let n=z[14*j],m=z[14*j+1],l=(K+m*m)/n;measuredC=Math.max(measuredC,Math.abs((n+l)/2)+Math.hypot((n-l)/2,m));maxR=Math.max(maxR,Math.hypot(...z.slice(14*j+2,14*j+5)))}}
 let hardCartesianC=0;for(let [s,z] of rows){const K=h.profile(s)[2],frames=Array.from({length:n},(_,i)=>z.slice(14*i+2,14*i+14)),lvals=frames.map((_,i)=>(K+z[i*14+1]**2)/z[i*14]);hardCartesianC=Math.max(hardCartesianC,worldProbe(frames,Math.PI/(2*(n-1)),lvals,false).C)}
 for(let j=0;j<65;j++){let off=14*j*(n-1)/64;Y.push(...y.slice(off,off+14))}const a=rows[0][1];
 return {R:h.profile(S),Y,fullY:y,fullN:n,S,C:rate,measuredC,hardCartesianC,maxR,halfaxes:[a[4],-a[14*(n-1)+3]],wide:kind==='wide_scaled'};
}
function shortCloud(N,J,W,d,cap,src,mix,nr){
 const hard=src.fullY||src.Y,H=hard.length/14,dq=Math.PI/(2*(H-1));
 const stations=src.rayCount||33,indices=[...new Set([...Array.from({length:stations},(_,i)=>Math.round(i*(H-1)/(stations-1))),...[.665,.695,.71,.725,.735,.745,.755,.77,.79,.82,.84,.865].map(q=>Math.round(q/dq))])].sort((a,b)=>a-b);
 const angles=indices.map(i=>i*dq),cos=angles.map(q=>Array.from({length:J+1},(_,i)=>Math.cos(2*i*q))),sin=angles.map(q=>Array.from({length:J+1},(_,i)=>Math.sin(2*i*q)));
 const fields=angles.map((q,a)=>Array.from({length:N+1},(_,i)=>{let z=new Float64Array(6);for(let k=0;k<=J;k++){const w=2*k,c=cos[a][k],s=sin[a][k],l=d.l[i][k],m=d.m[i][k];z[0]+=c*l;z[1]+=s*m;z[2]-=w*s*l;z[3]+=w*c*m;z[4]-=w*w*c*l;z[5]-=w*w*s*m}return z}));
 function raw(i,j){let sg=1;if(i<0){i=-i;sg*=(j%3===1?-1:1)*(j>=6&&j<9?-1:1)}if(i>=H){i=2*H-2-i;sg*=(j%3===2?-1:1)*(j>=6&&j<9?-1:1)}return sg*hard[14*i+2+j]}
 const y=indices.map(i=>{let z=new Float64Array(36);for(let j=0;j<12;j++){z[j]=raw(i,j);let v=0,w=0;for(let k=-3;k<=3;k++){v+=[-1,9,-45,0,45,-9,1][k+3]*raw(i+k,j);w+=[2,-27,270,-490,270,-27,2][k+3]*raw(i+k,j)}z[12+j]=v/(60*dq);z[24+j]=w/(180*dq*dq)}return z});
 function step(y,ds,L,R,depth){
   const mid=L.map((v,i)=>(v+R[i])/2),n=12*depth;
   function rhs(y,f){let z=new Float64Array(n);for(let k=0;k<depth;k++)for(let j=0;j<3;j++){
     const h=12*k+j;z[h]=y[h+3];for(let v=0;v<=k;v++){const b=(k===2&&v===1)?2:1,t=12*(k-v)+j,l=b*f[2*v],m=b*f[2*v+1];z[h+3]+=l*y[t+9];z[h+6]+=m*y[t+9];z[h+9]-=l*y[t+3]+m*y[t+6]}
    }return z}
   const a=rhs(y,L),u=new Float64Array(n);for(let i=0;i<n;i++)u[i]=y[i]+ds*a[i]/2;const b=rhs(u,mid);for(let i=0;i<n;i++)u[i]=y[i]+ds*b[i]/2;const c=rhs(u,mid);for(let i=0;i<n;i++)u[i]=y[i]+ds*c[i];const e=rhs(u,R);for(let i=0;i<n;i++)y[i]+=ds*(a[i]+2*b[i]+2*c[i]+e[i])/6;
 }
 const gram=[],jet=[],curvature=[],pole=[],pose=[];let maxR=src.maxR,maxC=0,maxGram=0,minArea=Infinity,whereC=[];
 function probe(z,r,l,i,a,keep){const t=z.subarray(3,6),u=z.subarray(12,15),n=z.subarray(9,12),tq=z.subarray(15,18),qq=z.subarray(24,27);
  const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
  let normal=[t[1]*u[2]-t[2]*u[1],t[2]*u[0]-t[0]*u[2],t[0]*u[1]-t[1]*u[0]],area=Math.hypot(...normal);if(!(area>1e-7))throw Error('singular physical meridian');normal=normal.map(v=>v/area);
  const E=dot(t,t),F=dot(t,u),G=dot(u,u),L=l*dot(normal,n),M=dot(normal,tq),NN=dot(normal,qq),den=area*area,mean=(G*L-2*F*M+E*NN)/(2*den),K=(L*NN-M*M)/den,c=Math.abs(mean)+Math.sqrt(Math.max(0,mean*mean-K)),g=G/r**2-1,f=F/r,e=E-1;
  maxR=Math.max(maxR,Math.hypot(z[0],z[1],z[2]));if(c>maxC){maxC=c;whereC=[i/N,angles[a]]}minArea=Math.min(minArea,area);maxGram=Math.max(maxGram,Math.abs((e+g)/2)+Math.hypot((e-g)/2,f));
  if(keep){gram.push(e,f,g);let err=0;for(let j=0;j<3;j++)err+=(u[j]/r-z[6+j])**2;jet.push(Math.sqrt(err+1e-20)-1e-10);curvature.push(c);}
 }
 for(let a=0;a<angles.length;a++){let z=y[a],f=fields[a];probe(z,d.r[0],f[0][0],0,a,true);for(let i=1;i<=N;i++){step(z,W/N,f[i-1],f[i],3);probe(z,d.r[i],f[i][0],i,a,i%Math.max(1,Math.round(N/10))===0||i===N)}}
 function capdata(s){const coeff=cap.coeff(s);return angles.map(q=>{let l=0,m=0;for(let j=0;j<coeff.length;j++){l+=coeff[j][0]*Math.cos(2*j*q);m-=coeff[j][1]*Math.sin(2*j*q)}return [l*cap.metric(s),m*cap.metric(s)]})}
 let A=capdata(1);for(let i=1;i<=nr;i++){let B=capdata(1-i/nr);for(let a=0;a<angles.length;a++){
   // The radial metric changes on the cap. Use the exact proper length of the coordinate cell for this numerical march.
   const s0=1-(i-1)/nr,s1=1-i/nr,dm=(cap.metric(s0)+4*cap.metric((s0+s1)/2)+cap.metric(s1))/(6*nr);
   step(y[a],dm,A[a].map(v=>v/cap.metric(s0)),B[a].map(v=>v/cap.metric(s1)),1);
   maxR=Math.max(maxR,Math.hypot(y[a][0],y[a][1],y[a][2]));
  }A=B}
 const ax=y.reduce((v,z)=>v+z[0]/y.length,0);let pf=[];for(let i=0;i<y.length;i++){let z=y[i],q=angles[i],f=[];pole.push(z[0]-ax,z[1],z[2]);for(let j=0;j<3;j++)f.push(Math.cos(q)*z[j+3]+Math.sin(q)*z[j+6],-Math.sin(q)*z[j+3]+Math.cos(q)*z[j+6],z[j+9]);pf.push(f)}
 for(let i=0;i<pf.length;i++)for(let j=0;j<9;j++)pose.push(pf[i][j]-pf[0][j]);
 return {D:2*maxR,pole,gram,jet,curvature,pose,pmax:Math.max(...pole.map(Math.abs)),poseMax:Math.max(...pose.map(Math.abs)),angleJetQuarterNodes:indices.length,angleJetMaxC:maxC,angleJetMaxGram:maxGram,minArea,whereC};
}

function shapePrimitive(t,A,B,pc,co){
 let total=(pc+A)*t+(B-2*A)*t*t/2+(A-2*B)*t**3/3+B*t**4/4;
 function moment(omega,power){if(omega===0)return t**(power+1)/(power+1);let v=omega*t;if(Math.abs(v)<1){let z=1,sum=1/(power+1);for(let k=1;k<=10;k++){z*=-v*v/((2*k-1)*(2*k));sum+=z/(power+2*k+1)}return t**(power+1)*sum}
  let real=Math.sin(v)/omega,imag=(1-Math.cos(v))/omega;for(let k=1;k<=power;k++){const nr=(t**k*Math.sin(v)-k*imag)/omega,ni=(-(t**k)*Math.cos(v)+k*real)/omega;real=nr;imag=ni}return real;}
 for(let j=0;j<co.length;j++){let w=j*Math.PI;total+=co[j]*(moment(w,2)-2*moment(w,3)+moment(w,4))}return total;
}
function positiveMom(J,N,V,CN,src,wide=true,nrCap=6){
 const PI=Math.PI,cp=Math.cos,sp=Math.sin,mt=Math.tanh,Q=8*J+16,ts=Array.from({length:N+1},(_,i)=>i/N),q=Array.from({length:Q},(_,i)=>(i+.5)*PI/Q),cs=q.map(x=>Array.from({length:2*J+1},(_,k)=>cp(2*k*x))),ss=q.map(x=>Array.from({length:J+1},(_,k)=>sp(2*k*x))),numFree=(J+1)*V,pp=numFree,pw=2+CN,kp=pp+pw;
 const [ri,rs,K0]=src.R,sy=src.fullY||src.Y,sn=sy.length/14,init=[[],[],[]];for(let g=0;g<3;g++)for(let k=g===2?1:0;k<=J;k++){let a=0;for(let i=0;i<sn;i++){let n=sy[14*i],m=sy[14*i+1],l=(K0+m*m)/n;a+=(i===0||i===sn-1?.5:1)*(g===2?sp(k*PI*i/(sn-1)):cp(k*PI*i/(sn-1)))*(g===2?m:g===1?n:l)}init[g].push(a*(k?2:1)/(sn-1))}
 const LC=new Map();
 function integ(a){let z=[0],d=1/N;for(let i=0;i<N;i+=2){z.push(z[i]+d*(5*a[i]+8*a[i+1]-a[i+2])/12);z.push(z[i]+d*(a[i]+4*a[i+1]+a[i+2])/3)}return z;}
 function calc(x,more=false){
  let W=x[pp],pc=x[kp-1],b=x.slice(pp+1,kp-1),mix=x.slice(kp),A=-rs-pc,B=W*K0*ri+2*A;
  let P=[],Pt=[];for(let t of ts){let v=A+B*t,vt=B;for(let j=0;j<CN;j++){v+=t*t*b[j]*cp(j*PI*t);vt+=b[j]*(2*t*cp(j*PI*t)-t*t*j*PI*sp(j*PI*t))}P.push(pc+(1-t)**2*v);Pt.push((1-t)**2*vt-2*(1-t)*v)}
  const R=ri-W*shapePrimitive(1,A,B,pc,b);if(!(R>.1&&R<1.45&&pc>.015&&pc<.987))throw Error('sphere radius');
  const slope=W*(1-pc*pc)/R;for(let i=0;i<=N;i++){let t=ts[i];P[i]+=slope*t*t*(1-t)*(1.5-2.5*t);Pt[i]+=slope*(3*t-12*t*t+10*t**3)}
  const r=ts.map(t=>ri-W*(shapePrimitive(t,A,B,pc,b)+slope*.5*t**3*(1-t)**2));
  const pBound=Math.abs(pc)+Math.abs(A)+4*Math.abs(B)/27+b.reduce((v,x)=>v+Math.abs(x)/16,0)+2*Math.abs(slope)/9;
  if(!(W>0&&Number.isFinite(pBound)))throw Error('invalid meridional metric');
  // |dr/dt| <= W*pBound. Subdivide any interval whose positive endpoint samples
  // do not give a positive full-cell lower margin. Floating diagnostic only.
  function positiveRadius(t0,t1,r0,r1,depth){
    if(!(r0>0&&r1>0))throw Error('nonpositive interior radial metric');
    const lower=Math.min(r0,r1)-W*pBound*(t1-t0)/2;
    if(lower>0)return lower;
    if(depth===14)throw Error('unresolved radius lower bound');
    const mid=(t0+t1)/2,rad=ri-W*(shapePrimitive(mid,A,B,pc,b)+slope*.5*mid**3*(1-mid)**2);
    return Math.min(positiveRadius(t0,mid,r0,rad,depth+1),positiveRadius(mid,t1,rad,r1,depth+1));
  }
  let minRadiusLower=Infinity;for(let i=0;i<N;i++)minRadiusLower=Math.min(minRadiusLower,positiveRadius(ts[i],ts[i+1],r[i],r[i+1],0));
  const K=Pt.map((v,i)=>v/(W*r[i])),h=P.map((p,i)=>-p/r[i]),key=[R,pc,...mix].join('/');let capObj=LC.get(key);if(!capObj){capObj=mixedSphere(R,pc,[...mix,0],nrCap);if(LC.size>800)LC.clear();LC.set(key,capObj)}let cap=capObj.coeff(1);
  const l=ts.map(()=>Array(J+1)),n=ts.map(()=>Array(J+1)),m=ts.map(()=>Array(J+1).fill(0));
  for(let j=0;j<=J;j++){
    let k=2*j,free=x.slice(j*V,(j+1)*V),l0=init[0][j],n0=init[1][j],l1=cap[j][0],n1=cap[j][2],EL=k?ri*ri*init[2][j-1]:ri*l0,ER=k?R*R*mix[j-1]:R*l1,AL=-W*k*ri*l0,AR=-W*k*R*l1;
    let bvec=[],bp=[],md=[],mp=[],weight=[];for(let i=0;i<=N;i++){let t=ts[i],f=0,df=0;
     for(let a=0;a<V;a++){let freq=(a+1)*PI;f+=free[a]*cp(freq*t);df-=freq*free[a]*sp(freq*t)}
     let Z=k?t*t*(1-t)**2:t*(1-t),Zd=k?2*t*(1-t)*(1-2*t):1-2*t;md.push(Z);mp.push(Zd);
     if(k){bvec.push((1-3*t*t+2*t**3)*EL+(t-2*t*t+t**3)*AL+(3*t*t-2*t**3)*ER+(t**3-t*t)*AR+Z*f);bp.push(6*t*(t-1)*EL+(1-4*t+3*t*t)*AL+6*t*(1-t)*ER+(3*t*t-2*t)*AR+Zd*f+Z*df);
      weight.push((k*k-r[i]*Pt[i]/W-P[i]*P[i])/(k*r[i]**2));}
     else{bvec.push((1-t)*EL+t*ER+Z*f);weight.push(h[i])}
    }
    const right=R*n1-ri*n0+(k?(h[N]*ER-h[0]*EL)/k:0),A0=W*integ(bvec.map((v,i)=>v*weight[i]))[N],den=W*integ(md.map((v,i)=>v*weight[i]))[N],c=(right-A0)/den;
    bvec=bvec.map((v,i)=>v+c*md[i]);let pr=integ(bvec.map((v,i)=>W*v*weight[i]));for(let i=0;i<=N;i++){if(k){l[i][j]=-(bp[i]+c*mp[i])/(W*k*r[i]);n[i][j]=(ri*n0+(h[0]*EL-h[i]*bvec[i])/k+pr[i])/r[i];m[i][j]=bvec[i]/r[i]**2}else{l[i][0]=bvec[i]/r[i];n[i][0]=(ri*n0+pr[i])/r[i]}}
  }
  let row=[],maxG=0,maxC=src.C||3.82,G0=0,sumG=0;for(let i=0;i<=N;i++){let f=Array(2*J+1).fill(0),C=0;for(let z=0;z<Q;z++){let ll=l[i][0],nn=n[i][0],mm=0;for(let j=1;j<=J;j++){ll+=l[i][j]*cs[z][j];nn+=n[i][j]*cs[z][j];mm+=m[i][j]*ss[z][j]}
    let g=ll*nn-mm*mm-K[i];maxG=Math.max(maxG,Math.abs(g));sumG+=g*g;C=Math.max(C,Math.abs((ll+nn)/2)+Math.hypot((ll-nn)/2,mm));for(let k=0;k<=2*J;k++)f[k]+=g*cs[z][k]*(k?2:1)/Q;}
   maxC=Math.max(maxC,C);G0=Math.max(G0,Math.abs(f[0]));let fac=(i===N||i===0?.5:1)/Math.sqrt(N);row.push(...f.map(v=>v*fac));row.push(.15*fac*Math.max(0,C-(src.soft?3.17:3.60)));}
  let xend=(src.S||.125)+W*integ(P.map(v=>Math.sqrt(Math.max(0,1-v*v))))[N],D=2*(xend+R*Math.sqrt((1-pc)/(1+pc)));let cloud=shortCloud(N,J,W,{l,n,m,r,K},capObj,src,mix,24);row.push(.7*Math.max(0,cloud.D-(src.soft?3.10:2.76)));row.push(...cloud.pole.map(a=>.35*a),...cloud.pose.map(v=>.10*v),...cloud.gram.map(v=>.14*v),...cloud.jet.map(v=>.02*v),...cloud.curvature.map(v=>.045*Math.max(0,v-(src.soft?3.17:3.6))));row.push(.13*Math.max(0,cloud.D*Math.max(cloud.angleJetMaxC,src.C)-9.96));return {row,maxG,maxC,G0,minRadiusLower,physical:cloud,rms:Math.sqrt(sumG/((N+1)*Q)),D,r:R,p:pc,fields:more?{r,P,K,l,n,m,cap}:null};
 }
 function seed(){return [...Array(numFree).fill(0),.98,2,...Array(CN-1).fill(0),.47,...Array(J).fill(0)]}
 function fit(x,steps=22,mu=.0003){
  let val=calc(x),cost=val.row.reduce((s,v)=>s+v*v,0),logs=[];
  function bounds(z){return z.map((a,i)=>i===pp?Math.max(.28,Math.min(1.8,a)):i===kp-1?Math.max(.018,Math.min(.975,a)):i>=kp?Math.max(-1.5,Math.min(1.5,a)):Math.max(i<pp?-14:-45,Math.min(i<pp?14:45,a)))}
  for(let it=0;it<steps;it++){let L=x.length,cols=[];for(let j=0;j<L;j++){let s=1.e-5*Math.max(1,Math.abs(x[j])),a=x.slice(),b=x.slice();a[j]-=s;b[j]+=s;let A,B;try{A=calc(a).row}catch(e){}try{B=calc(b).row}catch(e){}cols.push(val.row.map((v,k)=>A&&B?(B[k]-A[k])/(2*s):A?(v-A[k])/s:B?(B[k]-v)/s:0))}
   let H=new Float64Array(L*L),rhs=new Float64Array(L);for(let j=0;j<L;j++){let c=cols[j];for(let i=0;i<c.length;i++)rhs[j]-=c[i]*val.row[i];for(let k=0;k<=j;k++){let s=0,d=cols[k];for(let i=0;i<c.length;i++)s+=c[i]*d[i];H[j*L+k]=H[k*L+j]=s}}
   let ok=false;for(let tr=0;tr<7;tr++){let A=H.slice();for(let j=0;j<L;j++)A[j*L+j]+=mu*(.0001+H[j*L+j]);let u=capLinearSolve(A,rhs,L);for(let rate of [1,.5,.23]){let v=bounds(x.map((a,i)=>a+rate*u[i]));try{let old=calc(v),c=old.row.reduce((s,a)=>s+a*a,0);if(c<cost){cost=c;val=old;x=v;ok=true;break}}catch(e){}}
    if(ok){mu=Math.max(1.e-12,.4*mu);break}mu*=5;}
   if(it%5===0||it===steps-1)logs.push([it,cost,val.maxG,val.maxC,val.D]);if(!ok&&mu>1e6)break;
  }return {x,logs,cost,obs:{G:val.maxG,rms:val.rms,G0:val.G0,C:val.maxC,physical:val.physical,D:val.D,P:val.p,R:val.r}};
 }return {calc,fit,seed};
}function worldProbe(fr,h,lval,periodic){
 const len=fr.length,stop=periodic?len:len-1,k3=[0,1,2],dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
 function read(i,k){if(periodic)return fr[(i%len+len)%len][k];let sign=1;if(i<0){i=-i;if(k%3===1)sign=-1}if(i>=len){i=2*len-2-i;if(k%3===2)sign=-sign}return sign*fr[i][k]}
 function first(i,k){return (-read(i-3,k)+9*read(i-2,k)-45*read(i-1,k)+45*read(i+1,k)-9*read(i+2,k)+read(i+3,k))/(60*h)}
 function second(i,k){return (2*read(i-3,k)-27*read(i-2,k)+270*read(i-1,k)-490*read(i,k)+270*read(i+1,k)-27*read(i+2,k)+2*read(i+3,k))/(180*h*h)}
 let C=0,small=Infinity;for(let i=0;i<len;i++){const z=fr[i],Xq=k3.map(k=>first(i,k)),T=z.slice(3,6),N=z.slice(9,12),Tq=k3.map(k=>first(i,k+3)),Xqq=k3.map(k=>second(i,k)),n=[T[1]*Xq[2]-T[2]*Xq[1],T[2]*Xq[0]-T[0]*Xq[2],T[0]*Xq[1]-T[1]*Xq[0]],area=Math.hypot(...n);
  if(!(area>1.e-9))return {C:Infinity,small:0};let normal=n.map(x=>x/area),E=dot(T,T),F=dot(T,Xq),G=dot(Xq,Xq),a=lval[i]*dot(normal,N),b=dot(normal,Tq),c=dot(normal,Xqq),det=area*area,mean=(G*a-2*F*b+E*c)/(2*det),K=(a*c-b*b)/det;C=Math.max(C,Math.abs(mean)+Math.sqrt(Math.max(0,mean*mean-K)));small=Math.min(small,area)}
 return {C,small};
}
function rimDerivativeJet(frame,i,h,periodic){
 const size=frame.length;function val(k,c){if(periodic)return frame[(k%size+size)%size][c];let sign=1;if(k<0){k=-k;if(c%3===1)sign=-1}if(k>=size){k=2*size-2-k;if(c%3===2)sign=-sign}return sign*frame[k][c]}
 function derivative(base,d){const co=d===1?[-1,9,-45,0,45,-9,1]:[2,-27,270,-490,270,-27,2],den=d===1?60*h:180*h*h;return [0,1,2].map(j=>{let sum=0;for(let k=-3;k<=3;k++)sum+=co[k+3]*val(i+k,base+j);return sum/den})}
 return {q:derivative(0,1),sq:derivative(3,1),qq:derivative(0,2)};
}
function physicalPositive(solve,word,J,N,V,CN,src,rad=160,auditH=65){
 const selected=solve.calc(word,true),d=selected.fields,H=auditH,source=src.fullY||src.Y,Jh=source.length/14,skip=(Jh-1)/(H-1),h=Math.PI/(2*(H-1)),Q=4*(H-1),W=word[(J+1)*V],cuts=[0,1,2],frame=Array.from({length:H},(_,i)=>Array.from(source.slice(i*skip*14+2,i*skip*14+14))),q=frame.map((v,i)=>i*h),cloud=[],cost={Sgram:0,Sframe:0,C:src.C,R:src.maxR};
 if(!Number.isInteger(skip))throw Error("audit quarter mesh must divide source quarter mesh");
 function update(F,ds,l,m){let a=ds*l,b=ds*m,th=Math.hypot(a,b),si=th>1.e-5?Math.sin(th)/th:1-th*th/6,cl=th>2.e-4?(1-Math.cos(th))/th**2:.5-th*th/24,rr=th>2.e-4?(1-si)/th**2:1/6-th*th/120;
 for(let j=0;j<3;j++){let t=F[3+j],e=F[6+j],n=F[9+j],w=a*t+b*e;F[j]+=ds*(t+a*cl*n-a*rr*w);F[3+j]=t+a*si*n-a*cl*w;F[6+j]=e+b*si*n-b*cl*w;F[9+j]=Math.cos(th)*n-si*w}}
 let hardSSJump=0;for(let i=0;i<H;i++){const n=source[i*skip*14],m=source[i*skip*14+1],trueL=(src.R[2]+m*m)/n,usedL=d.l[0].reduce((v,l,j)=>v+l*Math.cos(2*j*q[i]),0);hardSSJump=Math.max(hardSSJump,Math.abs(trueL-usedL)*Math.hypot(...frame[i].slice(9,12)))}
 let actualC=0,capActualC=0;function probe(r,station){let lv=Array.from({length:H},(_,i)=>d.l[station].reduce((sum,a,j)=>sum+a*Math.cos(2*j*q[i]),0));actualC=Math.max(actualC,worldProbe(frame,h,lv,false).C);function read(i,j){let sign=1;if(i<0){i=-i;sign*=j===1?-1:1}if(i>=H){i=2*H-2-i;sign*=j===2?-1:1}return sign*frame[i][j]}
 for(let i=0;i<H;i++){let v=frame[i],a=cuts.map(j=>(-read(i-3,j)+9*read(i-2,j)-45*read(i-1,j)+45*read(i+1,j)-9*read(i+2,j)+read(i+3,j))/(60*h*r)),G=a.reduce((s,x)=>s+x*x,-1),F=cuts.reduce((u,j)=>u+a[j]*v[j+3],0);
  cost.Sgram=Math.max(cost.Sgram,Math.abs(G/2)+Math.hypot(G/2,F));cost.Sframe=Math.max(cost.Sframe,Math.hypot(...a.map((t,j)=>t-v[6+j])));cost.R=Math.max(cost.R,Math.hypot(...v.slice(0,3)));}
 }probe(d.r[0],0);
 for(let i=0;i<N;i++){for(let sub=0;sub<4;sub++){let t=(sub+.5)/4;for(let k=0;k<H;k++){
   let l=0,n=0,m=0;for(let j=0;j<=J;j++){let f=Math.cos(2*j*q[k]),g=Math.sin(2*j*q[k]);l+=f*(d.l[i][j]*(1-t)+d.l[i+1][j]*t);n+=f*(d.n[i][j]*(1-t)+d.n[i+1][j]*t);m+=g*(d.m[i][j]*(1-t)+d.m[i+1][j]*t)}
   cost.C=Math.max(cost.C,Math.abs((l+n)/2)+Math.hypot((l-n)/2,m));update(frame[k],W/(4*N),l,m)}
 }probe(d.r[i+1],i+1)}
 const mix=word.slice((J+1)*V+CN+2),cap=mixedSphere(selected.r,selected.p,[...mix,0],Math.max(8,J+3)),rings=[];
 const ca=developHalf(cap,Q,rad,16,(x,fr)=>{const co=cap.coeff(x),lv=fr.map((_,i)=>co.reduce((sum,row,j)=>sum+row[0]*Math.cos(2*j*i*2*Math.PI/Q),0));capActualC=Math.max(capActualC,worldProbe(fr,2*Math.PI/Q,lv,true).C);rings.push(fr.map(d=>Array.from(d)))});const last=rings.at(-1),z=frame[0],y=last[0],O=Array.from({length:3},(_,i)=>cuts.map(j=>-z[3+i]*y[3+j]+z[6+i]*y[6+j]+z[9+i]*y[9+j])),map=v=>O.map(row=>row.reduce((s,b,i)=>s+b*v[i],0)),anchor=map(y.slice(0,3)).map((a,j)=>z[j]-a),dist=(a,b)=>Math.hypot(...cuts.map(i=>a[i]-b[i]));let seam=0,fseam=0;const jets={s:0,q:0,ss:0,sq:0,qq:0},capCo=cap.coeff(1);
 for(let i=0;i<H;i++){let a=frame[i],b=last[i],pos=map(b.slice(0,3)).map((v,k)=>v+anchor[k]);seam=Math.max(seam,dist(a,pos));for(let j of [3,6,9]){let ax=map(b.slice(j,j+3)).map(x=>(j===3?-1:1)*x);fseam=Math.max(fseam,dist(ax,a.slice(j,j+3)));if(j===3)jets.s=Math.max(jets.s,dist(ax,a.slice(j,j+3)))}
 const sh=rimDerivativeJet(frame,i,h,false),cp=rimDerivativeJet(last,i,2*Math.PI/Q,true),ll=d.l[N].reduce((v,l,j)=>v+l*Math.cos(2*j*q[i]),0),lc=capCo.reduce((v,row,j)=>v+row[0]*Math.cos(2*j*q[i]),0);
 for(const key of ['q','sq','qq'])jets[key]=Math.max(jets[key],dist(sh[key],map(cp[key]).map(v=>key==='sq'?-v:v)));
 jets.ss=Math.max(jets.ss,dist(a.slice(9,12).map(v=>ll*v),map(b.slice(9,12)).map(v=>lc*v)));
 }
 for(let f of rings)for(let a of f){let z=map(a.slice(0,3));cost.R=Math.max(cost.R,Math.hypot(...z.map((v,k)=>v+anchor[k])))}cost.R=Math.max(cost.R,Math.hypot(...anchor));
 return {shoulderGram:cost.Sgram,frameIntegral:cost.Sframe,hemisphereDProxy:2*cost.R,angularAuditQuarterNodes:H,shoulderActualCurvature:actualC,capActualCurvature:capActualC,fieldCurvatureProxy:Math.max(cost.C,ca.C),twoPieceSampleCurvature:Math.max(actualC,capActualC,src.hardCartesianC||src.C),twoPieceCDProxy:2*cost.R*Math.max(actualC,capActualC,src.hardCartesianC||src.C),capGram:ca.gram,capG:ca.gauss,hardRimRadialSecondJetGap:hardSSJump,rimPositionSeam:seam,rimFrameSeam:fseam,capRimPhysicalDerivativeGaps:jets,physicalPole:anchor,waistMarks:src.wide?{h:Math.PI/2-.49,diagnosticDeltaLower:.58155410974,ratioToSampleExtent:(.58155410974)/(2*cost.R)}:src.soft?{sampledDelta:src.halfaxes[0]-src.halfaxes[1],sampleProxyRatio:(src.halfaxes[0]-src.halfaxes[1])/(2*cost.R)}:{certifiedDeltaFloor:.71189498,ratioToSampleExtent:.71189498/(2*cost.R)},rimRadiusDifference:d.r[N]-selected.r,rimKResidual:d.K[N]-(1-selected.p**2)/selected.r**2};
}const J=Number(args[3]||3),N=Number(args[4]||36),V=Number(args[5]||5),CN=Number(args[6]||5),H=Number(args[7]||385),steps=Number(args[8]||30),src=buildHard(H,kind);src.soft=kind==='soft';src.rayCount=Number(args[11]||33);if(!Number.isInteger(src.rayCount)||src.rayCount<33||src.rayCount>H)throw Error('quarter rays must be an integer in [33,H]');
if(J>23||J<1||N%2||N<12||H<65||H>8193||V<1||CN<1||steps<0)throw Error('invalid model size');
const m=positiveMom(J,N,V,CN,src,true,Math.max(6,J+2)),seed=args[9]&&args[9]!=='-'?JSON.parse(fs.readFileSync(args[9],'utf8')).x:m.seed(),opt=m.fit(seed,steps),NN=2*N;
const auditSource={...src,rayCount:Math.min(H,2*src.rayCount-1)};const check=positiveMom(J,NN,V,CN,auditSource,true,Math.max(8,J+3)),field=check.calc(opt.x),actual=physicalPositive(check,opt.x,J,NN,V,CN,src,160,Number(args[10]||Math.min(129,src.fullN)));
const stages={G:opt.obs.G,meanG:opt.obs.G0,rms:opt.obs.rms,shapeOperatorProxy:opt.obs.C,proxyD:opt.obs.physical.D,pole:opt.obs.physical.pmax,poseDeparture:opt.obs.physical.poseMax,trueQ:opt.obs.physical.angleJetQuarterNodes,angleJetC:opt.obs.physical.angleJetMaxC,actualMeridianGram:opt.obs.physical.angleJetMaxGram,whereCurvature:opt.obs.physical.whereC};
console.log(JSON.stringify({kind,J,N,V,CN,H,steps,metricDesignKnobs:2+CN,capMixedKnobs:J,freeCodazziKnobs:(J+1)*V,hardShapeOperatorProxy:src.measuredC,hardCartesianC:src.hardCartesianC,hardTheoremCurvatureBound:src.soft||src.wide?null:3.60,hardHalfaxes:src.halfaxes,stages,refinedG:field.maxG,independentRadialRays:{trueQ:field.physical.angleJetQuarterNodes,C:field.physical.angleJetMaxC,G:field.physical.angleJetMaxGram,pole:field.physical.pmax,whereC:field.physical.whereC,area:field.physical.minArea,frameMismatch:field.physical.poseMax},floatingAllCellRadiusLower:field.minRadiusLower,actual,x:opt.x}));
