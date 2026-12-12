// The two straight faces impose different physical longitudinal curvatures.
function buildAsymmetricHuSection(base,balanced,negativeOnly=false){
  const B=base.bend,st=base.straight,w=.30*B;
  const low=(negativeOnly ? .22 : .32)*B,high=(negativeOnly ? .46 : .64)*B,span=high-low;
  const {val,div,add}=base.jet;
  const nodes=[.1834346424956498,.5255324099163290,.7966664774136267,.9602898564975363];
  const weights=[.3626837833783620,.3137066458778873,.2223810344533745,.1012285362903763];
  function quad(f,l,h){const mid=(l+h)/2,half=(h-l)/2;let sum=0;for(let k=0;k<4;k++)sum+=weights[k]*(f(mid-half*nodes[k])+f(mid+half*nodes[k]));return half*sum;}
  // One angle bump with four clamped derivatives on both ends.
  function bump(v){
    const t=(v-low)/span;if(t<=0||t>=1)return [0,0,0,0];
    const g=t*(1-t),h=1-2*t;
    return [1024*g**5,5120*g**4*h/span,1024*(20*g**3*h*h-10*g**4)/span**2,1024*(60*g*g*h**3-120*g**3*h)/span**3];
  }
  function make(t,n=18){
    function raw(v){return balanced.profile.rate(v,v<=w?t:0);}
    const cuts=Array.from(new Set([0,w/2,w,low,high,B-w,B-w/2,B])).sort((a,b)=>a-b),x=[0];
    for(let i=1;i<cuts.length;i++){const d=cuts[i]-cuts[i-1],count=Math.max(3,Math.ceil(24*d/B));
      for(let j=1;j<=count;j++)x.push(cuts[i-1]+d*j/count);}
    const pts=[];let clock=0;
    for(let i=0;i+1<x.length;i++){
      const a=x[i],b=x[i+1],mid=(a+b)/2,half=(b-a)/2;
      for(let k=0;k<4;k++)for(const sign of [-1,1]){
        const v=mid+sign*half*nodes[k],theta=clock+quad(raw,a,v);
        pts.push([weights[k]*half,theta,bump(v)[0]]);
      }
      clock+=quad(raw,a,b);
    }
    function moment(lambda){let value=0,der=0;for(const [m,q,p] of pts){value+=m*Math.cos(q+lambda*p);der-=m*Math.sin(q+lambda*p)*p;}return [value,der];}
    let lambda=0;
    for(let j=0;j<5;j++){const [f,df]=moment(lambda);lambda-=f/df;}
    if(t===0)lambda=0;
    function jets(v){const [curv,rr]=balanced.profile.values(v,v<=w?t:0);
      if(v<=low||v>=high)return [curv,rr];
      const z=bump(v),newK=add(curv,[lambda*z[1],lambda*z[2],lambda*z[3]]);
      return [newK,div(balanced.profile.values(v,0)[0],newK)];
    }
    const profile={cuts,values:jets,rate:(v)=>raw(v)+lambda*bump(v)[1]};
    const initial=base.makeArc(t,n,profile);
    const flip=(a)=>[a[0],-a[1],a[2]];
    const innerFlat={x:initial.end,z:0,c:0,s:-1,curvature:val(0),ratio:val(1)};
    function ring(v){
      v=((v%base.period)+base.period)%base.period;
      if(v<=st)return {x:0,z:v-st/2,c:0,s:1,curvature:val(0),ratio:val(1-t)};
      if(v<st+B)return initial.ring(v);
      if(v<=2*st+B)return {...innerFlat,z:st/2-(v-st-B)};
      const backwards=B-(v-(2*st+B));
      const p=initial.ring(st+backwards);
      return {x:p.x,z:-p.z,c:-p.c,s:p.s,curvature:flip(p.curvature),ratio:flip(p.ratio)};
    }
    return {ring,lambda,zero:moment(lambda)[0],derivative:moment(lambda)[1],closure:initial.error,turn:initial.angleError,completeRangeEnd:high};
  }
  return {make,bump,end:high,begin:low,transitions:{width:high,starts:[st,base.period-high]}};
}
if(typeof module!=='undefined')module.exports=buildAsymmetricHuSection;
function certifyAsymmetricClosure(){
  function gcd(a,b){while(b!==0n){const r=a%b;a=b;b=r;}return a<0n?-a:a;}
  function rat(x,y=1n){x=BigInt(x);y=BigInt(y);if(y<0n){x=-x;y=-y;}const d=gcd(x,y);return [x/d,y/d];}
  const add=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]), mul=(a,b)=>rat(a[0]*b[0],a[1]*b[1]), div=(a,b)=>rat(a[0]*b[1],a[1]*b[0]);
  const sub=(a,b)=>add(a,rat(-b[0],b[1])),le=(a,b)=>a[0]*b[1]<=b[0]*a[1];
  const power=(a,n)=>rat(a[0]**BigInt(n),a[1]**BigInt(n)),factorial=n=>{let r=1n;for(let j=2;j<=n;j++)r*=BigInt(j);return r;};


 const one=rat(1),zero=rat(0),pi=rat(314160,100000),w=mul(rat(12,100),pi),R=rat(28,100);
 function antitail(m){
   const c=Array.from({length:2*m+1},()=>zero),B=div(rat(factorial(2*m-1)),rat(factorial(m-1)**2n));
   for(let j=0;j<=m-1;j++){
     const comb=factorial(m-1)/(factorial(j)*factorial(m-1-j));
     c[m+1+j]=mul(B,rat((j&1)?-comb:comb,(m+j)*(m+j+1)));
   }return c;
 }
 const p=antitail(4),r=antitail(8);let net=zero;
 for(let i=0;i<p.length;i++)for(let j=0;j<r.length;j++)
   net=add(net,div(mul(p[i],sub(p[j]||zero,r[j])),rat(i+j+1)));
 const upper=mul(net,div(power(w,3),power(R,2)));
 if(le(rat(381,1000000),upper))throw Error('closure debt upper');
 return {closureUpper:0.000381,upper:Number(upper[0])/Number(upper[1])};
}
