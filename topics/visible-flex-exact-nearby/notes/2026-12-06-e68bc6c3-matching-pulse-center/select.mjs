import { read,requireSHA256,writeTrial,makeLibrary,input,par } from "./common.mjs";
import fs from "node:fs";
import path from "node:path";
const [stage,out,tArg="0",sArg="0"] = process.argv.slice(2);
const t=Number(tArg),s=Number(sArg);
if(!(t>=0&&t<=1&&s>=-1&&s<=1))throw Error("R422 parameter range");
par.om=5.3+.8*t;par.c=.0196+.0377*t+.005*s;
if (!["root","inner"].includes(stage)||!out) throw Error("Use select.mjs root|inner OUTPUT-DIRECTORY");
fs.mkdirSync(out,{recursive:true});
fs.writeFileSync(path.join(out,"parameter.json"),JSON.stringify({t,s}));
const profile = "function profile(y){const om=par.om,c=par.c,e=.05,S=t=>t<=0?0:t>=1?1:t**3*(10+t*(-15+6*t)),dS=t=>t<=0||t>=1?0:30*t*t*(1-t)**2;\n function pair(z){if(z<-.07||z>3.3)return [0,0];const x=Math.sin(z),t=(x+e)/(2*e),v=x<=-e?0:x>=e?x:2*e*t**4*(t*t-3*t+2.5);return [v,S(t)*Math.cos(z)];}\n const z=om*y,[j,dj]=z<=1.6?[Math.sin(z),Math.cos(z)]:pair(z),[p,dp]=pair(om*(y-c)),u=(y-.005)/.395;return [.025*S(u)+2*j/om+field.amp*p,.025*dS(u)/.395+2*dj+om*field.amp*dp];}";
function solver(kind) {
  const donor = read("../2026-12-06-e68bc6c3-matching-pulse-design.mjs");
  requireSHA256(donor,"0cb696d96c2abb1fe57275e8a9817d15c82a403531df3c43934432f6d22584fb");
  const metric = donor.slice(donor.indexOf("function smoothStep"),donor.indexOf("const edgeSteps="));
  const original = read("../2026-12-05-a95a6ced-root-moment/gauss-design.mjs");
  requireSHA256(original,"a2563b1539504d88bc71d49fa9be9fcd3e49c47fa0d7e9492c9708e25a6aa8c3");
  let gauss=original.slice(original.indexOf("function highCap"),original.indexOf("const o=JSON.parse"));
  gauss=gauss.replace("cells*8,xlen","cells*32,xlen").replace("let p=t*8","let p=t*32")
    .replace("N=cells-cutCells;const xs=","N0=cells-cutCells;const baseXs=")
    .replace("const sq=Math", "const refine=x=>{const y=fine.samples[Math.min(cells*32,Math.round(32*x))].y;const centers=[par.c,Math.PI/par.om,par.c+Math.PI/par.om];const d=Math.min(...centers.map(z=>Math.abs(y-z)));return d<.022?12:d<.032?4:1;};const xs=[0];for(let i=0;i<baseXs.length-1;i++){const l=baseXs[i],r=baseXs[i+1],n=refine((l+r)/2);for(let j=1;j<=n;j++)xs.push(l+(r-l)*j/n);}const N=xs.length-1;const sq=Math");
  if(kind==="root") {
    gauss=gauss.replace("const Urows=Array.from({length:maxSaved?N+1:0}",
      "const lastSaved=sam.findIndex(k=>k.y>.09)+1;const Urows=Array.from({length:maxSaved?lastSaved:0}")
      .replace("Vrows=Array.from({length:maxSaved?N+1:0}","Vrows=Array.from({length:maxSaved?lastSaved:0}")
      .replace("if(j<maxSaved&&it===iterations-1)","if(j<maxSaved&&i<lastSaved&&it===iterations-1)")
      .replace(")),sam,hs,amplitude:",")),sam:sam.slice(0,lastSaved),hs:hs.slice(0,lastSaved),amplitude:");
  }
  return Function("par",metric+"\n"+gauss+"\nreturn highCap;")(par);
}
function jets(field) {
  const original=read("../2026-12-05-a95a6ced-root-moment/physical-jets.mjs");
  requireSHA256(original,"e0930d1af1170b36e4095250cba660cc457b8f90a50b304619e503a5df62966a");
  const code=original.slice(original.indexOf("const {sam"),original.indexOf("function profile(y)"))+
    profile+"\n"+original.slice(original.indexOf("const rr="),original.indexOf("const rootData="));
  return Function("par","field",code+"\nreturn {root:rr,means,inner};")(par,field);
}

