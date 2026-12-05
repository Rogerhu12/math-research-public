// Direct interval validation on the root-adjacent Hamilton--Jacobi collar.
const fs = require("node:fs"), vm=require("node:vm"), crypto=require("node:crypto");
const here=__dirname;
const pinned=fs.readFileSync(here+"/validate.cjs","utf8");
const digest=bytes=>crypto.createHash("sha256").update(bytes).digest("hex");
if(digest(pinned)!=="86b25e04dfc4ce0017eb329df982b905048215da91728ac9b6ff08c85c4e5914")throw Error("Expected the R403 verifier");
const section=pinned.substring(pinned.indexOf("const {S,interval"),pinned.indexOf("const raw=fs.readFileSync"));
const metricSource=fs.readFileSync(here+"/../../results/R395-positive-cap-budget.mjs","utf8");
const source399=fs.readFileSync(here+"/../../results/R399-physical-mixed-disk-check.mjs","utf8");
const gitBlob=s=>crypto.createHash("sha1").update("blob "+Buffer.byteLength(s)+"\0").update(s).digest("hex");
if(gitBlob(metricSource)!=="0edd08b166f11c1ee3f9fd46330f34ccd1aa4d5f"||gitBlob(source399)!=="95935cca7d4efc0bc2bb9e63795252d2693b2367")throw Error("Unexpected metric or input");
const decimals=Function(source399.slice(source399.indexOf("const decimals="),source399.indexOf("function checkInput("))+"return decimals")();
const pdec=s=>{let [m,e="0"]=s.split("e"),[l,r=""]=m.split("."),shift=Number(e)-r.length,n=BigInt(l+r);return shift<0?rational(n,10n**BigInt(-shift)):rational(n*10n**BigInt(shift),1)};
const lib=Function("vm","metricSource",section+"return {S,interval,rational,range,sub,add,mul,div,square,neg,absMax,rootMetric,profile,floorK,unit,oneBit,fi,shortjet,jet,di,shifted,buildTrig,buildTable,metricLocal,onSegment,section,pack,prod,minus,avg,boundPoly,angular};")(vm,metricSource);
const {S,interval,rational,range,sub,add,mul,div,square,neg,absMax,rootMetric,profile,floorK,unit,oneBit,fi,shortjet,jet,di,shifted,buildTrig,buildTable,metricLocal,onSegment,avg}=lib;
const rootBytes=fs.readFileSync(process.argv[2]);
if(digest(rootBytes)!=="35709a7df95843338835daf7d0d955d3fa29eb726b8887f0393cc73c371296bc")throw Error("Expected the selected root trial");
const data=JSON.parse(rootBytes);
const atrue=rootMetric(sub(rational(2,3),rational('993993685275221','10000000000000000000')))[0];
const qtrue=Array.from({length:97},(_,i)=>i>0&&i<=48?div(mul(square(atrue),pdec(decimals[i-1])),2*i):interval(0));
const eFloat=(a,b)=>2e-13*(1+Math.max(Math.abs(a),Math.abs(b)));
const fbox=(a,b)=>[a-eFloat(a,b),b+eFloat(a,b)];
const ibox=z=>fbox(Number(z[0])/Number(S),Number(z[1])/Number(S));
const af=(x,y)=>fbox(x[0]+y[0],x[1]+y[1]),sf=(x,y)=>fbox(x[0]-y[1],x[1]-y[0]);
const mf=(x,y)=>{const z=[x[0]*y[0],x[1]*y[0],x[0]*y[1],x[1]*y[1]];return fbox(Math.min(...z),Math.max(...z));};
const pf=(x,y)=>{if(!(y[0]>0))throw Error("positive denominator");return mf(x,fbox(1/y[1],1/y[0]));};
const sq=x=>fbox(x[0]*x[1]<=0?0:Math.min(x[0]**2,x[1]**2),Math.max(x[0]**2,x[1]**2));
const cf=x=>fbox(x,x),times=(v,x)=>mf(cf(v),x),abs=x=>Math.max(-x[0],x[1]);
const hi=x=>x+5e-12*(1+Math.abs(x)),lo=x=>x-5e-12*(1+Math.abs(x));
function scalarPoly(p){let z=0;for(let j=1;j<p.r.length;j++)z+=p.r[j].reduce((s,x)=>s+Math.abs(Number(x)/Number(unit)),0);
 const c=Number(p.r[0][0])/Number(unit),e=hi(p.err+z);return fbox(c-e,c+e);}
