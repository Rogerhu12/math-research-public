// Initial R1285 infinitesimal bending with its original arclength and four exact mark velocities.
// Every transverse row is evaluated on a single world field W=uT-w_v R+wD.
function markedTubeLinearTest(design) {
  const {k,m,warp,train,audit}=design, rho=.4, tau=2*Math.PI;
  const poleX=[0,-0.01499615366152999,-1.0643251326566034e-17,0.000001347932574750165,-1.716653439768715e-17,9.652293958319531e-10,-2.5948571994819737e-17,9.431353629208808e-13,-2.6852073805224325e-17,5.449922920360468e-16,-2.2244214572160932e-17,9.197648429918695e-18,0], poleY=[-1.5666661828299056,9.25185853854297e-17,-0.00008515596715049274,5.181040781584063e-16,-3.1725675401587474e-8,8.049116928532385e-16,-2.991883646107528e-11,-8.095376221225099e-16,-2.7885101635168514e-14,-8.881784197001252e-16,-6.106226635438361e-16,2.5905203907920316e-16,-5.551115123125783e-17];
  // The frozen 24-station characteristic solve supplied these odd/even interpolants.
  function poleAt(q) {
    let x=0,y=0,xq=0,yq=0;
    for(let j=0;j<poleX.length;j++){
      const c=Math.cos(2*j*q),s=Math.sin(2*j*q);
      x+=poleX[j]*s;y+=poleY[j]*c;xq+=2*j*poleX[j]*c;yq-=2*j*poleY[j]*s;
    }
    const amp=Math.exp(y),a=amp*Math.cos(x),b=amp*Math.sin(x);
    return [a,b,a*yq-b*xq,b*yq+a*xq];
  }
  function chart(q,v) {
    const cv=Math.cos(v),sv=Math.sin(v),cq=Math.cos(2*q),sq=Math.sin(2*q);
    const h=.01*cq,hq=-.02*sq,J=Math.hypot(1,h),P=.5*Math.asin(.01*sq/Math.sqrt(1.0001));
    const c=Math.cos(v-P),t=Math.sin(v-P),K=c/(J*J)+hq*t/(J**3),D=-t/(J*J)+hq*c/(J**3),H=1-rho*K;
    const [a,b,ap,bp]=poleAt(q);
    const x=cv-a,y=sv-b,den=x*x+y*y,theta=2*Math.atan2(y,x)-v;
    const tv=(1-a*a-b*b)/den,tq=-2*(bp*x-ap*y)/den;
    const seedU=rho*h*cv/J,seedUq=rho*hq*cv/(J**3),seedUv=-rho*h*sv/J;
    const seedW=rho/J,seedWq=-rho*h*hq/(J**3);
    return {K,D,H,J,tv,tq,theta,seedU,seedUq,seedUv,seedW,seedWq};
  }
  // Angular functions respectively give free coefficients or the exact homogeneous mark constraints.
  function angular(theta) {
    const modes=[[1,0]], uc=[],wc=[];
    const cos=[],sin=[];
    for(let j=0;j<=m;j++){cos[j]=Math.cos(j*theta);sin[j]=Math.sin(j*theta);}
    for(let j=1;j<=m;j++){
      const C=[cos[j],-j*sin[j]],S=[sin[j],j*cos[j]];
      modes.push(C,S);uc.push(S);
      if(j>=2) {
        const e=j%2, corr=[cos[j]-cos[e],-j*sin[j]+e*sin[e]];
        uc.push(corr);wc.push(corr);
      }
      if(j>=3){const e=j%2?1:2;wc.push([sin[j]-j*sin[e]/e,j*(cos[j]-cos[e])]);}
    }
    return {modes,uc,wc};
  }
  function all(q,v) {
    const c=chart(q,v),A=angular(c.theta),Q=[[1,0]],col=[];
    for(let l=1;l<=k;l++){
      Q.push([Math.sin(2*l*q),2*l*Math.cos(2*l*q)],[Math.cos(2*l*q)-1,-2*l*Math.sin(2*l*q)]);
    }
    const seed=[c.seedUv/rho+c.D*c.seedU/c.H+c.seedWq/(c.J*c.H),
      2*(c.seedUq/c.J-c.D*c.seedW)/c.H];
    for(let p=0;p<Q.length;p++)for(let f=0;f<=1;f++) {
      const list=p===0?(f?A.wc:A.uc):A.modes;
      for(const [g,gt] of list) {
        const val=Q[p][0]*g,vder=Q[p][0]*gt*c.tv,sder=(Q[p][1]*g+Q[p][0]*gt*c.tq)/c.J;
        if(f===0)col.push([vder/rho+c.D*val/c.H,2*sder/c.H,val,0]);
        else col.push([sder/c.H,2*(c.K*vder-c.D*val)/c.H,0,val]);
      }
    }
    return {seed,col,c};
  }
  function system(Q,V,oq,ov) {
    const count=2*Q*V,n=all(0,0).col.length;
    const cols=Array.from({length:n},()=>new Float64Array(count)),rhs=new Float64Array(count);
    for(let i=0;i<Q;i++)for(let j=0;j<V;j++){
      const h=all(Math.PI*(i+oq)/Q,tau*(j+ov)/V),r=2*(i*V+j);
      rhs[r]=-h.seed[0];rhs[r+1]=-h.seed[1];
      for(let l=0;l<n;l++){cols[l][r]=h.col[l][0];cols[l][r+1]=h.col[l][1];}
    }
    return {cols,rhs};
  }
  // Column-scaled, column-pivoted Householder least squares. Report numerical rank and pivot.
  function solve({cols,rhs}) {
    const n=cols.length,M=rhs.length,perm=Array.from({length:n},(_,i)=>i);
    function squared(a,start){let z=0;for(let i=start;i<M;i++)z+=a[i]*a[i];return z;}
    const scale=cols.map(a=>Math.sqrt(squared(a,0)));
    for(let l=0;l<n;l++)if(scale[l])for(let i=0;i<M;i++)cols[l][i]/=scale[l];
    let rank=0,minPivot=Infinity;
    for(let j=0;j<n;j++){
      let pivot=j,best=-1;for(let z=j;z<n;z++){const e=squared(cols[z],j);if(e>best){best=e;pivot=z;}}
      if(best<1e-22)break;
      [cols[j],cols[pivot]]=[cols[pivot],cols[j]];[perm[j],perm[pivot]]=[perm[pivot],perm[j]];
      const a=cols[j],norm=Math.sqrt(best),alpha=a[j]>=0?-norm:norm;
      const v0=a[j]-alpha,beta=-1/(alpha*v0);
      function reflect(b){let dot=v0*b[j];for(let i=j+1;i<M;i++)dot+=a[i]*b[i];
        const factor=beta*dot;b[j]-=factor*v0;for(let i=j+1;i<M;i++)b[i]-=factor*a[i];}
      for(let z=j+1;z<n;z++)reflect(cols[z]);reflect(rhs);
      a[j]=alpha;rank++;minPivot=Math.min(minPivot,norm);
    }
    const temp=new Float64Array(n),answer=new Float64Array(n);
    for(let i=rank-1;i>=0;i--){let x=rhs[i];for(let j=i+1;j<rank;j++)x-=cols[j][i]*temp[j];temp[i]=x/cols[i][i];}
    for(let i=0;i<rank;i++)answer[perm[i]]=temp[i]/scale[perm[i]];
    return {answer,rank,minPivot};
  }
  const fit=solve(system(...train));
  function evaluate(q,v) {
    const h=all(q,v);let [mix,ss]=h.seed,u=h.c.seedU,w=h.c.seedW;
    for(let j=0;j<h.col.length;j++) {
      const a=fit.answer[j],c=h.col[j];mix+=a*c[0];ss+=a*c[1];u+=a*c[2];w+=a*c[3];
    }
    return {mix,ss,u,w};
  }
  function measure(Q,V,oq,ov) {
    let sq=0,peak=0,mixed=0,ss=0;
    for(let i=0;i<Q;i++)for(let j=0;j<V;j++) {
      const a=evaluate(Math.PI*(i+oq)/Q,tau*(j+ov)/V);
      sq+=a.mix*a.mix+a.ss*a.ss;mixed=Math.max(mixed,Math.abs(a.mix));ss=Math.max(ss,Math.abs(a.ss));
      peak=Math.max(peak,(Math.abs(a.ss)+Math.hypot(a.ss,2*a.mix))/2);
    }
    return {rms:Math.sqrt(sq/(Q*V)),peak,mixed,ss};
  }
  let tail=0;
  for(const q of [.37,.93,1.71,2.29]) {
    const vals=Array.from({length:257},(_,j)=>evaluate(q,tau*j/257));
    for(let l=m+3;l<=m+9;l++)for(const f of ["u","w"]) {
      let re=0,im=0;for(let j=0;j<257;j++){const v=tau*j/257;re+=vals[j][f]*Math.cos(l*v);im-=vals[j][f]*Math.sin(l*v);}
      tail=Math.max(tail,Math.hypot(re,im)/257);
    }
  }
  return {k,m,warp,unknowns:fit.answer.length,rank:fit.rank,minPivot:fit.minPivot,
    train:measure(...train),audit:measure(...audit),tailBeyondBasis:tail,word:Array.from(fit.answer)};
}
const designs=[
 {k:3,m:5,warp:true,train:[23,41,.23,.31],audit:[47,97,.43,.17]},
 {k:5,m:8,warp:true,train:[29,59,.23,.31],audit:[61,127,.43,.17]},
 {k:7,m:11,warp:true,train:[37,79,.23,.31],audit:[79,173,.43,.17]}
];
const result=designs.map(markedTubeLinearTest);
process.stdout.write(JSON.stringify(result.map(({word,...x})=>x))+"\n");
if(process.argv[2])require("node:fs").writeFileSync(process.argv[2],JSON.stringify(result.map(x=>x.word)));
