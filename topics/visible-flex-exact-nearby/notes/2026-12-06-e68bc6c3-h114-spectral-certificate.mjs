/* New R460 h4=-57/80000 spectral observations.
   The old R454 observer is used as an algorithm, never as numerical evidence for this metric.
   models FILE [step-budget]: resumable exact trajectory needed only by these new observations.
   observe FILE TAG FIRST LAST OUT: new full, half or w=2*full-4*half radial band.
*/
import {readFileSync,writeFileSync,renameSync} from "node:fs";
import {createHash} from "node:crypto";
const dir="./2026-12-06-e68bc6c3-";
function pinned(name,hash){
 const x=readFileSync(new URL(dir+name,import.meta.url));
 if(createHash("sha256").update(x).digest("hex")!==hash)throw Error("source digest "+name);
 return x.toString("utf8");
}
function save(path,x){const s=JSON.stringify(x);writeFileSync(path+".tmp",s);renameSync(path+".tmp",path);}
const old=pinned("amplitude-exact-annulus.mjs","6f579cca5e2827d5b7331e1827ea3c7e62d120178d59ff07332cd498cfeeeaac");
const polar=pinned("scale86-polar-core.mjs","fbe93b362a47af9f9c08b4d8fd46fbe889cdc384ddca1b482b8cb551d8f372a9");
const arithmetic=old.slice(0,old.indexOf("function field("))+old.slice(old.indexOf("const decimalPi="),old.indexOf("function yaw("));
const field=polar.slice(polar.indexOf("\nconst sq="),polar.indexOf("const signs="));
const prefix=arithmetic.replace("(S>>154n)","(abs(mid)<S/100n?4n:(S>>154n))")+field;
const modelCode=String.raw`function modelPart(saved,count){
 let y=saved?saved.y.map(q=>q.map(BigInt)):[f0,sub(div(b0,f0),rat(4)),a0,e0],ms=[],i=saved?saved.i:1024;
 function exportI(x){let a=show(x);return [a[0]-6e-16*(1e-100+Math.abs(a[0])),a[1]+6e-16*(1e-100+Math.abs(a[1]))]}
 for(let n=0;n<count&&i>10;n++,i--){
  let t=rat(i,1024),step=rat(-1,1024),rt=hull(t,rat(i-1,1024)),start=y,box;
  [y,box]=advance(rt,t,step,y,i>800?26:20);
  const lo=series(t,start,6),hi=series(rt,box,7);
  ms.push(lo.map((row,j)=>[...row,hi[j][7]].map(exportI)));
 }return {i,y:y.map(q=>q.map(String)),ms};
}`;
const tightenCode=String.raw`function improve(saved,first,last){const dv=new DataView(new ArrayBuffer(8));
 function unit(x){dv.setFloat64(0,x);const b=dv.getBigUint64(0),neg=(b>>63n)!==0n,exp=Number(b>>52n&2047n),frac=b&((1n<<52n)-1n),sig=(neg?-1n:1n)*(exp?((1n<<52n)+frac):frac),d=(exp?exp-1023:-1022)-52+224;if(d>=0)return I(sig<<BigInt(d));return I(fl(sig,1n<<BigInt(-d)),ce(sig,1n<<BigInt(-d)));}
 const from=q=>I(unit(q[0])[0],unit(q[1])[1]);function to(q){const a=show(q);return [a[0]-6e-16*(1e-100+Math.abs(a[0])),a[1]+6e-16*(1e-100+Math.abs(a[1]))]}
 let ms=[],duration=hull(zero,rat(-1,1024));for(let j=first;j<last;j++){const iy=saved[j].map(q=>q.map(from)),start=iy.map(q=>q[0]),box=iy.map(q=>{let z=q.at(-1);for(let k=q.length-2;k>=0;k--)z=add(q[k],mul(duration,z));return z});
 const t=rat(1024-j,1024),rt=hull(t,rat(1023-j,1024)),low=series(t,start,15),hi=series(rt,box,16);ms.push(low.map((q,k)=>[...q,hi[k][16]].map(to)));}
 return ms;
}return improve;`;