const trig=buildTrig(1024),N=trig.N,rad=3.141592653589794/(4*N);
const ctab=Array.from({length:N+1},(_,k)=>Float64Array.from({length:97},(_,j)=>trig.co[(j*k)%(2*N)]));
const stab=Array.from({length:N+1},(_,k)=>Float64Array.from({length:97},(_,j)=>trig.si[(j*k)%(2*N)]));
function rootCubics(i){
 const left=data.root[i],right=data.root[i+1],y0=fi(left.s.y),h=sub(fi(right.s.y),y0);
 const get=(c,d)=>left[c].map((v,j)=>shortjet(c==="q"&&i===0?qtrue[j]:fi(v),fi(right[c][j]),fi(left[d][j]),fi(right[d][j]),h));
 const P=get("P","Py"),Q=get("q","qy"),rm=data.rootMean,mean=shortjet(fi(rm[i].mean),fi(rm[i+1].mean),fi(rm[i].mean_y),fi(rm[i+1].mean_y),h);
 return {y0,h,P,Q,Py:P.map(p=>di(p,h)),Qy:Q.map(p=>di(p,h)),mean};
}
function restrict(co,center,half){const r=shifted(co,center,half),mid=ibox(r[0]);let e=0;for(let k=1;k<r.length;k++)e+=Number(absMax(r[k]))/Number(S);return fbox(lo(mid[0]-e*(1+1e-12)),hi(mid[1]+e*(1+1e-12)));}
function angField(coeff,der){const c=[],m=coeff.length-1,sign=(der%4<2?1:-1)*(der%2?-1:1);
 let er=0,norm=0,second=0;
 for(let j=0;j<=m;j++){const n=2*j,w=n**der,mid=(coeff[j][0]+coeff[j][1])/2;
 c[j]=sign*w*mid;er+=w*Math.max(mid-coeff[j][0],coeff[j][1]-mid);norm+=w*abs(coeff[j]);second+=n*n*w*abs(coeff[j]);}
 const fix=hi(er*(1+1e-11)+.5*rad**2*second*(1+1e-11)+1e-10*(1+norm*(1+2*m*rad)));
 const out=new Array(N+1),odd=der%2;
 for(let k=0;k<=N;k++){const zz=odd?stab[k]:ctab[k],zd=odd?ctab[k]:stab[k];let v=c[0]*zz[0],vd=0;
 for(let j=1;j<=m;j++){v+=c[j]*zz[j];vd+=2*j*c[j]*zd[j];}
 const e=hi(fix+rad*Math.abs(vd));out[k]=fbox(v-e,v+e);}
 return out;
}
function coeffView(q,y0,y1){const center=div(sub(div(add(y0,y1),2),q.y0),q.h),half=div(sub(y1,y0),mul(2,q.h));return z=>restrict(z,center,half);}
function fixedState(){return {e0:.0022000001,e1:.3200000001,dl:0,dh:0,globalMin:Infinity};}
function walkCell(model,y0,y1,mt,states){
 const a=scalarPoly(mt.a),ap=scalarPoly(mt.v),K=scalarPoly(mt.K),a2=sq(a),b=pf(ap,a);
 const view=coeffView(model,y0,y1),P=model.P.map(view),Py=model.Py.map(view),Q=model.Q.map(view),Qy=model.Qy.map(view);
 Qy[0]=mf(a,view(model.mean));
 const fields=[[P,0],[P,1],[P,2],[Py,0],[Q,1],[Q,2],[Q,3],[Qy,1],[Qy,2],[Qy,0]].map(([x,d])=>angField(x,d));
 const dt=ibox(sub(y1,y0))[1],r=sf(cf(.085),times(.62,ibox(range(y0,y1))));
 for(let g=0;g<2;g++){const sg=g?1:-1,st=states[g],e0=hi(st.e0+.8*dt),e1=hi(st.e1+18*dt);
 let r0=0,r1=0,l0=0,l1=0,l10=0,lf=0,dmin=Infinity,dmax=-Infinity,Fmin=Infinity;
 for(let i=0;i<=N;i++){const [P0,pt,ptt,py,p,w,wt,pdy,wdy,qy]=fields.map(f=>f[i]);
 const den=af(P0,times(sg,r)),pp2=sq(den),pp3=mf(pp2,den);
 const n=af(mf(a2,K),pf(sq(p),a2)),f=pf(n,den),gf=af(pf(times(2,sq(pt)),pp3),times(-1,pf(ptt,pp2)));
 const fp=pf(times(2,p),mf(a2,den)),ft=times(-1,pf(mf(n,pt),pp2));
 const ftp=times(-1,pf(times(2,mf(p,pt)),mf(a2,pp2))),fpp=pf(cf(2),mf(a2,den));
 const R0=sf(sf(pdy,ft),mf(fp,w)),R1=sf(sf(sf(sf(wdy,mf(fp,wt)),mf(n,gf)),times(2,mf(ftp,w))),mf(fpp,sq(w)));
 const t=hi(abs(p)+e0),fc=hi(2*t/(a2[0]*den[0])),fd=hi(2*t*abs(pt)/(a2[0]*pp2[0]));
 r0=Math.max(r0,abs(R0));r1=Math.max(r1,abs(R1));
 l0=Math.max(l0,hi(fd+fpp[1]*abs(w)));l1=Math.max(l1,hi(2*fd+fpp[1]*(2*abs(w)+e1)));
 l10=Math.max(l10,hi(2*t*abs(gf)/a2[0]+4*abs(mf(pt,w))/(a2[0]*pp2[0])+fpp[1]*abs(wt)));lf=Math.max(fc,lf);
 const h=sf(sf(sf(py,cf(sg*.62)),pf(w,a2)),mf(b,f)),signed=g?-h[1]:h[0];
 Fmin=Math.min(Fmin,lo(signed-e1/a2[0]-abs(b)*fc*e0));
 const dif=sf(f,qy);dmin=Math.min(dmin,lo(dif[0]-fc*e0));dmax=Math.max(dmax,hi(dif[1]+fc*e0));}
 const de0=hi(r0+l0*e0),de1=hi(r1+l1*e1+l10*e0);
 if(!(de0<.8&&de1<18&&Fmin>0))throw Error(JSON.stringify({g,at:ibox(y0),r0,r1,l0,l1,l10,lf,e0,e1,de0,de1,Fmin}));
 const width=ibox(sub(y1,y0));st.e0=hi(st.e0+dt*de0);st.e1=hi(st.e1+dt*de1);
 st.dl=lo(st.dl+mf(width,cf(dmin))[0]);st.dh=hi(st.dh+mf(width,cf(dmax))[1]);st.globalMin=Math.min(st.globalMin,Fmin);
 }
}
const stats=[fixedState(),fixedState()],tab=buildTable();
const middle=rational(1,50),end=rational(2,25),per=32;
let saved=[],cells=0;
for(let i=0;i<data.root.length-1;i++){
 const q=rootCubics(i),a=fi(data.root[i].s.y),b=fi(data.root[i+1].s.y),dy=sub(b,a);
 for(let n=0;n<per;n++){
 const y=n===0?a:add(a,mul(dy,rational(n,per)));if(y[0]>=end[0])break;
 const u=n===per-1?b:add(a,mul(dy,rational(n+1,per)));const cuts=[y];if(y[1]<middle[0]&&middle[1]<u[0])cuts.push(middle);
 cuts.push(u[0]>=end[0]?end:u);
 for(let k=0;k<cuts.length-1;k++){const l=cuts[k],h=cuts[k+1];walkCell(q,l,h,metricLocal(tab,l,h),stats);cells++;
 if(h===middle||h===end){saved.push([Number(h[0])/Number(S),stats.map(s=>({...s}))]);console.log("HJ",JSON.stringify(saved.at(-1)));}
 } }
 if(b[0]>=end[0])break;
}
if(cells!==307||saved.length!==2||saved[0][0]!==.02||saved[1][0]!==.08)throw Error("Incomplete collar");
if(!(stats[0].globalMin>.11101&&stats[1].globalMin>.16329))throw Error("Signed enclosure");
console.log("cells",cells);

