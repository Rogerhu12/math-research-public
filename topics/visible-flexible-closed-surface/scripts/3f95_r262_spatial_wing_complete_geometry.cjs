"use strict";
// Fixed closed sphere of R414. Every scalar expression in forms is outward enclosed.
// x,y denote material coordinates, (X,Y,Z) physical coordinates. n,r prefixes are integral/density bounds.
function enclosureKernel(){
 const pad=x=>1e-14*(1+Math.abs(x)),out=(a,b)=>[a-pad(a),b+pad(b)],c=v=>out(v,v),add=(a,b)=>out(a[0]+b[0],a[1]+b[1]),sub=(a,b)=>out(a[0]-b[1],a[1]-b[0]),
 mul=(a,b)=>{const p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return out(Math.min(...p),Math.max(...p))},div=(a,b)=>{if(b[0]<=0&&b[1]>=0)throw Error("zero denominator");return mul(a,out(1/b[1],1/b[0]));},
 sqrt=a=>{if(a[1]<0)throw Error("negative square root");const lo=Math.sqrt(Math.max(0,a[0])),hi=Math.sqrt(a[1]),v=out(lo,hi);
 function dyadic(x){const t=new DataView(new ArrayBuffer(8));t.setFloat64(0,x);const b=t.getBigUint64(0),e=Number((b>>52n)&2047n);return [e===0?b:(1n<<52n)+(b&((1n<<52n)-1n)),e===0?-1074:e-1075];}
 function compareSquare(x,y){const [m,p]=dyadic(x),[n,q]=dyadic(y),r=Math.min(2*p,q);return ((m*m)<<BigInt(2*p-r))-(n<<BigInt(q-r));}
 v[0]=Math.max(0,v[0]);if((v[0]>0&&compareSquare(v[0],Math.max(0,a[0]))>0)||compareSquare(v[1],a[1])<0)throw Error("unverified square root");return v;},
 square=a=>{const p=a.map(x=>x*x);return out(a[0]*a[1]<=0?0:Math.min(...p),Math.max(...p));};
 function evalLines(lines,ctx){
 for(const row of lines.split('\n').map(x=>x.trim()).filter(Boolean)){const k=row.indexOf('='),name=row.slice(0,k).trim(),raw=row.slice(k+1).trim(),t=raw.match(/(?:\d*\.?\d+(?:e[-+]?\d+)?|[A-Za-z_]\w*|[+\-*/(),^])/g);let n=0;
 if(!t||t.join('')!==raw.replaceAll(/\s/g,''))throw Error("bad expression "+raw);
 function term(){const z=t[n++];if(z==='('){const v=expr();if(t[n++]!==')')throw Error("parenthesis "+raw);return v;}
 if(z==='sqrt'){if(t[n++]!=='(')throw Error("sqrt syntax");const y=expr();if(t[n++]!==')')throw Error("sqrt parenthesis");return sqrt(y);}
 if(/^[\d.]/.test(z))return c(Number(z));if(!(z in ctx))throw Error("undefined "+z);return ctx[z];}
 function power(){let v=term();if(t[n]==='^'){n++;const h=Number(t[n++]);if(!Number.isInteger(h)||h<1||h>6)throw Error("integer power");const a=v;v=[1,1];for(let j=0;j<Math.floor(h/2);j++)v=mul(v,square(a));if(h%2)v=mul(v,a);}return v;}
 function prod(){let v=power();while(t[n]==='*'||t[n]==='/'){const op=t[n++],r=power();v=op==='*'?mul(v,r):div(v,r);}return v;}
 function expr(){let v=prod();while(t[n]==='+'||t[n]==='-'){const op=t[n++],r=prod();v=op==='+'?add(v,r):sub(v,r);}return v;}
 const v=expr();if(n!==t.length||!Number.isFinite(v[0]+v[1]))throw Error("unparsed expression "+row);ctx[name]=v;
 }return ctx;}
 return {c,evalLines};}