function observer(models,cf,nums,den=80000,forW=false){
// Real-centered disks enclose both real arithmetic and the complex-radius continuation.
const E=Number.EPSILON/2, up=x=>x+8*E*(Math.abs(x)+1e-80),b=(x,r=0)=>[x,r],mag=x=>up(Math.abs(x[0])+x[1]),lo=x=>x[0]-x[1]-8*E*(Math.abs(x[0])+x[1]+1e-80),mk=(x,r)=>[x,up(r+4*E*(Math.abs(x)+r)+1e-80)];
const ad=(x,y)=>mk(x[0]+y[0],x[1]+y[1]),su=(x,y)=>mk(x[0]-y[0],x[1]+y[1]),mu=(x,y)=>mk(x[0]*y[0],Math.abs(x[0])*y[1]+Math.abs(y[0])*x[1]+x[1]*y[1]),sc=(x,n)=>mu(x,b(n));
const di=(x,y)=>{let d=lo([Math.abs(y[0]),y[1]]);if(d<=0)throw Error("zero");return mu(x,mk(1/y[0],y[1]/(Math.abs(y[0])*d)))};
const rt=x=>{let q=Math.sqrt(x[0]);if(!(lo(x)>0)) throw Error("sqrt");return mk(q,(x[1]+mag(su(mu(b(q),b(q)),b(x[0]))))/q)};
const rm=1/8192,A=38,D=96,one=b(1),z=b(0),N=nums;
function geo(i,r){
 let y=[];if(i<0){let t=mu(r,r),p=mk(.0118994354,.0000002425),V=mk(.60201,.000401),H=mk(.98582642,.000016631),J=mk(0,.611);y=[p,mu(t,V),H,ad(one,mu(t,ad(mu(H,H),mu(t,J))))]}
 else{let dx=su(r,b(1-i/1024));y=models[i].map(arr=>{let q=z;for(let k=arr.length-1;k>=0;k--){const m=(arr[k][0]+arr[k][1])/2;q=ad(mk(m,Math.max(m-arr[k][0],arr[k][1]-m)),mu(q,dx))}return q})}
 const [p,v,H,ee]=y,t=mu(r,r),rp=mu(t,p),F=mu(r,rp),h=mu(r,H),d=ad(b(3),v),k=ad(b(4),v),inv=di(one,ee),w=su(mu(k,inv),b(16)),w2=mu(w,w),Q=mu(F,F);
 const G=su(mu(w2,su(one,sc(Q,16))),sc(mu(mu(h,h),mu(inv,su(b(16),inv))),16)),f=di(sc(mu(d,d),16),G),hi=mu(H,inv),g=mu(f,su(mu(hi,hi),mu(mu(t,t),mu(mu(p,p),w2))));
 const vx=di(mu(d,ad(mu(inv,su(mu(v,ad(b(8),v)),sc(su(ee,one),16))),sc(mu(t,g),16))),sc(w,-1)),L=su(mu(f,su(inv,sc(Q,256))),one),gam=mu(r,g),fr=mu(F,k);
 return {ee,dLC:mu(mu(H,su(L,mu(t,g))),inv),g:gam,K:mu(g,inv),l0:mu(su(mu(H,ad(one,L)),mu(gam,h)),inv),l1:mu(su(mu(rp,ad(mu(ad(b(3),v),ad(b(4),v)),vx)),mu(gam,fr)),inv),c0:mu(H,inv),c1:su(di(fr,mu(r,ee)),sc(rp,16)),m1:di(sc(su(fr,F),-4),r),zr0:h,zr1:fr,t1:sc(F,-4)};
}
const split=134217729;
// High-accuracy Chebyshev coefficients and point evaluation use fixed-point intervals.
const PS=1n<<180n,Qn=(aa,bb)=>{let q=aa/bb,r=aa%bb;return r&&((r>0n)!=(bb>0n))?q-1n:q},ceil=(aa,bb)=>-Qn(-aa,bb),pp=Number(PS),vv=new DataView(new ArrayBuffer(8));
function fab(x){vv.setFloat64(0,x);const u=vv.getBigUint64(0),neg=(u>>63n)!==0n,e=Number((u>>52n)&2047n),frac=u&((1n<<52n)-1n);if(!e&&!frac)return [0n,0n];const sig=(neg?-1n:1n)*(e?((1n<<52n)+frac):frac),shift=(e?e-1023:-1022)-52+180;if(shift>=0)return [sig<<BigInt(shift),sig<<BigInt(shift)];const den=1n<<BigInt(-shift);return[Qn(sig,den),ceil(sig,den)]}
const br=(a,n=1n)=>[Qn(a*PS,n),ceil(a*PS,n)],ba=(x,y)=>[x[0]+y[0],x[1]+y[1]],bb=(x,y)=>[x[0]-y[1],x[1]-y[0]],bk=(x,n)=>[x[0]*n,x[1]*n],bq=(x,n,d)=>[Qn(x[0]*n,d),ceil(x[1]*n,d)];
function bm(x,y){let v=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]],a=v[0],b=v[0];for(let t of v){if(t<a)a=t;if(t>b)b=t}return [Qn(a,PS),ceil(b,PS)]}
function pack(x){const mm=(x[0]+x[1])>>1n,h=Number(mm)/pp,a=fab(h),l=Number(mm-a[0])/pp,q=bb(bb(x,a),fab(l));return [h,l,up(Math.max(Math.abs(Number(q[0])/pp),Math.abs(Number(q[1])/pp)))]}
function coeff(j,k){const x=cf[j][k];return Array.isArray(x)?bb(bk(fab(x[0]),2n),bk(fab(x[1]),4n)):fab(x)}
const pdd=[],bounds=[];for(let j=0;j<A;j++){let x=Array(D+1),v=br(BigInt(N[j]||0),BigInt(den));for(let k=1;k<=D;k++){x[k]=coeff(j,k-1);v=bb(v,x[k])}x[0]=v;const q=[];for(let o=0;o<=3;o++){q.push(x.map(pack));if(o===3)break;let y=Array(D+1).fill([0n,0n]);for(let k=D;k>=1;k--)y[k-1]=ba(k+1<=D?y[k+1]:[0n,0n],bk(x[k],BigInt(2*k)));y[0]=bq(y[0],1n,2n);x=y.map(z=>bq(z,16384n,8191n));}pdd.push(q);bounds.push(q.map(row=>up(row.reduce((s,x)=>s+Math.abs(x[0])+Math.abs(x[1])+x[2],0)*(1+2048*E))))}
function tdd(c){const x=bq(bb(bk(fab(c),2n),br(8193n,8192n)),8192n,8191n),v=[br(1n),x];for(let k=2;k<=D;k++){let h=k>>1;v[k]=k%2?bb(bk(bm(v[h],v[h+1]),2n),x):bb(bk(bm(v[h],v[h]),2n),br(1n));}return v.map(pack)}
function ddot(a,t){let hi=0,ld=0,sq=0,unc=0;for(let k=0;k<=D;k++){const x=a[k],y=t[k],u=x[0],v=y[0],p=u*v,w=hi+p,z=w-hi,es=(hi-(w-z))+(p-z),ax=split*u,bx=ax-(ax-u),ay=split*v,by=ay-(ay-v),ep=((bx*by-p)+bx*(v-by)+(u-bx)*by)+(u-bx)*(v-by);
 ld+=es+ep+u*y[1]+x[1]*v+x[1]*y[1];hi=w;sq+=Math.abs(p)+Math.abs(u*y[1])+Math.abs(x[1]*v)+Math.abs(x[1]*y[1]);unc+=(Math.abs(u)+Math.abs(x[1]))*y[2]+(Math.abs(v)+Math.abs(y[1])+y[2])*x[2];}
 return mk(hi+ld,up(unc*(1+2048*E)+2e5*E*E*sq));}
