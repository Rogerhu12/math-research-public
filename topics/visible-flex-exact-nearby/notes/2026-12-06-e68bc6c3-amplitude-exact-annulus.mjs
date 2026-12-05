/* Integer dyadic enclosure. All scientific tests compare BigInt endpoints. */
const S=1n<<224n;
function fl(a,b){let q=a/b, r=a%b;return r!==0n&&((r<0n)!=(b<0n))?q-1n:q}
function ce(a,b){return -fl(-a,b)}
function I(x,y=x){return [x,y]}
function rat(a,b=1){a=BigInt(a);b=BigInt(b);return I(fl(a*S,b),ce(a*S,b))}
function dec(s){s=String(s);let a=s.split("."),f=a[1]||"";return rat(BigInt(a[0]+f),10n**BigInt(f.length))}
const one=rat(1),zero=rat(0);
function mn(a,b){return a<b?a:b}function mx(a,b){return a>b?a:b}
function abs(a){return mx(-a[0],a[1])}
function add(a,b){return I(a[0]+b[0],a[1]+b[1])}
function neg(a){return I(-a[1],-a[0])}
function sub(a,b){return add(a,neg(b))}
function mul(a,b){let p=a[0]*b[0],q=a[0]*b[1],u=a[1]*b[0],v=a[1]*b[1];return I(fl(mn(mn(p,q),mn(u,v)),S),ce(mx(mx(p,q),mx(u,v)),S))}
function div(a,b){if(b[0]<=0n&&b[1]>=0n)throw Error("division through zero");return mul(a,I(fl(S*S,b[1]),ce(S*S,b[0])))}
function hull(a,b){return I(mn(a[0],b[0]),mx(a[1],b[1]))}
function isqrt(n){if(n<=0n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)/2n;if(y>=x)return x;x=y}}
function sqrt(a){if(a[0]<=0n) throw Error("nonpositive radicand");return I(isqrt(a[0]*S),isqrt(a[1]*S)+1n)}
function show(a){return a.map(v=>Number(v)/Number(S))}
function need(x,s){if(!x)throw Error(s)}
const op=[add,sub,mul,div,rat];
function jets(n){
 const con=k=>[rat(k),...Array(n-1).fill(zero)];
 function A(x,y){return x.map((v,i)=>add(v,y[i]))}
 function B(x,y){return x.map((v,i)=>sub(v,y[i]))}
 function C(x,y){return x.map((v,i)=>{let sum=zero;for(let j=0;j<=i;j++)sum=add(sum,mul(x[j],y[i-j]));return sum})}
 function D(x,y){let out=[];for(let i=0;i<n;i++){let sum=x[i];for(let j=1;j<=i;j++)sum=sub(sum,mul(y[j],out[i-j]));out.push(div(sum,y[0]))}return out}
 return [A,B,C,D,con];
}
function field(r,y,ring=op,diagnostic=false){
 const [A,B,M,D,K]=ring,one=K(1),two=K(2),four=K(4);
 const [f,a,b,e]=y, R=D(r,e), d=B(b,D(f,r)), W=B(M(R,b),M(four,f)), ra=M(R,a);
 const w2=M(W,W), ra2=M(ra,ra), d2=M(d,d), f4=M(four,M(f,f));
 const shift=B(r,D(f4,r));
 const den=B(M(w2,shift),M(M(R,M(a,a)),M(f4,B(four,D(R,r)))));
 const g=D(M(M(four,d2),B(ra2,w2)),den);
 const ap=D(A(M(four,d2),M(g,shift)),ra);
 const bp=D(M(B(K(0),four),M(d,A(d,M(g,f)))),W);
 return diagnostic?[D(g,M(r,e)),ap,bp]:[b,ap,bp,M(two,M(e,g))];
}
function series(t,y,n){
 let tv=[t],v=y.map(a=>[a]);
 for(let k=0;k<n;k++){let b=field(tv,v,jets(k+1));
  for(let j=0;j<4;j++)v[j].push(div(b[j][k],rat(k+1)));
  tv.push(k===0?one:zero)}
 return v;
}
function advance(startNum,endNum,y,steps,n){
 let step=rat(endNum-startNum,100*steps),cells=[];
 for(let k=0;k<steps;k++){
  const clock=j=>rat(startNum*steps+j*(endNum-startNum),100*steps);
  let t=clock(k),rt=hull(t,clock(k+1)),F=field(t,y);
  let box=y.map((v,i)=>{let w=2n*abs(F[i])*abs(step)/S+abs(step)/20n;return I(v[0]-w,v[1]+w)});
  let ok=false;
  for(let p=0;p<7;p++){
   let du=field(rt,box);
   let trial=y.map((z,i)=>add(z,mul(hull(zero,step),du[i])));
   if(trial.every((v,i)=>box[i][0]<=v[0]&&v[1]<=box[i][1])){ok=true;break}
   box=box.map((b,i)=>{let u=trial[i],w=(u[1]-u[0])/10n;return hull(b,I(u[0]-w,u[1]+w))});
  }
  need(ok,"Picard");
  let a=series(t,y,n-1),b=series(rt,box,n);
  y=a.map((v,i)=>{let z=b[i][n];for(let j=n-1;j>=0;j--)z=add(v[j],mul(step,z));return z});
  cells.push([rt,box]);
 }
 return [y,cells];
}
const decimalPi=hull(dec("3.141592653589793238462643383279502884197169399375105820974944592307816406"),dec("3.141592653589793238462643383279502884197169399375105820974944592307816407"));