const forms={
 pre: `H=.0097
T=.0406
Ttwo=T^2
v=p^2
u=a^2
ux=2*a*p
uxx=2*(v+a*pp)
vx=2*p*pp
vxx=2*(pp^2+p*ppp)
be=.000177
bu=5.705e-8
buu=3.847e-9
Ju=8.248e-7
Juu=4.136e-9
ell=Ttwo*a*p
elone=Ttwo*(v+a*pp)
eltwo=Ttwo*(3*p*pp+a*ppp)`,
 mom: `hu=2*sqrt(count*h)*Ju
huu=2*count*Ju^2+2*sqrt(count*h)*Juu
aveC=be^2
cu=2*be*bu
cuu=2*(bu^2+be*buu)
r=2*q*be+u*q*aveC+v*h
ru=2*q*bu+q*(aveC+u*cu)+v*hu
ruu=2*q*buu+q*(2*cu+u*cuu)+v*huu
rx=ru*ux+h*vx
rxx=ruu*ux^2+ru*uxx+2*hu*ux*vx+h*vxx
gx=(ux*r+u*rx)/2
gxxz=(uxx*r+2*ux*rx+u*rxx)/2`,
 full: `R=1.001
sxx=sgxxz+sx^2
nxx=ngxxz+sx*nx
jx=ell*elone*Pone^2
jxx=(elone^2+ell*eltwo)*Pone^2
ex=(nrx/2+nr*sx/4)/Ttwo+Ttwo*ss*(vx/2+v*jx/4)
exx=(nrxx/2+nrx*sx/2+nr*(sxx+sx^2)/4)/Ttwo+Ttwo*ss*(vxx/2+vx*jx/2+v*(jxx+jx^2)/4)
vertone=1.4*nx/(8/15)
verttwo=(1.4*nxx+2*vertone*nx)/(8/15)
sfone=Ttwo*ux/6
sftwo=Ttwo*uxx/6+Ttwo^2*ux^2/60
cap=1.4
Hcap=cap^2/(1+sqrt(1-Ttwo*cap^2))
co=sqrt(1-u*Ttwo*cap^2)
L=1.041
bL=1.035
D=1.383
B=8.01
qU=Ttwo*cap^4/(2*co*(1+co)^2)
qUF=Ttwo*cap^3/(2*co^3)
qUU=Ttwo^2*cap^6/(2*co^5)
fonefixed=L*sfone+bL*vertone
tauone=(ex+nx*Hcap+L*fonefixed/co+B*qU*ux)/.26545
foneL=fonefixed+D*tauone
fone=1.4*sfone+vertone+2.8*tauone
ftwofixed=L*sftwo+2*sfone*(bL*vertone+D*tauone)+bL*(verttwo+4*vertone*tauone)
tautwo=(exx+nxx*Hcap+2*sx*(L*foneL/co+B*qU*ux)+B*(qUU*ux^2+qU*uxx)+2*qUF*ux*sqrt(B)*foneL+foneL^2/co^3+L*ftwofixed/co)/.26545
ftwoL=ftwofixed+D*tautwo
z=T*a*cap
zone=T*(p*cap+a*fone)
zoneL=T*(p*L+a*foneL)
ztwoL=T*(pp*L+2*p*foneL+a*ftwoL)
cx=H*(nx+T*a*L*zoneL/co)
cxx=H*(nxx+2*sx*T*a*L*zoneL/co+zoneL^2/co^3+T*a*L*ztwoL/co)
Yx=cx+4.01*H*jx
Yxx=cxx+4.01*H*jxx+2*jx*Yx+ell^2*Pone*Ptwo*Yx^2
Zx=H*(nx*z+sqrt(4.01)*zoneL)
Zxx=H*(nxx*z+2*sx*sqrt(4.01)*zoneL+sqrt(4.01)*ztwoL)
Xx=elone*Pz+ell*Pone*Yx
Xxx=eltwo*Pz+2*elone*Pone*Yx+ell*(Ptwo*Yx^2+Pone*Yxx)
dx=ell*Pone
alpha=zone/co
phix=elone*Pone+ell*Ptwo*Yx
nkSq=(a*8.9995)^2+(ell*Ptwo)^2
bKSq=R^2*(alpha^2+phix^2)
aKSq=Xxx^2+Yxx^2+Zxx^2
FG=(1+Xx)*dx+Yx+Zx*z
lamSq=Xx^2+Yx^2+Zx^2`,
 global: `T=.0406
cap=1.4
be=.000177
bu=5.705e-8
qint=5.002
v=29.1
Jint=1.667e-10
Jmax=1.544e-11
Pone=.004896
Ptwo=2.55364
Pz=.000094643
ss=.000063682
co=sqrt(1-T^2*cap^2)
rhoInf=(2*be+be^2+v*Jmax)/2
rhoL=(2*qint*be+qint*be^2+v*Jint)/2
targetShift=(2*qint*bu+qint*be^2+v*Jint)/(2*T^2)+(2*qint*be)*rhoInf/(4*T^2)+T^2*ss*v/2
correction=cap*rhoL/(8/15)
L=1.041
fd=1.035*correction+T^2*(L+1.035*correction)/6
cmpL=L+fd
res=targetShift+cap^2*rhoL/2+fd*(L+cmpL)/2+cmpL^2*(1/(1+co)-.5)
margin=(.26545-.03*1.909/co^3)*.03
df=cap*T^2/6+correction+.03*2.8
jmax=sqrt(1+T^4*v*Pone^2)
ydrift=.0388*(rhoInf+(1-co)+(jmax-1))
moment=.031156+.0388*(df+rhoInf*cap+df+cap*(jmax/co-1))+ydrift*cap`,
 end: `nk=sqrt(nkSq)
bK=sqrt(bKSq)
aK=sqrt(aKSq)
lambda=sqrt(1-dx^2)-sqrt(lamSq)
mk=(bK+FG*R^2*nk)/lambda
lk=(aK+2*FG*bK+FG^2*R^2*nk)/lambda^2
det=(9.001-nk)*(9.001-lk)-mk^2
sy=sqrt(1+dx^2)*z/co
Sx=(Zx+sy*Yx)/(1-Xx)
support=(.1140282367-a*T*moment-(xu+ell*Pz+.0388*dx)*Sx)/sqrt(1+Sx^2+(sy+dx*Sx)^2)`
};
function fullBound(rows,forms,kernel){const {evalLines,c}=kernel,global=evalLines(forms.global,{}),edges=[0,.04,.125,.25,.375,.46,.5,.54,.625,.75,.875,.96,1];
 if(global.res[1]>=global.margin[0])throw Error("amplitude-zero comparison");
 let det=Infinity,mn=Infinity,worst=null,maxLK=0,maxNK=0,maxAX=0;
 for(const [j,i,...r] of rows){const z=Object.fromEntries(r.map((v,k)=>[['a','p','pp','ppp'][k],c(Math.max(-v[0],v[1]))]));
 const a=evalLines(forms.pre,z);const get=(m,n,h)=>evalLines(forms.mom,{...a,count:c(m),q:c(n),h:c(h)}),s=get(1,1,1.544e-11),n=get(8,5.002,1.667e-10);
 const b=evalLines(forms.full,{...a,Pone:global.Pone,Ptwo:global.Ptwo,Pz:global.Pz,ss:global.ss,nrx:n.rx,nr:n.r,nrxx:n.rxx,sgxxz:s.gxxz,ngxxz:n.gxxz,sx:s.gx,nx:n.gx});
 const end=evalLines(forms.end,{...b,moment:global.moment,xu:c(.111+.309*(edges[j]+(i+1)/16*(edges[j+1]-edges[j]))+1e-12)});
 if(end.lambda[0]<.99||end.nk[1]>=9.001||end.lk[1]>=9.001||end.det[0]<=0)throw Error("curvature "+[j,i,JSON.stringify(end.det)]);
 det=Math.min(det,end.det[0]);maxLK=Math.max(maxLK,end.lk[1]);maxNK=Math.max(maxNK,end.nk[1]);maxAX=Math.max(maxAX,end.Sx[1]);
 if(end.support[0]<mn){mn=end.support[0];worst=[j,i];}
 }
 return {strips:rows.length,sectionalDiagonal:maxNK,longitudinalDiagonal:maxLK,determinantMargin:det,curvature:9.001,support:mn,supportStrip:worst,maxGraphX:maxAX,residualAtCentralRoot:global.res[1],minimumChange:global.margin[0],normalizedSupportMoment:global.moment[1]};}