function raw(r){const mid=Math.min(1,Math.max(rm,r[0])),dr=up(r[1]+Math.abs(mid-r[0])),T=tdd(mid);return pdd.map((a,j)=>a.slice(0,3).map((row,o)=>{let v=ddot(row,T);return [v[0],up(v[1]+up(dr*bounds[j][o+1]))]}))}

function intsqrt(n){if(n<=0n)return 0n;let x=1n<<BigInt((n.toString(2).length+1)>>1);for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y}}
function bsqrt(a){if(a[0]<=0n)throw Error("fixed sqrt");return [intsqrt(a[0]*PS),intsqrt(a[1]*PS)+1n]}
const bigCos=[];let cc=br(0n);for(let i=0;i<4;i++)cc=bsqrt(bq(ba(br(1n),cc),1n,2n));let ss=bsqrt(bb(br(1n),bm(cc,cc))),xx=br(1n),yy=br(0n);
for(let k=0;k<=32;k++){bigCos.push(xx);let nu=ba(bm(yy,cc),bm(xx,ss));xx=bb(bm(xx,cc),bm(yy,ss));yy=nu}bigCos[0]=br(1n);bigCos[16]=br(0n);bigCos[32]=br(-1n);
function realNode(mid,h,k){const p=pack(ba(fab(mid),bm(fab(h),bigCos[k])));return [p[0],up(Math.abs(p[1])+p[2])]}
const inner=raw(b(rm))[0][0];
function trial(r,cut){const p=raw(r);if(!cut)return p;const x=di(su(r,b(rm)),b(rm)),om=su(one,x),qq=mu(mu(x,mu(x,x)),ad(su(b(10),sc(x,15)),sc(mu(x,x),6))),d1=sc(mu(mu(x,x),mu(om,om)),30/rm),d2=sc(mu(mu(x,om),su(one,sc(x,2))),60/rm**2);
 for(let j=0;j<A;j++){let c=j===0?inner:z,[a,v,dd]=p[j],e=su(a,c);p[j]=[ad(c,mu(qq,e)),ad(mu(d1,e),mu(qq,v)),ad(ad(mu(d2,e),sc(mu(d1,v),2)),mu(qq,dd))]}return p}