function closeComparisons(strictBytes){
 const sha=crypto.createHash("sha256").update(strictBytes).digest("hex");
 if(sha!=="7ea2f27e7605b028157959ae4af681cb9d3bd441ca9d82204880fe4f673c6ccf")throw Error("Wrong R403 interior");
 const strict=JSON.parse(strictBytes),sn=strict.nodes,rn=data.root,rm=data.rootMean,w=strict.weights;
 const index=(a,y,get)=>{let i=0;while(i+1<a.length-1&&get(a[i+1])<=y)i++;return i;};
 const first=.02,last=.08, fixed=x=>x===first?middle:x===last?end:fi(x);
 const b0=fi(sn[0].y),ac=scalarPoly(metricLocal(tab,b0,b0).a),ratio=div(square(atrue),square(range(fi(ac[0]),fi(ac[1]))));
 const adjust=Array.from({length:96},(_,j)=>j<48?div(mul(ratio,pdec(decimals[j])),2*j+2):interval(0));
 const lines=[first,last].map(y=>{const p=fixed(y),i=index(sn,y,x=>x.y),q=index(rn,y,x=>x.s.y);
 const ins=lib.section(onSegment(sn[i],sn[i+1],i===0?adjust:null),p,p),mt=metricLocal(tab,p,p),rc=rootCubics(q),t=div(sub(p,rc.y0),rc.h);
 const outer=lib.angular(rc.Q.slice(1).map(co=>shifted(co,t,interval(0))),"cos");
 const gap=lib.minus(outer,lib.prod(lib.prod(mt.a,mt.a),ins.U));
 return [lib.boundPoly(gap,1,trig),-lib.boundPoly(gap,-1,trig)];});
 const knots=new Set([first,last]);for(const vec of [sn.map(x=>x.y),rm.map(x=>x.y),w.map(x=>x[0])])for(const y of vec)if(y>first&&y<last)knots.add(y);
 const ordered=Array.from(knots).sort((x,y)=>x-y);let mean=interval(0),gain=interval(0);
 for(let j=1;j<ordered.length;j++){const y0=ordered[j-1],y1=ordered[j],mid=(y0+y1)/2,l=fixed(y0),r=fixed(y1),yc=div(add(l,r),2),h=div(sub(r,l),2);
 const scalar=(arr)=>{const i=index(arr,mid,x=>x.y),u=arr[i],v=arr[i+1],dy=sub(fi(v.y),fi(u.y)),co=shortjet(fi(u.mean),fi(v.mean),fi(u.mean_y),fi(v.mean_y),dy);
 return lib.pack(shifted(co,div(sub(yc,fi(u.y)),dy),div(h,dy)).map(x=>[x]),0);};
 const mt=metricLocal(tab,l,r),dmean=lib.minus(scalar(rm),scalar(sn)),iw=index(w,mid,q=>q[0]),u=w[iw],v=w[iw+1],
 sl=div(sub(fi(v[1]),fi(u[1])),sub(fi(v[0]),fi(u[0]))),wp=lib.pack([[add(fi(u[1]),mul(sl,sub(yc,fi(u[0]))))],[mul(sl,h)]],0);
 mean=add(mean,mul(sub(r,l),avg(lib.prod(mt.a,dmean))));gain=add(gain,mul(sub(r,l),avg(lib.prod(mt.a,wp))));
 }
 const sm=ibox(mean),sw=ibox(gain),init=saved[0][1],endst=saved[1][1],osc=.000040000001;
 const surplus=[lo(endst[0].dl+lines[1][0]-init[0].dh-lines[0][1]+sm[0]-sw[1]-osc),
 lo(-endst[1].dh-lines[1][1]+init[1].dl+lines[0][0]-sm[1]-sw[1]-osc)];
 console.log("overlaps",JSON.stringify({lines,sm,sw,surplus}));
 if(!(surplus[0]>.00048294&&surplus[1]>.00036077))throw Error("Angular comparisons do not cross");
}
closeComparisons(fs.readFileSync(process.argv[3]));