function run(){
 const fs=require("fs"),path=require("path"),crypto=require("crypto"),hash=s=>crypto.createHash("sha256").update(s).digest("hex");
 function get(file,sha){const s=fs.readFileSync(path.join(__dirname,file),"utf8");if(hash(s)!==sha)throw Error("source "+file);return s;}
 const base=get("3f95_r262_unequal_grip_preserved_strip.cjs","8308e824f65ebc3bf832f5955208636a70de37f2440aa239c47965c46524e8b5"),
 gi=get("3f95_r262_unequal_elliptic_patch.cjs","45430183637388f223cf242da19f3171e2b9fd16da847456aec3fda045fe3986"),
 q=Function("module","require",base+"\nreturn q;")({},undefined),
 I=Function("module","require",gi+"\nreturn {Z,O,D,pt,add,sub,mul,div,square,trig};")({},undefined);
 const native=get("3f95_r262_spatial_native_moments.cjs","38092ddd532219e15d28209f72415b5d380b534d6194a1494b9f55c509788f41"),radial=get("3f95_r262_spatial_radial_controls.cjs","fccd65724e033fe42f51d72b9b59c838880df3513bfd8ff3c59f7d985282d7bb");
 get("3f95_r262_spatial_implicit_moments.cjs","aeaf3b1f74cb256c03cc49fcdd52371ac4d9e1963df21da87db381ca3723f1be");
 const bound=Function("module",native+"\nreturn nativeGramBounds;")({})(q,I),
 angle=require("./3f95_r262_spatial_implicit_moments.cjs"),slope=angle.run("energy"),ref=angle.run("reference");
 const taper=get("3f95_r262_unequal_whole_taper_exact_transverse.cjs","d91d41e9ca38e64547ef75a694c483a3d32be0c9f4ace6b1ee9996d5820db923");
 const transverse=Function("module","require","__dirname",taper+"\nreturn run;")({},require,__dirname)();
 if(!(transverse.K<8.9995&&transverse.largestValue<1.4&&transverse.excess[1]<.5361&&transverse.b[1]<.000177))throw Error("original transverse bounds");
 if(!(bound.beta_u<5.705e-8&&bound.beta_uu<3.847e-9&&bound.J_u<8.248e-7&&bound.J_uu<4.136e-9&&bound.J_mean_sq<1.544e-11&&bound.J_integral_sq<1.667e-10))throw Error("48 native moments");
 if(!(slope.globalSlope>.26545&&slope.Dmax<1.909&&ref.maxMoment<.031156&&ref.maxP<.004896&&ref.maxDD<2.55364&&ref.maxSq<.000063682&&ref.maxPrimitive<.000094643))throw Error("true horizontal root and shear");
 const cells=Function("module",radial+"\nreturn taperProof;")({})(q),metrics=fullBound(cells,forms,enclosureKernel());
 if(cells.length!==192||metrics.support<=.11172||metrics.curvature*.1106>=1||.1106<=.1*1.105771121681389)throw Error("tube");
 return {controls:slope.controlsSHA,metrics,native:bound,root:slope.globalSlope,shear:ref,closedTube:.1106,initialRatio:.1106/1.105771121681389};
}
if(typeof module!=="undefined")module.exports={forms,enclosureKernel,fullBound,run};
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run()));