// Accumulate signed angular coefficients, then add independent interval and rounding errors.
function res(r,f,p){let inv=di(one,f.ee),ri=di(one,r),r2=mu(ri,ri),mb=mu(f.m1,inv),gu=mu(f.K,mu(f.zr0,inv)),gu1=mu(f.K,mu(f.zr1,inv)),gv1=mu(f.K,f.t1),hess=0,grad=0;let U=[],V=[],L=[],C=[],M=[],LW=[],uw=[],mw=[],kw=[];
 for(let j=0;j<A;j++){let m=4*j,[v,d,dd]=p[j],u=d,vv=sc(mu(v,ri),-m),l=mu(su(dd,mu(f.g,d)),inv),c=su(mu(d,mu(ri,inv)),sc(mu(v,r2),m*m)),a=sc(mu(su(d,mu(v,ri)),ri),-m);U.push(u);V.push(vv);L.push(l);C.push(c);M.push(a);LW.push(ad(l,c));uw.push(mu(f.K,mu(inv,u)));mw.push(mu(inv,a));kw.push(mu(f.K,vv));hess+=Math.max(mag(l)+mag(a),mag(c)+mag(a));grad+=mag(u)+mag(vv)}
 let rows=Array(2*A+1).fill(0);for(let j=0;j<A;j++){rows[j]+=f.c0[0]*LW[j][0]+f.dLC[0]*C[j][0]+2*gu[0]*U[j][0];let c=.5*(f.c1[0]*L[j][0]+f.l1[0]*C[j][0])+gu1[0]*U[j][0],a=-mb[0]*M[j][0]+gv1[0]*V[j][0];rows[Math.abs(j-1)]+=c+a;rows[j+1]+=c-a;
 for(let k=0;k<A;k++){c=.5*(L[j][0]*C[k][0]+uw[j][0]*U[k][0]);a=.5*(-mw[j][0]*M[k][0]+kw[j][0]*V[k][0]);rows[Math.abs(j-k)]+=c+a;rows[j+k]+=c-a}}
 const norm=x=>[x.reduce((s,v)=>s+Math.abs(v[0]),0)*(1+256*E),x.reduce((s,v)=>s+v[1],0)*(1+256*E)],nb=x=>[Math.abs(x[0]),x[1]],nl=norm(L),nc=norm(C),nm=norm(M),nu=norm(U),nv=norm(V);let er=0,sabs=0;
 const add=(a,b,k)=>{er+=k*(a[1]*b[0]+a[0]*b[1]+a[1]*b[1]);sabs+=k*(a[0]+a[1])*(b[0]+b[1])};
 for(const [a,b,k] of [[nb(f.c0),norm(LW),1],[nb(f.dLC),nc,1],[nb(gu),nu,2],[nb(f.c1),nl,1],[nb(f.l1),nc,1],[nb(gu1),nu,2],[nb(mb),nm,2],[nb(gv1),nv,2],[nl,nc,1],[norm(uw),nu,1],[norm(mw),nm,1],[norm(kw),nv,1]])add(a,b,k);
 return {er:up((rows.reduce((s,x)=>s+Math.abs(x),0)+er)*(1+1024*E)+1e-13*sabs),rad:er,mid:rows.reduce((s,x)=>s+Math.abs(x),0),sabs,c:up(nc[0]+nc[1]),h:up(hess*(1+256*E)),g:up(grad*(1+256*E))};}