function atanReciprocal(b,terms){
 let result=zero;
 for(let j=0;j<terms;j++){
  const next=rat(1n,BigInt(2*j+1)*BigInt(b)**BigInt(2*j+1));
  result=j%2===0?add(result,next):sub(result,next);
 }
 const err=rat(1n,BigInt(2*terms+1)*BigInt(b)**BigInt(2*terms+1))[1];
 return add(result,terms%2===0?I(0n,err):I(-err,0n));
}
/* Machin's identity bounds pi independently. Widen by dyadic rounding
   rather than requiring one rounded interval to be a subset of another. */
const checkedPi=sub(mul(rat(16),atanReciprocal(5,64)),mul(rat(4),atanReciprocal(239,24)));

const pi=hull(checkedPi,decimalPi);
function sc(x){
 let mid=I((x[0]+x[1])/2n);need(abs(mid)<=2n*S,"trig domain");
 let w=mx(mid[0]-x[0],x[1]-mid[1])+(S>>154n),s=mid,c=one,ss=s,cc=c,f=neg(mul(mid,mid));
 for(let n=1;n<=25;n++){ss=div(mul(ss,f),rat(2*n*(2*n+1)));cc=div(mul(cc,f),rat((2*n-1)*2*n));s=add(s,ss);c=add(c,cc)}
 return [add(s,I(-w,w)),add(c,I(-w,w))];
}
function yaw(r,f,a,b,e,c,s){
 let zr=add(a,mul(b,c)),zt=mul(mul(rat(-2),f),s),zt2=mul(zt,zt),r2=mul(r,r);
 let rad=sub(sub(e,mul(zr,zr)),div(mul(e,zt2),r2));
 return div(sub(one,div(mul(mul(r,zr),mul(mul(rat(4),f),c)),sub(r2,zt2))),sqrt(rad));
}
function period(a){
 const n=4096, dsdc=sc(div(mul(rat(2),pi),rat(n))),[ds,dc]=dsdc;
 let s=zero,c=one,total=zero;
 for(let j=0;j<n;j++){
  total=add(total,yaw(dec(".7"),dec(".12"),a,dec(".25"),rat(2),c,s));
  [s,c]=[add(mul(s,dc),mul(c,ds)),sub(mul(c,dc),mul(s,ds))];
 }
 let err=rat(1,10n**49n)[1];return add(sub(div(total,rat(n)),one),I(-err,err));
}
function geom(r,y){
 let [f,a,b,e]=y,[k,ap,bp]=field(r,y,op,true),g=mul(k,mul(r,e));
 let minN=S,minRate=S,curv=0n;
 for(let i=0;i<48;i++){
  let c=hull(rat(i-24,24),rat(i+1-24,24)),s2=sub(one,mul(c,c));
  s2=I(mx(0n,s2[0]),mn(S,s2[1]));
  let zr=add(a,mul(b,c)),r2=mul(r,r),z2=mul(mul(rat(4),mul(f,f)),s2);
  let nz=sqrt(sub(sub(one,div(mul(zr,zr),e)),div(z2,r2)));
  let rate=div(sub(one,div(mul(mul(r,zr),mul(mul(rat(4),f),c)),sub(r2,z2))),mul(sqrt(e),nz));
  let l=div(sub(add(ap,mul(bp,c)),mul(g,zr)),mul(e,nz));
  let ztt=mul(rat(-4),mul(f,c));
  let ang=div(add(ztt,div(mul(r,zr),e)),mul(r2,nz));
  let m=abs(div(mul(rat(2),sub(b,div(f,r))),mul(mul(r,sqrt(e)),nz)))*(isqrt(s2[1]*S)+1n)/S+1n;
  minN=mn(minN,nz[0]);minRate=mn(minRate,rate[0]);curv=mx(curv,mx(abs(l)+m,abs(ang)+m));
 }
 return [minN,minRate,curv]
}
function supports(r,y){
 let [f,a,b,e]=y,n=1600,da=div(pi,rat(2*n)),p=zero,x=zero,yy=zero;
 for(let j=0;j<n;j++){
  let t=hull(mul(da,rat(j)),mul(da,rat(j+1))),[s,c]=sc(t);
  let sn=mul(rat(2),mul(s,c)),cs=sub(mul(c,c),mul(s,s));
  let speed=sqrt(sub(mul(r,r),mul(mul(rat(4),mul(f,f)),mul(sn,sn))));
  let rate=yaw(r,f,a,b,e,cs,sn);need(rate[0]>0n,"rim turn");
  let pn=add(p,mul(da,rate)),[sy,cy]=sc(hull(p,pn));
  x=add(x,mul(da,mul(speed,sy)));yy=add(yy,mul(da,mul(speed,cy)));p=pn;
 }
 return [x,yy];
}
function run(){
 const center=dec("1.057829067375143038962104067092955397"),error=rat(1,10n**27n)[1];
 let a=I(center[0]-error,center[1]+error),lo=period(I(a[0])),hi=period(I(a[1]));
 need(lo[1]<0n&&hi[0]>0n,"period signs");
 let data={period:[show(lo),show(hi)],ends:[]};
 let endpoints=[];
 for(const end of [45,80]){
  let [z,cells]=advance(70,end,[dec(".12"),a,dec(".25"),rat(2)],160,10);
  let obs=cells.map(([r,b])=>geom(r,b));let n=S,rate=S,curv=0n;
  for(const v of obs){n=mn(n,v[0]);rate=mn(rate,v[1]);curv=mx(curv,v[2])}
  need(n>dec(".30")[1]&&rate>0n&&curv<rat(4)[0],"shape/normal at "+end+" "+String([Number(n)/Number(S),Number(rate)/Number(S),Number(curv)/Number(S)]));
  let k=field(rat(end,100),z,op,true)[0];
  need(end===45?k[0]>dec(".20")[1]:k[1]<dec("-.02")[0],"signed K");
  let radii=supports(rat(end,100),z);endpoints.push(radii);
  data.ends.push({end,K:show(k),radii:radii.map(show),bounds:[n,rate,curv].map(v=>Number(v)/Number(S))});
 }
 let maxima=j=>I(mx(endpoints[0][j][0],endpoints[1][j][0]),mx(endpoints[0][j][1],endpoints[1][j][1]));
 let gap=sub(maxima(1),maxima(0));need(gap[0]>dec(".30")[1],"support gap "+show(gap));
 data.completeSupportGap=show(gap);return data;
}

console.log(JSON.stringify(run()));
