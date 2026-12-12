// All material v coordinates in this file are true initial sectional arclength.
const huGroove = (() => {
  const a=.28, half=.032, fraction=.30, elbow=.997/.31;
  const bend=Math.PI*a/(1-fraction), straight=2*half, period=2*(bend+straight);
  const nodes=[.1834346424956498,.5255324099163290,.7966664774136267,.9602898564975363];
  const weights=[.3626837833783620,.3137066458778873,.2223810344533745,.1012285362903763];
  function quad(f,lo,hi){
    const mid=(lo+hi)/2,d=(hi-lo)/2;let sum=0;
    for(let i=0;i<nodes.length;i++)sum+=weights[i]*(f(mid-d*nodes[i])+f(mid+d*nodes[i]));
    return d*sum;
  }
  const val=x=>[x,0,0],add=(x,y)=>x.map((z,i)=>z+y[i]),neg=x=>x.map(v=>-v);
  const scale=(x,t)=>x.map(v=>v*t),sub=(x,y)=>add(x,neg(y));
  const mul=(x,y)=>[x[0]*y[0],x[1]*y[0]+x[0]*y[1],x[2]*y[0]+2*x[1]*y[1]+x[0]*y[2]];
  const inv=x=>[1/x[0],-x[1]/x[0]**2,2*x[1]**2/x[0]**3-x[2]/x[0]**2];
  const div=(x,y)=>mul(x,inv(y));
  function pow(x,n){let out=val(1);for(let j=0;j<n;j++)out=mul(out,x);return out;}
  function choose(n,k){let z=1;for(let i=1;i<=k;i++)z=z*(n-i+1)/i;return z;}
  function tail(m,q){
    let r=val(0);
    for(let j=0;j<m;j++)r=add(r,scale(mul(pow(q,j),pow(sub(val(1),q),m-1-j)),choose(2*m-1,m+j)));
    return r;
  }
  // S_8/S_4 is evaluated after cancelling the common fourth-order zero.
  function ramps(v){
    if(v<0||v>bend)return [val(0),val(0),val(0)];
    let q=v/bend, d=1/(fraction*bend);
    if(q>=fraction&&q<=1-fraction)return [val(1),val(1),val(1)];
    if(q>1-fraction){q=1-q;d=-d;}
    const x=[q/fraction,d,0],a4=tail(4,x),a8=tail(8,x),p4=pow(x,4);
    return [mul(mul(p4,p4),a8),mul(p4,a4),mul(p4,div(a8,a4))];
  }
  function raw(v,t){
    const [old,last,ratio]=ramps(v);
    if(t===1)return last[0]/a;
    return old[0]/(a*((1-t)+t*ratio[0]));
  }
  function subdivisions(n){const b=[0,fraction*bend,(1-fraction)*bend,bend];const x=[0];
    for(let j=0;j<3;j++){const nn=Math.max(2,Math.ceil(n*(b[j+1]-b[j])/bend));
      for(let i=1;i<=nn;i++)x.push(i===nn?b[j+1]:b[j]+(b[j+1]-b[j])*i/nn);}
    return x;
  }
  function makeArc(t,n,profile=null){
    const x=profile?Array.from(new Set([...subdivisions(n),...profile.cuts])).sort((a,b)=>a-b):subdivisions(n);
    const rate=profile?u=>profile.rate(u,t):u=>raw(u,t);
    const k=Array.from({length:x.length-1},(_,i)=>quad(rate,x[i],x[i+1]));
    const C=profile?1:Math.PI/k.reduce((a,b)=>a+b),angle=[0],px=[0],pz=[0];
    for(let i=0;i<k.length;i++){
      const th=u=>angle[i]+C*quad(rate,x[i],u);
      px.push(px[i]-quad(u=>Math.sin(th(u)),x[i],x[i+1]));
      pz.push(pz[i]+quad(u=>Math.cos(th(u)),x[i],x[i+1]));
      angle.push(angle[i]+C*k[i]);
    }
    function at(v){
      let i=0,j=x.length-1;while(j-i>1){const m=(i+j)>>1;if(x[m]<=v)i=m;else j=m;}
      const th=u=>angle[i]+C*quad(rate,x[i],u);
      let kk,ratioJet;
      if(profile){[kk,ratioJet]=profile.values(v,t);}
      else {const [old,last,ratio]=ramps(v);ratioJet=scale(add(val(1-t),scale(ratio,t)),1/C);
        kk=t===1?scale(last,C/a):scale(div(old,add(val(1-t),scale(ratio,t))),C/a);}
      const az=angle[i]+C*quad(rate,x[i],v);
      return {x:px[i]-quad(u=>Math.sin(th(u)),x[i],v),z:pz[i]+quad(u=>Math.cos(th(u)),x[i],v),
        c:-Math.sin(az),s:Math.cos(az),curvature:kk,ratio:ratioJet};
    }
    const end=px.at(-1);
    function ring(v){
      v=((v%period)+period)%period;
      if(v<=straight)return {x:0,z:v-half,c:0,s:1,curvature:val(0),ratio:val((1-t)/C)};
      v-=straight;
      if(v<=bend){const p=at(v);p.z+=half;return p;}
      v-=bend;
      if(v<=straight)return {x:end,z:half-v,c:0,s:-1,curvature:val(0),ratio:val((1-t)/C)};
      const p=at(v-straight);return {x:end-p.x,z:-half-p.z,c:-p.c,s:-p.s,curvature:p.curvature,ratio:p.ratio};
    }
    return {ring,C,end,error:Math.abs(pz.at(-1)),angleError:Math.abs(angle.at(-1)-Math.PI)};
  }
  function coefficients(z,k){
    // (-1)^i/(2i+k)!, k=0,1,2 for cos, sinc and cosc.
    let c=k===2?.5:1;const terms=[c];
    for(let i=1;i<=17;i++){c=-c/((2*i+k)*(2*i+k-1));terms.push(c);}
    let p=val(terms.pop());
    while(terms.length)p=add(mul(p,z),val(terms.pop()));
    return p;
  }
  function geometry(old,section){
    function tangent(p){
      return [[p.c,-p.s*p.curvature[0],-p.c*p.curvature[0]**2-p.s*p.curvature[1]],
              [p.s,p.c*p.curvature[0],-p.s*p.curvature[0]**2+p.c*p.curvature[1]]];
    }
    const oldT=tangent(old),T=tangent(section),N=[neg(T[1]),T[0]];
    const J=[1-elbow*old.x,-elbow*old.c,elbow*old.s*old.curvature[0]];
    const Jp=scale(oldT[0],-elbow),oldNx=neg(oldT[1]);
    const W=T.map((tv,i)=>add(neg(mul(mul(J,Jp),tv)),scale(mul(mul(mul(J,section.ratio),oldNx),N[i]),elbow)));
    const A=div(add(mul(W[0],W[0]),mul(W[1],W[1])),mul(J,J));
    const Y=[[section.x,section.c,-section.s*section.curvature[0]],[section.z,section.s,section.c*section.curvature[0]]];
    return {J:J[0],Jjet:J,W,Y,T,N,curvature:section.curvature[0],at(s){
      const z=scale(A,s*s),si=coefficients(z,1),co=coefficients(z,0),cc=coefficients(z,2);
      const pos=[scale(mul(J,si),s),...Y.map((v,i)=>add(v,scale(mul(cc,W[i]),s*s)))];
      const ds=[mul(J,co),...W.map(v=>scale(mul(si,v),s))];
      const dss=[scale(mul(mul(J,A),si),-s),...W.map(v=>mul(co,v))];
      return [pos.map(x=>x[0]),ds.map(x=>x[0]),pos.map(x=>x[1]),dss.map(x=>x[0]),ds.map(x=>x[1]),pos.map(x=>x[2]),dss.map(x=>x[1])];
    }};
  }
  const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
  const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
  function price(g,s){
    const [p,x,y,xx,xy,yy]=g.at(s),E=dot(x,x),F=dot(x,y),G=dot(y,y),J=g.J;
    const x0=E/J**2-1,y0=G-1,f=F/J;
    const gram=(Math.abs(x0+y0)+Math.hypot(x0-y0,2*f))/2;
    const raw=cross(x,y),len=Math.hypot(...raw),N=raw.map(v=>v/len);
    const b=dot(xx,N),c=dot(xy,N),d=dot(yy,N),det=len*len;
    const tr=(G*b+E*d-2*F*c)/det,kg=(b*d-c*c)/det;
    return [gram,.270259*(Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-4*kg)))/2,Math.abs(x0)];
  }
  function scan(nv,times,widths){
    const old=makeArc(0,13),out=widths.map(()=>[0,0,0]),clock=[];
    const samples=[0,straight,straight+bend,2*straight+bend];
    for(let i=0;i<nv;i++)samples.push(period*(i+.3527)/nv);
    for(const v of [0,fraction,1-fraction,1]){
      samples.push(straight+v*bend,2*straight+bend+v*bend);
    }
    const before=samples.map(v=>old.ring(v));let ringError=0;
    for(const t of times){
      const sec=makeArc(t,13);clock.push([t,sec.C,(1-t)/sec.C]);ringError=Math.max(ringError,sec.error,sec.angleError);
      samples.forEach((v,i)=>{let g=geometry(before[i],sec.ring(v));
        widths.forEach((s,j)=>{const cost=price(g,s);for(let k=0;k<3;k++)out[j][k]=Math.max(out[j][k],cost[k]);});
      });
    }
    return {widths:widths.map((s,i)=>[s,...out[i]]),clock,ringError};
  }
  return {makeArc,geometry,price,scan,period,bend,straight,elbow,jet:{val,add,sub,mul,div,scale,coefficients}};
})();
function certifyHuGrooveCentralRates(){
  // Both beta distribution functions have exact denominator 1024^15.
  const N=1024n,common=N**15n;
  function choose(n,k){let b=1n;for(let i=1;i<=k;i++)b=b*BigInt(n-i+1)/BigInt(i);return b;}
  function numerator(m,i){
    let b=0n;const n=2*m-1;
    for(let j=m;j<=n;j++)b+=choose(n,j)*i**BigInt(j)*(N-i)**BigInt(n-j);
    return b*N**BigInt(15-n);
  }
  let lower=0n;
  for(let i=0n;i<N;i++){
    const a=numerator(8,i),b=numerator(4,i);lower+=a<b?a:b;
    if(2n*i>=N&&200n*numerator(8,i+1n)>=223n*b)throw Error('curvature ratio exceeds 1.115');
  }
  if(100n*lower<=48n*common*N)throw Error('the lower integral is at most .48');
  return {jointBendIntegralLower:.48,oldToTerminalCurvatureRatioUpper:1.115};
}
if (typeof module!=="undefined") module.exports=huGroove;
if (typeof module!=="undefined"&&require.main===module) {
  const times=Array.from({length:21},(_,i)=>i/20);
  console.log(certifyHuGrooveCentralRates());
  console.log(JSON.stringify(huGroove.scan(480,times,[0,.00025,.001,.0025,.005,.01,.025,.05,.1,.2,.4]),null,2));
}