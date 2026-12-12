// The two straight faces impose different physical longitudinal curvatures.
function buildAsymmetricHuSection(base,balanced){
  const B=base.bend,st=base.straight,w=.30*B;
  const low=.32*B,high=.64*B,span=high-low;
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
      return [newK,div(val(1/.28),newK)];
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