// Circle bound for the residual and the trial Hessian and scaled-gradient observations.
function complexM(i,mid,R,cut){const r=mk(mid,R),f=geo(i,r),rr=1/lo(r),inv=mag(di(one,f.ee)),x=ad(one,di(b(2*R),b(1-rm))),rho=mag(ad(x,rt(su(mu(x,x),one)))),pow=[1];for(let k=1;k<=D;k++)pow.push(up(pow[k-1]*rho));const v=raw(b(mid));let a0=0,a1=0,a2=0,m1=0,m2=0,dm=0;
 let qq=one,d1=z,d2=z;if(cut){let t=di(su(r,b(rm)),b(rm)),om=su(one,t);qq=mu(mu(t,mu(t,t)),ad(su(b(10),sc(t,15)),sc(mu(t,t),6)));d1=sc(mu(mu(t,t),mu(om,om)),30/rm);d2=sc(mu(mu(t,om),su(one,sc(t,2))),60/rm**2)}
 for(let j=0;j<A;j++){const p=pdd[j][3];let d3=0;for(let k=0;k<=D;k++)d3+=(Math.abs(p[k][0])+Math.abs(p[k][1])+p[k][2])*pow[k];d3*=1+2048*E;
 let x0=mag(cut&&j===0?su(v[j][0],inner):v[j][0]),b1=mag(v[j][1]),b2=mag(v[j][2]);let a=x0+R*(b1+R*(b2/2+R*d3/6)),c=b1+R*(b2+R*d3/2),dd=b2+R*d3;
 if(cut){const aa=a,cc=c;a=mag(qq)*aa+(j?0:mag(inner));c=mag(d1)*aa+mag(qq)*cc;dd=mag(d2)*aa+2*mag(d1)*cc+mag(qq)*dd;}
 a0+=a;a1+=c;a2+=dd;m1+=4*j*a;m2+=16*j*j*a;dm+=4*j*c}
 const u=a1,vv=m1*rr,l=(a2+mag(f.g)*a1)*inv,c=a1*rr*inv+m2*rr*rr,m=(dm+m1*rr)*rr,k=mag(f.K);
 const bound=(mag(f.c0)+mag(f.c1))*l+(mag(f.l0)+mag(f.l1))*c+2*mag(f.m1)*inv*m+2*k*((mag(f.zr0)+mag(f.zr1))*inv*u+mag(f.t1)*vv)+l*c+m*m*inv+k*(u*u*inv+vv*vv);
 return up((1+bound+l+c+2*m+(u+vv)*rr)*(1+1e-11));}
function band(first,last){let total=0,peak=0,nd=0,minC=1,hhmax=0,grad=0,tn=0,peakpoint=[],by=[];
 for(let i=first;i<last;i++){const gi=i<1014?i:-1,mc=i-1014,top=i<1014?1-i/1024:(80-mc)/8192,step=i<1014?1/1024:rm,cut=mc===78;
 let layer,dcost,rc,hmax,rgrad,nt,sp;
 for(let div=1;div<=1024;div*=2){let ok=true;layer=0;dcost=0;rc=1;hmax=0;rgrad=0;nt=div;sp=[];
  for(let j=0;j<div;j++){const hi=top-j*step/div,h=.5*step/div,mid=hi-h,R=12*h;if(mid<=R){ok=false;break}let M;try{M=complexM(gi,mid,R,cut)}catch{ok=false;break}
   const e=up(4*M*2.4e-23); // 12^(-21)/(1-1/12) < 2.4e-23 by integer multiplication.
   if(e>3e-15){ok=false;break}let node=0,C=0,H=0,g=0;
   for(let k=0;k<=32;k++){let x=realNode(mid,h,k),a=res(x,geo(gi,x),trial(x,cut));node=Math.max(node,a.er);C=Math.max(C,a.c);H=Math.max(H,a.h);g=Math.max(g,up(a.g/lo(x)));}
   const trueGeom=geo(gi,mk(mid,h)),g0=rt(trueGeom.ee),low=lo(su(su(b(lo(trueGeom.c0)),b(mag(trueGeom.c1))),b(up(3*C+e)))),bound=up(3*node+e);if(!(low>.05))throw Error("c "+i);
   dcost=up(dcost+up(bound/low*mag(g0)*2*h));if(bound>layer){layer=bound;sp=[j,node,e]}rc=Math.min(rc,low);hmax=Math.max(hmax,up(3*H+e));rgrad=Math.max(rgrad,up(3*g+e));
  }if(ok)break;if(div===1024)throw Error("no disk "+i)}
 total=up(total+dcost);if(layer>peak){peak=layer;peakpoint=[i,...sp]}minC=Math.min(minC,rc);hhmax=Math.max(hhmax,hmax);grad=Math.max(grad,rgrad);tn+=nt;by.push([i,dcost,layer,rc,hmax,rgrad,nt]);
 }return {first,last,total,peak,peakpoint,minC,hhmax,grad,tn,by};}
