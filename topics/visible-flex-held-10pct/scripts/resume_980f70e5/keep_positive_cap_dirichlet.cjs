/* Fourth-order finite Dirichlet solve for the physical Darboux height on one positive-curvature annulus. */
"use strict";
function weights(count,pos,der){
 const w=[];
 for(let i=0;i<count;i++){let co=[1];
   for(let j=0;j<count;j++)if(i!==j){let u=Array(co.length+1).fill(0);for(let k=0;k<co.length;k++){u[k]+=co[k]*(pos-j)/(i-j);u[k+1]+=co[k]/(i-j);}co=u;}
   w.push(co[der]*(der===2?2:1));
 }return w;
}
function nonuniform(nodes,x,d){const h=nodes[nodes.length-1]-nodes[0];return nodes.map((xi,i)=>{let a=[1];for(let j=0;j<nodes.length;j++)if(j!==i){const b=Array(a.length+1).fill(0);for(let k=0;k<a.length;k++){b[k]+=a[k]*(x-nodes[j])/(xi-nodes[j]);b[k+1]+=a[k]*h/(xi-nodes[j]);}a=b;}return a[d]*(d===2?2:1)/h**d;});}
function dirichlet(raw,geo,inner,outer,options={}){
 const {nr=96,nt=64,maxOuter=64,offset=0}=options,{radial,hex,lattice}=require("./raw100_inward_height.cjs");
 const lat=lattice(nt),R=hex(raw.R_hex),W=hex(raw.W_hex),co=geo.coefficients_hex.map(hex);
 const pi=Math.PI,a=.018,b=outer.r,hr=(b-a)/nr,ht=pi/nt,r=options.radii||Array.from({length:nr+1},(_,j)=>a+hr*j);
 if(options.radii&&(r.length!==nr+1||r[0]!==a||r[nr]!==b||!r.every((v,i)=>Number.isFinite(v)&&(!i||r[i-1]<v))))throw Error("Invalid physical radial grid");
 const metric=r.map(x=>radial(x,R,W,co)),size=(nr+1)*nt,z=new Float64Array(size),pw=new Float64Array(nr+1),row=[];
 const fs=k=>Array.from({length:nt},(_,j)=>Math.cos(k*pi*j/nt));
 const terms=Array.from({length:Math.floor(maxOuter/2)+1},(_,m)=>fs(2*m));
 const wloc=x=>Math.sqrt(radial(x,R,W,co)[0]-1);
 for(let j=0;j<=nr;j++){
   const st=Math.max(0,Math.min(nr-4,j-2)),p=j-st;
   if(options.radii){const nodes=r.slice(st,st+5);row.push([st,nonuniform(nodes,r[j],1),nonuniform(nodes,r[j],2)]);}
   else row.push([st,weights(5,p,1).map(x=>x/hr),weights(5,p,2).map(x=>x/(hr*hr))]);
   if(j)pw[j]=pw[j-1]-(options.radii?r[j]-r[j-1]:hr)*(wloc(r[j-1])+4*wloc((r[j]+r[j-1])/2)+wloc(r[j]))/6;
 }
 const inMean=inner[0][0]+offset,base=inMean;
 for(let j=0;j<=nr;j++){
   const mean=pw[j]+(outer.height[0]-base-pw[nr])*Math.log(r[j]/a)/Math.log(b/a);
   for(let k=0;k<nt;k++)z[j*nt+k]=mean;
   for(let m=1;m<terms.length;m++){
     const t=2*m,alpha=inner[0][m]||0,beta=outer.height[m]||0,s=(a/b)**t,intA=(alpha-s*beta)/(1-s*s),intB=(beta-s*alpha)/(1-s*s);
     const phi=intA*(a/r[j])**t+intB*(r[j]/b)**t;
     for(let k=0;k<nt;k++)z[j*nt+k]+=terms[m][k]*phi;
   }
 }
 if(options.radialCorrection&&(!Array.isArray(options.radialCorrection)||options.radialCorrection.length!==2||!options.radialCorrection.every(x=>x.length===size&&x.every(Number.isFinite))))throw Error("Invalid fixed transmission correction");
 if(options.seed){if(options.seed.length!==z.length)throw Error("old field size");for(let i=nt;i<nt*nr;i++)z[i]=options.seed[i];}
 function fourierDerivatives(row,first,second){
  const ar=Float64Array.from(row),ai=new Float64Array(nt);lat.fft(ar,ai,false);
  const br=second?new Float64Array(nt):null,bi=second?new Float64Array(nt):null;
  for(let j=0;j<nt;j++){
    const wave=2*(j<=nt/2?j:j-nt),k=j===nt/2?0:wave,x=ar[j],y=ai[j];
    if(second){br[j]=-wave*wave*x;bi[j]=-wave*wave*y;}
    ar[j]=-k*y;ai[j]=k*x;
  }
  lat.fft(ar,ai,true);first.set(ar);
  if(second){lat.fft(br,bi,true);second.set(br);}
 }
 function jets(u,physical=false){
   const rr=new Float64Array(size),der=new Float64Array(size),th=new Float64Array(size),tt=new Float64Array(size),mix=new Float64Array(size),o=nt-1;
   for(let j=0;j<=nr;j++){let [st,s,t]=row[j],p0=j*nt;
     for(let k=0;k<nt;k++){
       let id=p0+k,zr=0,zrr=0;for(let h=0;h<5;h++){let val=u[(st+h)*nt+k];zr+=s[h]*val;zrr+=t[h]*val;}
       if(physical&&options.radialCorrection){zr+=options.radialCorrection[0][id];zrr+=options.radialCorrection[1][id];}
       der[id]=zr;rr[id]=zrr;
       if(!options.angularSpectral){
       let v1=u[p0+((k+1)&o)],v2=u[p0+((k+2)&o)],m1=u[p0+((k-1)&o)],m2=u[p0+((k-2)&o)];
       th[id]=(m2-v2+8*(v1-m1))/(12*ht);tt[id]=(-v2-m2+16*(v1+m1)-30*u[id])/(12*ht*ht);
       }
     }
     if(options.angularSpectral){fourierDerivatives(u.subarray(p0,p0+nt),th.subarray(p0,p0+nt),tt.subarray(p0,p0+nt));fourierDerivatives(der.subarray(p0,p0+nt),mix.subarray(p0,p0+nt));}
     else for(let k=0;k<nt;k++)mix[p0+k]=(der[p0+((k-2)&o)]-der[p0+((k+2)&o)]+8*(der[p0+((k+1)&o)]-der[p0+((k-1)&o)]))/(12*ht);
   }
   return {der,rr,th,tt,mix};
 }
 const interior=u=>u.subarray(nt,nr*nt),dot=(x,y)=>{let t=0;for(let i=nt;i<nr*nt;i++)t+=x[i]*y[i];return t;};
 const maxabs=u=>{let z=0;for(let i=nt;i<nr*nt;i++)z=Math.max(z,Math.abs(u[i]));return z;};
 function evaluate(z){
   const J=jets(z,true),F=new Float64Array(size),coeff=Array.from({length:5},()=>new Float64Array(size));
   let definite=Infinity,vertical=1;
   for(let j=1;j<nr;j++){
     const [E,q,d]=metric[j],v=r[j];
     for(let k=0;k<nt;k++){
       let i=j*nt+k,zr=J.der[i],zt=J.th[i],A=J.rr[i]-d/E*zr,C=J.tt[i]+v/E*zr,B=J.mix[i]-zt/v,D=1-zr*zr/E-zt*zt/v**2;
       F[i]=A*C-B*B-q*D;vertical=Math.min(vertical,D);
       definite=Math.min(definite,-A,-C/v**2,(A*C-B*B)/v**2);
       coeff[0][i]=C;coeff[1][i]=A;coeff[2][i]=-2*B;coeff[3][i]=(-C*d+A*v+2*q*zr)/E;coeff[4][i]=2*B/v+2*q*zt/v**2;
     }
   }
   return {F,coeff,definite,vertical,jets:J};
 }
 function linear(u,co){
   const J=jets(u),v=new Float64Array(size);
   for(let i=nt;i<nr*nt;i++)v[i]=co[0][i]*J.rr[i]+co[1][i]*J.tt[i]+co[2][i]*J.mix[i]+co[3][i]*J.der[i]+co[4][i]*J.th[i];
   return v;
 }
 function prepare(co){
   const av=co.map(u=>r.map((_,i)=>u.subarray(i*nt,(i+1)*nt).reduce((p,q)=>p+q,0)/nt));
   const L=new Float64Array(size),D=new Float64Array(size),U=new Float64Array(size);
   for(let m=0;m<nt;m++){
     let s=Math.sin(pi*m/nt),wt=options.angularSpectral?-((2*Math.min(m,nt-m))**2):-(4*s*s/ht**2)*(1+s*s/3);
     for(let j=1;j<nr;j++){
       let i=j*nt+m,lo,hi,dia;
       if(options.radii){
         const left=r[j]-r[j-1],right=r[j+1]-r[j],total=left+right;
         lo=(2*av[0][j]-right*av[3][j])/(left*total);hi=(2*av[0][j]+left*av[3][j])/(right*total);dia=-lo-hi+av[1][j]*wt;
       }else{
         lo=av[0][j]/hr**2-av[3][j]/(2*hr);hi=av[0][j]/hr**2+av[3][j]/(2*hr);dia=-2*av[0][j]/hr**2+av[1][j]*wt;
       }
       if(j>1){L[i]=lo/D[i-nt];dia-=L[i]*U[i-nt];}
       D[i]=dia;U[i]=hi;
     }
   }
   return rhs=>{
     let p=Float64Array.from(rhs),q=new Float64Array(size);
     for(let j=1;j<nr;j++)lat.fft(p.subarray(j*nt,(j+1)*nt),q.subarray(j*nt,(j+1)*nt),false);
     for(let j=2;j<nr;j++)for(let m=0;m<nt;m++){let i=j*nt+m;p[i]-=L[i]*p[i-nt];q[i]-=L[i]*q[i-nt];}
     for(let j=nr-1;j>0;j--)for(let m=0;m<nt;m++){let i=j*nt+m;p[i]=(p[i]-U[i]*p[i+nt])/D[i];q[i]=(q[i]-U[i]*q[i+nt])/D[i];}
     for(let j=1;j<nr;j++)lat.fft(p.subarray(j*nt,(j+1)*nt),q.subarray(j*nt,(j+1)*nt),true);
     return p;
   };
 }
 function add(x,a,y){for(let i=nt;i<nt*nr;i++)x[i]+=a*y[i];}
 function gmres(rhs,co,existing=null){
   const prec=existing||prepare(co),d=new Float64Array(size),r=Float64Array.from(rhs),base=Math.sqrt(dot(rhs,rhs));let rel=1;
   for(let cycle=0;cycle<9&&rel>1e-8;cycle++){
     const beta=Math.sqrt(dot(r,r)),max=22,H=Array.from({length:max+1},()=>new Float64Array(max)),Q=[r.map(x=>x/beta)],P=[],G=new Float64Array(max+1),c=[],s=[];
     let m=0;G[0]=beta;
     for(let k=0;k<max;k++){
       const p=prec(Q[k]),v=linear(p,co);P.push(p);
       for(let j=0;j<=k;j++){H[j][k]=dot(v,Q[j]);add(v,-H[j][k],Q[j]);}
       H[k+1][k]=Math.sqrt(dot(v,v));Q.push(v.map(t=>t/H[k+1][k]));
       for(let j=0;j<k;j++){let h=H[j][k],g=H[j+1][k];H[j][k]=c[j]*h+s[j]*g;H[j+1][k]=-s[j]*h+c[j]*g;}
       let h=H[k][k],g=H[k+1][k],R=Math.hypot(h,g);c[k]=h/R;s[k]=g/R;H[k][k]=R;H[k+1][k]=0;
       G[k+1]=-s[k]*G[k];G[k]*=c[k];m=k+1;
       if(Math.abs(G[k+1])<1e-8*base)break;
     }
     const y=new Float64Array(m);
     for(let j=m-1;j>=0;j--){let v=G[j];for(let k=j+1;k<m;k++)v-=H[j][k]*y[k];y[j]=v/H[j][j];add(d,y[j],P[j]);}
     let t=linear(d,co);for(let j=nt;j<nr*nt;j++)r[j]=rhs[j]-t[j];rel=Math.sqrt(dot(r,r))/base;
   }
   return {d,rel};
 }
 let hist=[];
 for(let it=0;it<12;it++){
   let e=evaluate(z),v=maxabs(e.F);hist.push([v,e.definite,e.vertical]);
   if(v<5e-12)break;
   let h=gmres(e.F.map(t=>-t),e.coeff),accepted=false;
   for(let a=1;a>=1/512;a/=2){
     let y=Float64Array.from(z);add(y,a,h.d);let s=evaluate(y),w=maxabs(s.F);
     if(w<v&&s.definite>0){z.set(y);accepted=true;break;}
   }if(!accepted)break;
 }
 let J=evaluate(z);
 function port(j,ref,derivative=J.jets.der){
   let A=derivative.subarray(j*nt,(j+1)*nt),res=[],max=0;
   for(let i=0;i<nt;i++){let ex=ref.reduce((s,v,m)=>s+v*Math.cos(2*m*i*pi/nt),0);res[i]=A[i]-ex;max=Math.max(max,Math.abs(res[i]));}
   let signed=Array.from({length:nt/2},(_,m)=>res.reduce((s,v,i)=>s+v*Math.cos(2*m*pi*i/nt),0)*(m?2:1)/nt);
   let nyquist=res.reduce((value,x,i)=>value+((i&1)?-x:x),0)/nt;
   let sine_leak=0;for(let j=1;j<nt;j++)sine_leak=Math.max(sine_leak,Math.abs(res[j]-res[nt-j])/2);
   return {maximum:max,signed,nyquist,sine_symmetry_roundoff:sine_leak};
 }
 const extra={};
 if(options.field||options.observeField){
   const material={radial:Array.from(r),theta:Array.from({length:nt},(_,k)=>pi*k/nt),relative_height:Array.from(z),base};
   if(options.field)extra.material=material;
   if(options.observeField)options.observeField({material,original_residual:maxabs(J.F),minimum_concavity:J.definite,minimum_vertical:J.vertical});
 }
 if(options.variations){
   const prec=prepare(J.coeff),solvePort=rhs=>{
     const set=new Float64Array(size),lo=rhs.inner_height,hi=rhs.outer_height;
     for(let j=0;j<=nr;j++)for(let k=0;k<nt;k++){
       let p=(r[j]-a)/(b-a),t=0;
       const n=Math.max(lo.length,hi.length);
       for(let m=0;m<n;m++)t+=((1-p)*(lo[m]||0)+p*(hi[m]||0))*Math.cos(2*m*pi*k/nt);
       set[j*nt+k]=t;
     }
     let defect=linear(set,J.coeff),correction=gmres(defect.map(v=>-v),J.coeff,prec);
     add(set,1,correction.d);let d=jets(set).der,raw=linear(set,J.coeff);
     return {label:rhs.label,relative_linear_residual:correction.rel,max_linear_residual:maxabs(raw),
       ...(options.observeVariation ? {observation:options.observeVariation({base:J.jets.der,radial:d,radii:r,nr,nt,metric,label:rhs.label})} : {}),
       inner:port(0,rhs.inner_radial,d),outer:port(nr,rhs.outer_radial,d)};
   };
   extra.variations=options.variations.map(rhs=>options.variationProvider ? options.variationProvider(rhs,()=>solvePort(rhs)) : solvePort(rhs));
 }
 return {...extra,nr,nt,maxOuter,inner_offset:offset,original_residual:maxabs(J.F),minimum_concavity:J.definite,minimum_vertical:J.vertical,
         inner:port(0,inner[1]),outer:port(nr,outer.radial.slice(0,Math.floor(maxOuter/2)+1)),history:hist};
}
if(typeof module!=="undefined")module.exports={dirichlet};
