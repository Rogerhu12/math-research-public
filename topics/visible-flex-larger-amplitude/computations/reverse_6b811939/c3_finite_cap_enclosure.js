'use strict';
const A=require('./threefold_interval_v2');
const {B,unit,zero,add,sub,mul,div,idiv,neg,frac,hull,sqrt,out,min,max,down,up}=A;
const magnitude=a=>max([a[1],-a[0]]),symmetric=d=>[-d,d],twice=x=>[2n*x[0],2n*x[1]];
function exact(x){if(!Number.isFinite(x))throw Error('nonfinite constant');if(!x)return zero;
 const D=new DataView(new ArrayBuffer(8));D.setFloat64(0,Math.abs(x));let bits=D.getBigUint64(0),exp=Number(bits>>52n)-1023-52,mant=(bits&((1n<<52n)-1n))+(1n<<52n);
 if(exp<=-1075)throw Error('subnormal input');if(x<0)mant=-mant;return exp>=0?frac(mant<<BigInt(exp)):frac(mant,1n<<BigInt(-exp));}
function conv(a,b,j){let x=zero;for(let i=0;i<=j;i++)x=add(x,mul(a[i],b[j-i]));return x;}
function taylor(y,N,C){const V=y.map(x=>[x]),r=V[0],p=V[1],b=V[2],d=[],g=[],w=[],a=[],a2=[],k=[],rr=[],l=[],ng=[],v0=[];
 for(let j=0;j<N;j++){
 rr[j]=conv(r,r,j);d[j]=sub(j?zero:unit,mul(C,rr[j]));
 if(!j)g[0]=div(unit,sqrt(d[0]));else{let v=zero;for(let i=1;i<=j;i++)v=add(v,mul(d[i],w[j-i]));for(let i=1;i<j;i++)v=add(v,mul(d[0],mul(g[i],g[j-i])));g[j]=neg(div(v,twice(mul(d[0],g[0]))));}
 w[j]=conv(g,g,j);a[j]=conv(b,r,j);a2[j]=conv(a,a,j);k[j]=conv(w,w.map((x,i)=>sub(x,a2[i])),j);
 r[j+1]=idiv(p[j],j+1);p[j+1]=idiv(neg(conv(k,r,j)),j+1);
 ng[j]=sub(mul(frac(3),g[j]),conv(p,w.map((x,i)=>add(x,i?zero:frac(2))),j));let u=conv(b,ng,j);for(let i=1;i<=j;i++)u=sub(u,mul(r[i],v0[j-i]));v0[j]=div(u,r[0]);b[j+1]=idiv(v0[j],j+1);
 const g3=conv(w,g,j),ga=conv(w,a,j);l[j]=[add(g3,ga),sub(g3,ga)];
 for(let i=0;i<2;i++){const x=3+4*i,z=l.map(v=>v[i]);V[x][j+1]=idiv(neg(conv(z,V[x+1],j)),j+1);V[x+1][j+1]=idiv(conv(z,V[x],j),j+1);V[x+2][j+1]=idiv(V[x][j],j+1);V[x+3][j+1]=idiv(V[x+1][j],j+1);}
 }return V;}