function rim(){
 const arr=cf.map((row,j)=>{let d=br(0n);for(let k=1;k<=D;k++)d=ba(d,bk(coeff(j,k-1),BigInt(k*k)));const p=pack(bq(d,16384n,8191n));return [p[0],up(Math.abs(p[1])+p[2])]});
 const u=mag(di(one,rt(di(b(17),b(5)))));let first=forW?0:.41624,second=forW?0:1.66496;for(let j=0;j<A;j++){first=up(first+4*j*mag(arr[j]));second=up(second+16*j*j*mag(arr[j]));}
 return {dr:arr.map(q=>q[0]),roundoff:Math.max(...arr.map(q=>q[1])),first:up(u*first),second:up(u*second)};
}return {band,rim};
}

function inputs(tag){
 const names={full:["h114-spectral-full-trial.json","e350a109175e9b6b17f42bd80d8cd7f1e64c95509a55a2347af1fd598e262960"],
 half:["h114-spectral-half-trial.json","75ae88c4037cc41b99de6cc4568d6a4e8f69e316043ce625b7aba09877a053af"]};
 function one(tag){
  const x=JSON.parse(pinned(...names[tag]));
  if(x.modeCount!==38||x.radialDegree!==96||x.rminNumerator!==1||x.rminDenominator!==8192)throw Error("layout");
  const b=Buffer.from(x.data,"base64");if(b.length!==38*96*8)throw Error("bytes");
  return Array.from({length:38},(_,j)=>Array.from({length:96},(_,k)=>{const z=b.readDoubleLE((j*96+k)*8);if(!Number.isFinite(z))throw Error("nonfinite");return z}));
 }
 if(tag==="w"){const a=one("full"),b=one("half");return {cf:a.map((row,j)=>row.map((x,k)=>[x,b[j][k]])),nums:[0],den:80000,forW:true};}
 if(!names[tag])throw Error("tag");return {cf:one(tag),nums:[0,-57],den:tag==="full"?80000:160000,forW:false};
}
const [mode,path,tag,a,b,out]=process.argv.slice(2);
if(mode==="models"){
 let s;try{s=JSON.parse(readFileSync(path,"utf8"));}catch(e){if(e.code!=="ENOENT")throw e;s={metric:"R460",i:1024,y:null,rough:[],tight:[]};}
 if(s.metric!=="R460")throw Error("metric identity");
 let budget=tag===undefined?1014:Number(tag);
 const part=new Function("saved","count",prefix+modelCode+"return modelPart(saved,count);");
 while(s.i>10&&budget>0){
  const n=Math.min(32,budget),p=part(s.y?s:null,n);s.i=p.i;s.y=p.y;s.rough.push(...p.ms);budget-=p.ms.length;save(path,s);
  console.error(JSON.stringify({stage:"new-metric-models",i:s.i,rough:s.rough.length}));
 }
 if(s.i===10){
  const improve=new Function(prefix+tightenCode)();
  for(let first=s.tight.length;first<s.rough.length;first+=32){const last=Math.min(first+32,s.rough.length);s.tight.push(...improve(s.rough,first,last));save(path,s);console.error(JSON.stringify({stage:"new-metric-refine",done:last}));}
 }
 console.log(JSON.stringify({metric:s.metric,next:s.i,rough:s.rough.length,tight:s.tight.length}));
}else if(mode==="observe"){
 const s=JSON.parse(readFileSync(path,"utf8"));if(s.i!==10||s.tight.length!==1014)throw Error("incomplete metric");
 const x=inputs(tag),o=observer(s.tight,x.cf,x.nums,x.den,x.forW),band=o.band(Number(a),Number(b)),rim=o.rim();
 const report={metric:"R460",tag,band,rim,inputs:tag==="w"?["full","half"]:[tag]};
 save(out,report);const {by,...meta}=band;console.log(JSON.stringify({tag,band:meta,rim}));
}else throw Error("expected models or observe");
