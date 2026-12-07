'use strict';
// Closed rational interval Taylor integration of one C3 cap and both mirror meridians.
// Numerators use 112-bit fixed-point intervals. The convergence enclosure of one
// step is obtained by Picard inclusion before the Taylor remainder is used.
const B=1n<<112n,unit=[B,B],zero=[0n,0n];
const min=a=>a.reduce((x,y)=>x<y?x:y),max=a=>a.reduce((x,y)=>x>y?x:y);
function down(a,b){if(b<0n)return down(-a,-b);return a>=0n?a/b:-((-a+b-1n)/b);}
const up=(a,b)=>-down(-a,b),frac=(a,b=1)=>[down(BigInt(a)*B,BigInt(b)),up(BigInt(a)*B,BigInt(b))];
const hull=(x,y)=>[min([x[0],y[0]]),max([x[1],y[1]])],add=(x,y)=>[x[0]+y[0],x[1]+y[1]],sub=(x,y)=>[x[0]-y[1],x[1]-y[0]],neg=x=>[-x[1],-x[0]],mul=(x,y)=>{const a=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]];return [down(min(a),B),up(max(a),B)];},div=(x,y)=>{if(y[0]<=0n&&y[1]>=0n)throw Error('division by zero');return mul(x,[down(B*B,y[1]),up(B*B,y[0])]);};
function isqrt(n){if(n<0n)throw Error('sqrt domain');if(n<2n)return n;let a=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const m=(a+n/a)>>1n;if(m>=a)return a;a=m;}}
const sqrt=a=>[isqrt(a[0]*B),isqrt(a[1]*B)+1n],out=(x)=>x.map(a=>Number(a)/Number(B)),inside=(a,b)=>a[0]>=b[0]&&a[1]<=b[1];
const twice=x=>[2n*x[0],2n*x[1]],idiv=(x,n)=>[down(x[0],BigInt(n)),up(x[1],BigInt(n))];
function conv(a,b,j){let x=zero;for(let i=0;i<=j;i++)x=add(x,mul(a[i],b[j-i]));return x;}
function taylor(y,N){const V=y.map(x=>[x]),r=V[0],p=V[1],b=V[2],d=[],g=[],w=[],a=[],a2=[],k=[],rr=[],l=[],ng=[],divisor=[],C=frac(19,50);
 for(let j=0;j<N;j++){
  rr[j]=conv(r,r,j);d[j]=add(j?zero:unit,mul(C,rr[j]));
  if(j===0)g[0]=div(unit,sqrt(d[0]));else{let v=zero;for(let i=1;i<=j;i++)v=add(v,mul(d[i],w[j-i]));for(let i=1;i<j;i++)v=add(v,mul(d[0],mul(g[i],g[j-i])));g[j]=neg(div(v,twice(mul(d[0],g[0]))));}
  w[j]=conv(g,g,j);a[j]=conv(b,r,j);a2[j]=conv(a,a,j);const km=w.map((s,i)=>sub(s,a2[i]));k[j]=conv(w,km,j);
  r[j+1]=idiv(p[j],j+1);p[j+1]=idiv(neg(conv(k,r,j)),j+1);
  const v=w.map((s,i)=>add(s,i?zero:frac(2)));ng[j]=sub(mul(frac(3),g[j]),conv(p,v,j));let u=conv(b,ng,j);for(let i=1;i<=j;i++)u=sub(u,mul(r[i],divisor[j-i]));divisor[j]=div(u,r[0]);b[j+1]=idiv(divisor[j],j+1);
  const g3=conv(w,g,j),ga=conv(w,a,j);l[j]=[add(g3,ga),sub(g3,ga)];
  for(let i=0;i<2;i++){const x=3+4*i,ls=l.map(z=>z[i]);V[x][j+1]=idiv(neg(conv(ls,V[x+1],j)),j+1);V[x+1][j+1]=idiv(conv(ls,V[x],j),j+1);V[x+2][j+1]=idiv(V[x][j],j+1);V[x+3][j+1]=idiv(V[x+1][j],j+1);}
 }
 return V;}