function radial(coef,b0,S,N=8,power=9){if(!(Math.abs(coef)<3.2&&Math.abs(b0)<.25&&S<2.5&&S>.05))throw Error('outside polar bootstrap');
 const C=exact(coef),s=frac(1,2**26),s2=mul(s,s),s3=mul(s,s2),one=[unit[0]-s2[1],unit[1]],lo=[s[0]-s3[1],s[1]],b=add(exact(b0),symmetric(20n*s2[1])),uz=add(s,symmetric(3n*s2[1])),x=add(s,symmetric(2n*s3[1])),z=add(idiv(s2,2),symmetric(s3[1]));
 // On 0 <= s <= 2^-26, permissive box r/s in [.9,1], 1-p <= s^2 and |b| <= .26 implies .9<K<1.1,
 // |g-1|<4s^2 and |b'|<3s by 3g-p(g²+2)=(1-p)(g²+2)-(g-1)(g-2). Integrate to improve the box.
 // Meridional turning satisfies |ell-1|<s in the same box. Integrating U=(cos int ell,sin int ell) gives the stated jets.
 let y=[lo,one,b,one,uz,x,z,one,uz,x,z],time=s,count=0;
 function step(H){const range=[0n,H[1]];const tr=taylor(y,1,C);let box=y.map((v,i)=>hull(v,add(v,mul(range,tr[i][1])))),contained=false;
 for(let n=0;n<16;n++){box=box.map(a=>{const e=(a[1]-a[0])/8n+30n;return [a[0]-e,a[1]+e];});let z;try{z=taylor(box,1,C);}catch(error){break;}
 const cv=y.map((v,i)=>add(v,mul(range,z[i][1])));if(cv.every((v,i)=>v[0]>=box[i][0]&&v[1]<=box[i][1])){contained=true;break;}box=box.map((v,i)=>hull(v,cv[i]));}
 if(!contained){if(H[1]<B/(1n<<39n))throw Error('failed polar interval step');step(idiv(H,2));step(idiv(H,2));return;}
 const a=taylor(y,N-1,C),rem=taylor(box,N,C);y=y.map((_,i)=>{let v=rem[i][N];for(let j=N-1;j>=0;j--)v=add(a[i][j],mul(H,v));return v;});count++;
 if(y.some(v=>v[1]-v[0]>B/100n))throw Error('radial wrapping '+JSON.stringify(y.map(out)));}
 const target=exact(S);let tick=1,base=2**26;while(true){const inc=Math.max(1,Math.min(2**(26-power),Math.floor(tick/16)));if((tick+inc)/base>=S)break;step(frac(inc,base));tick+=inc;}step(sub(target,frac(tick,base)));
 return {y,count};}