function signedFields(root,amp,W=2048,cut=384){const count=root.length,trig=makeLibrary(1700).buildTrig(W/2);const K=Function('par','field',profile+';return profile;')(par,{amp});
 const rev=new Int32Array(W);for(let i=1,t=0;i<W;i++){let d=W>>1;while(t&d){t^=d;d>>=1;}t^=d;rev[i]=t;}
 const co=trig.co,si=trig.si;function fft(x,y,s){for(let i=0;i<W;i++)if(i<rev[i]){const j=rev[i],a=x[i],b=y[i];x[i]=x[j];y[i]=y[j];x[j]=a;y[j]=b;}
 for(let l=2;l<=W;l*=2){const h=l/2,step=W/l;for(let i=0;i<W;i+=l)for(let j=0;j<h;j++){const k=j*step,u=i+j,v=u+h,a=co[k]*x[v]-s*si[k]*y[v],b=co[k]*y[v]+s*si[k]*x[v];x[v]=x[u]-a;y[v]=y[u]-b;x[u]+=a;y[u]+=b;}}}
 const F=new Float64Array(W),I=new Float64Array(W);function wave(z){F.fill(0);I.fill(0);F[0]=z[0];for(let j=1;j<z.length;j++)F[j]=F[W-j]=z[j]/2;fft(F,I,1);return F.slice();}
 function coeff(z){F.set(z);I.fill(0);fft(F,I,-1);return Array.from({length:cut+1},(_,j)=>j?2*F[j]/W:0);}
 function dtheta(z){F.set(z);I.fill(0);fft(F,I,-1);for(let j=0;j<W;j++){const k=2*(j===W/2?0:j<W/2?j:j-W)/W,a=F[j];F[j]=-k*I[j];I[j]=k*a;}fft(F,I,1);return F.slice();}
 function cub(u,v,du,dv,h,x){const a=h*du,b=h*dv,d=v-u;return u+x*(a+x*(3*d-2*a-b+x*(a+b-2*d)));}
 function row(k){const z=root[k];return {y:z.s.y,a:z.s.a,v:z.s.v,P:wave(z.P),py:wave(z.Py)};}
 const a0=1.1498119348148124,q0=wave([0,...input.map((v,i)=>v*a0*a0/(2*(i+1)))]),states=[{s:-1,q:q0.slice(),stash:[]},{s:1,q:q0.slice(),stash:[]}];
 function rate(w,geom,sg){const p=dtheta(w),o=new Float64Array(W),r=sg*(.000066-.0006*geom.y);for(let j=0;j<W;j++)o[j]=(geom.a2*geom.K+p[j]*p[j]/geom.a2)/(geom.P[j]+r);return o;}
 function update(q,k,t){const o=new Float64Array(W);for(let i=0;i<W;i++)o[i]=q[i]+t*k[i];return o;}
 let a=row(0);for(let k=0;k<count-1;k++){const b=row(k+1),h=b.y-a.y,n=Math.ceil(h/.000125);
 function geo(x){const pp=new Float64Array(W),y=a.y+x*h,aa=cub(a.a,b.a,a.v,b.v,h,x);for(let j=0;j<W;j++)pp[j]=cub(a.P[j],b.P[j],a.py[j],b.py[j],h,x);return {y,a2:aa*aa,K:K(y)[0],P:pp};}
 for(let i=0;i<n;i++){const l=geo(i/n),m=geo((i+.5)/n),r=geo((i+1)/n),dt=h/n;
 for(const st of states){const J=rate(st.q,l,st.s);if(i===0){st.stash.push({q:coeff(st.q),qy:coeff(J)});}
 const J2=rate(update(st.q,J,dt/2),m,st.s),J3=rate(update(st.q,J2,dt/2),m,st.s),J4=rate(update(st.q,J3,dt),r,st.s);for(let j=0;j<W;j++)st.q[j]+=dt*(J[j]+2*J2[j]+2*J3[j]+J4[j])/6;}}
 a=b;}for(const st of states){const geom={y:a.y,a2:a.a*a.a,K:K(a.y)[0],P:a.P};st.stash.push({q:coeff(st.q),qy:coeff(rate(st.q,geom,st.s))});}
 return Object.fromEntries(states.map(st=>[st.s,st.stash]));}