function init(s){
 const s2=mul(s,s),s3=mul(s2,s),s4=mul(s2,s2),r=[sub(s,idiv(s3,5))[0],s[1]],p=[sub(unit,mul(frac(51,100),s2))[0],sub(unit,mul(frac(49,100),s2))[1]],b=add(frac(1,20),mul([frac(-1,10)[0],frac(1,10)[1]],s2)),ur=add(sub(unit,idiv(s2,2)),mul([frac(-1,10)[0],frac(1,10)[1]],s3)),uz=add(s,mul([frac(-1,10)[0],frac(1,10)[1]],s2)),x=add(sub(s,idiv(s3,6)),mul([frac(-1,10)[0],frac(1,10)[1]],s4)),z=add(idiv(s2,2),mul([frac(-1,10)[0],frac(1,10)[1]],s3));return [r,p,b,ur,uz,x,z,ur,uz,x,z];}
function crude(y,h){let v=taylor(y,1),range=[0n,h[1]],box=y.map((z,i)=>hull(z,add(z,mul(range,v[i][1]))));
 for(let i=0;i<20;i++){box=box.map(z=>{const e=(z[1]-z[0])/8n+16n;return [z[0]-e,z[1]+e];});let q;try{q=taylor(box,1);}catch(e){return null;}const cover=y.map((z,i)=>add(z,mul(range,q[i][1])));if(cover.every((z,i)=>inside(z,box[i])))return box;box=box.map((z,i)=>hull(z,cover[i]));}return null;}
function bounds(onStation,step=8,N=7){const S0=1/65536;let S=S0,y=init(frac(1,65536)),count=0,mx=frac(101,100)[1],minR=10n*B,minK=10n*B;
 function advance(h,rational){let H=rational||frac(Math.round(h*2**30),2**30),box=crude(y,H);if(!box){if(h<1e-8)throw Error('interval step fails');advance(h/2,idiv(H,2));advance(h/2,idiv(H,2));return;}
 const coef=taylor(y,N-1),rest=taylor(box,N),yn=[];for(let i=0;i<y.length;i++){let v=rest[i][N];for(let j=N-1;j>=0;j--)v=add(mul(v,H),coef[i][j]);yn.push(v);}
 const r=box[0],a=mul(box[2],r),g=div(unit,sqrt(add(unit,mul(frac(19,50),mul(r,r))))),gg=mul(g,g),ell=mul(gg,add(g,a));
 if(box[2][0]<=0n||r[1]>frac(3,2)[0]||box[1][0]<frac(-11,10)[0]||box[1][1]>frac(11,10)[1]||a[1]>frac(9,5)[1])throw Error("frame bounds not verified");const cur=max([add(g,a)[1],ell[1]]);mx=max([mx,cur]);minK=min([minK,mul(gg,sub(gg,mul(a,a)))[0]]);minR=min([minR,r[0]]);y=yn;S+=h;count++;if(onStation)onStation(S,y);if(y.some(v=>v[1]-v[0]>B/50n))throw Error('wrapping; radial time '+S+' '+JSON.stringify(y.map(out)));
 }
 // Use a dyadic grid near the regular singular start; the one final fractional
 // increment lands on the exact rational endpoint 74/25.
 let tick=1,iScale=65536;while(true){let inc=Math.max(1,Math.min(2**(16-step),Math.floor(tick/12)));if((tick+inc)*25>=74*iScale)break;advance(inc/iScale,frac(inc,iScale));tick+=inc;}const numer=74*iScale-25*tick;advance(numer/(25*iScale),frac(numer,25*iScale));
 const gap=sub(y[9],y[5]);return {count,endpoint:y.map(out),gap:out(gap),curvatureUpper:Number(mx)/Number(B),Klower:Number(minK)/Number(B),positiveRadiusLowerOutsidePole:Number(minR)/Number(B),cert:gap[0]>frac(81,100)[1]&&mx<frac(253,100)[0]};}
module.exports={bounds,B,unit,zero,add,sub,mul,div,idiv,neg,frac,hull,sqrt,out,min,max,down,up};if(require.main===module)console.log(JSON.stringify(bounds(null,+(process.argv[2]||8),+(process.argv[3]||7))));