function piBox(){function atan(n){let term=div(unit,frac(n)),out=zero;const square=frac(n*n);for(let i=0;i<90;i++){const t=idiv(term,2*i+1);out=i%2?sub(out,t):add(out,t);term=div(term,square);}return add(out,[0n,idiv(term,181)[1]]);}return sub(mul(frac(16),atan(5)),mul(frac(4),atan(239)));}
const pi=piBox(),sm=(a,v)=>v.map(x=>mul(a,x)),va=(a,b)=>a.map((v,i)=>add(v,b[i])),mid=a=>{const d=(a[0]+a[1])/2n;return [d,d];},radius=(a,b)=>max([b[0]-a[0],a[1]-b[1]]);
function trig(x){let u=unit,si=zero,co=unit;for(let i=1;i<=44;i++){u=idiv(mul(u,x),i);switch(i%4){case 0:co=add(co,u);break;case 1:si=add(si,u);break;case 2:co=sub(co,u);break;case 3:si=sub(si,u);break;}}const e=magnitude(idiv(mul(u,x),45));return [add(co,symmetric(e)),add(si,symmetric(e))];}
function ring(C,rad,steps=512,stop=steps){
 const y=rad.y||rad,[r,p,b,ur,uz,x,z]=y,g=div(unit,sqrt(sub(unit,mul(exact(C),mul(r,r))))),a=mul(r,b),h=mul(pi,frac(2,steps)),order=8;
 let F=[x,zero,z],D=[[ur,zero,uz],[zero,unit,zero],[neg(uz),zero,ur]];
 let de=3n*max(D.flat().map(z=>radius(z,mid(z)))),fe=2n*max(F.map(z=>radius(z,mid(z))));F=F.map(mid);D=D.map(v=>v.map(mid));const frames=[];
 function derivatives(cc,ss,frame,point,n){
 const t0=mul(r,g),t1=mul(a,r),t2=mul(g,t1),rn=cc.map((c,j)=>sub(j?zero:t0,mul(t1,c))),rm=ss.map(c=>neg(mul(t2,c))),D=[frame],F=[point];
 for(let j=0;j<n;j++){let [U,T,N]=D[j],V=[sm(p,T),sm(neg(p),U),[zero,zero,zero]];for(let k=0;k<=j;k++){const [u,t,nv]=D[j-k];V[0]=va(V[0],sm(rm[k],nv));V[1]=va(V[1],sm(rn[k],nv));V[2]=va(V[2],va(sm(neg(rm[k]),u),sm(neg(rn[k]),t)));}
 D.push(V.map(v=>v.map(x=>idiv(x,j+1))));F.push(sm(idiv(r,j+1),T));}return [D,F];}
 const e2=frac(2),abs=[];for(let i=0;i<=order;i++)abs.push(i?mul(abs[i-1],frac(3,i)):unit);const whole=abs.map(x=>symmetric(x[1])),wholeD=Array.from({length:3},()=>Array(3).fill(symmetric(e2[1])));const [restD,restF]=derivatives(whole,whole,wholeD,[zero,zero,zero],order);
 for(let j=0;j<=stop;j++){
 const th=mul(pi,frac(2*(3*j%steps)-(3*j%steps>steps/2?2*steps:0),steps)),[co,si]=trig(th),l=mul(mul(g,g),add(g,mul(a,co)));
 const pad=(v,e)=>v.map(a=>add(a,symmetric(e)));frames.push([pad(F,fe),pad(D[0],de),sm(l,pad(D[2],de))]);if(j===stop)break;
 const cs=[co],ss=[si];for(let k=0;k<order-1;k++){cs.push(idiv(mul(frac(-3),ss[k]),k+1));ss.push(idiv(mul(frac(3),cs[k]),k+1));}
 const [df,fp]=derivatives(cs,ss,D,F,order-1),hor=(co,rem)=>{let v=rem;for(let k=order-1;k>=0;k--)v=add(co[k],mul(h,v));return v;};
 const E=D.map((row,d)=>row.map((_,i)=>hor(df.map(v=>v[d][i]),restD[order][d][i]))),P=F.map((_,i)=>hor(fp.map(v=>v[i]),restF[order][i]));
 const en=E.map(row=>row.map(mid)),pn=P.map(mid),roundD=max(E.flatMap((row,d)=>row.map((v,i)=>radius(v,en[d][i])))),roundF=max(P.map((v,i)=>radius(v,pn[i])));
 fe+=mul(mul(r,h),[0n,de])[1]+2n*roundF;de+=3n*roundD;D=en;F=pn;if(de>B/100n)throw Error('frame width');}
 return {frames,de,fe,step:h};}
function lowerDistance(x,y){let d=zero;for(let i=0;i<3;i++){const v=sub(x[i],y[i]),lo=max([0n,v[0],-v[1]]);d=add(d,mul([lo,lo],[lo,lo]));}return sqrt(d)[0];}
function ports(CN,bN,SN,CS,bS,SS,lambda,height,Q=512){if(Q%32)throw Error('choose a multiple of 32');const n=radial(CN,bN,SN),s=radial(CS,bS,SS),xr=[neg(n.y[9]),zero,n.y[10]],N=ring(CN,n,Q,3*Q/32),S=ring(CS,s,Q),lam=exact(lambda),H=exact(height),fl=v=>[v[0],v[1],neg(v[2])];let gap=null,where=-1;
 for(let j=0;j<Q;j++){const y=va(sm(lam,fl(S.frames[j][0])),[zero,zero,H]),d=lowerDistance(xr,y);if(gap===null||d<gap){gap=d;where=j;}}
 const move=mul(mul(lam,s.y[0]),idiv(S.step,2))[1],trueGap=gap-move,si=3*Q/32,ns=[N.frames[si][0],sm(frac(-1),N.frames[si][1]),N.frames[si][2]],ss=[va(sm(lam,fl(S.frames[si][0])),[zero,zero,H]),fl(S.frames[si][1]),sm(div(unit,lam),fl(S.frames[si][2]))];
 return {shortJets:[...ss,...ns],gap:out([trueGap,trueGap])[0],gapNumerator:String(trueGap),where,move:out([move,move])[0],radialSteps:[n.count,s.count],angularSteps:[si,Q],frameErrors:[N,S].map(v=>out([v.de,v.fe]))};}
module.exports={radial,exact,trig,pi,ring,ports};