function weights(nodes,info,exactFlux) {
 const original=read("../2026-12-05-a95a6ced-root-moment/radial-weight.mjs");
 requireSHA256(original,"e6c0131dcbd9baee2e042b58b735ecae80f224d2775deebaf2bf7fbdbfe47a11");
 let code=original.slice(original.indexOf("function fftMaker"),original.indexOf("function profile(y)"))+
   profile+"\n"+original.slice(original.indexOf("const width="),original.indexOf("const i0="));
 if(exactFlux)code=code.replace("return {y,a,v,l,ly,r,min,maxR};",
   "return {y,a,v,l,ly,r,min,maxR,A,Ay,Bts,B,Bys,K,Kp};");
 const last=exactFlux?"const i0=nodes.findLastIndex(n=>n.y<.035),i2=nodes.findLastIndex(n=>n.y<1.49),sub=det.sub||5;\n const final=state(i2-1,1),weights=[[final.y,det.end||.000065]],row=[],order=[0,.25,.5,.75,1];let high=final,wr=weights[0][1],maxR=0,slopemax=0,slopeMin=1e40;\n for(let i=i2-1;i>=i0;i--)for(let k=sub-1;k>=0;k--){const st=order.map((u,j)=>j===4?high:state(i,(k+u)/sub)),dy=st[4].y-st[0].y;let wl=wr,prev,sl=0;\n for(let it=0;it<6;it++){sl=-Infinity;for(let j=0;j<st.length;j++){const q=st[j],w=wl*(1-order[j])+wr*order[j],nv=q.l.length;\n for(let p=0;p<nv;p++){const A=q.A[p],Ay=q.Ay[p],B=q.B[p],Bt=q.Bts[p],D=q.K+B*B,Dp=q.Kp+2*B*q.Bys[p],aD=q.a*D,pr=q.v*D+q.a*Dp;\n for(const sg of [-1,1]){const z=A+sg*w,z2=z*z,v=(z2*(det.floor+(q.y>=.607&&q.y<=.628?.000015:0))+sg*(z2*(Bt+q.v*z)+aD*Ay-z*pr))/aD;if(v>sl)sl=v;}}}\n const n=wr+dy*(sl+1e-10);if(Math.abs(n-wl)<1e-15){wl=n;break;}prev=wl;wl=n;}\n if(!(wl>0)||!Number.isFinite(wl))throw Error('nonpositive weight '+i+' '+wl);slopemax=Math.max(slopemax,sl);slopeMin=Math.min(slopeMin,sl);weights.push([st[0].y,wl]);if(k===0&&i%15===0&&st[0].y<.09)row.push([st[0].y,wl]);wr=wl;high=st[0];maxR=Math.max(maxR,...st.map(s=>s.maxR));}\n weights.reverse();return {weights,k:profileData.k,iLeft:i0,iRight:i2,window:row,largest:maxR,interval:[nodes[i0].y,nodes[i2].y],slopemax,slopeMin};":"const i0=nodes.findLastIndex(n=>n.y<.035),i2=nodes.findLastIndex(n=>n.y<1.49),sub=3;\nconst final=state(i2-1,1),weights=[[final.y,Wend]],window=[];let Z=final.a*Wend,high=final,largest=0;\nfor(let i=i2-1;i>=i0;i--)for(let k=sub-1;k>=0;k--){const low=state(i,k/sub),dt=high.y-low.y,b=(high.v/high.a+low.v/low.a)/2;let next=-Infinity;\nfor(let j=0;j<low.l.length;j++){const l=(high.l[j]+low.l[j])/2,d=(high.ly[j]+low.ly[j])/2+b,den=l-dt*d/2;\n if(den<=0)throw Error(\"Invalid weight evolution\");next=Math.max(next,((l+dt*d/2)*Z+dt*(2.5*Math.max(Math.abs(low.r[j]),Math.abs(high.r[j]))+forcing))/den);}\nZ=next;weights.push([low.y,Z/low.a]);largest=Math.max(largest,low.maxR);\nif(low.y<.085&&k===0&&i%15===0)window.push([low.y,Z/low.a,low.maxR]);high=low;}\nweights.reverse();const used=nodes.slice(i0,i2+1).map(n=>{let m=n.u.length;while(m>1&&n.u[m-1]===0&&n.uy[m-1]===0&&n.uyy[m-1]===0)m--;return {y:n.y,u:n.u.slice(0,m),uy:n.uy.slice(0,m),uyy:n.uyy.slice(0,m),mean:n.mean,mean_y:n.mean_y};});\nconst out={nodes:used,weights,k:profileData.k,amplitude:profileData.amp,iLeft:i0,iRight:i2};\n;return {weights:out.weights,k:out.k,iLeft:i0,iRight:i2,window,largest,interval:[nodes[i0].y,nodes[i2].y]};";
 return Function("par","profileData","field","nodes","process","det","Wend","forcing",code+last)(
  par,info,{amp:info.amp},nodes,{env:{FLOAT_ANGLES:"1024"}},{end:.000065,floor:1.3e-6,sub:5},.000055,3e-7);
}
if(stage==="root"){
 const field=solver("root")(input,288,540,57,0,6,.34,.035,289);
 const {root,means}=jets(field),signed=signedFields(root,field.amp);
 console.log("root",root.length,field.V[2]/2-.00308051,
   writeTrial(path.join(out,"root.json.gz"),{root,means,signed,amplitude:field.amp}));
}else{
 const field=solver("inner")(input,208,650,55,0,6,.38,.035,209);
 const {inner}=jets(field),k=(field.sim.sam.at(-1).d0+field.eV[0]+field.eV[1])*Math.sqrt(40),info={k,amp:field.amp};
 const old=weights(inner,info,false),next=weights(inner,info,true);
 old.weights=old.weights.map(([y,w])=>[y,1.15*w]);
 const nodes=inner.slice(next.iLeft,next.iRight+1).map(n=>{let m=n.u.length;
  while(m>1&&n.u[m-1]===0&&n.uy[m-1]===0&&n.uyy[m-1]===0)m--;
  return {...n,u:n.u.slice(0,m),uy:n.uy.slice(0,m),uyy:n.uyy.slice(0,m)};});
 console.log("inner",nodes.length,next.weights.length,
   writeTrial(path.join(out,"inner.json.gz"),{nodes,weights:next.weights,oldWeights:old.weights,k,amplitude:field.amp}));
}

