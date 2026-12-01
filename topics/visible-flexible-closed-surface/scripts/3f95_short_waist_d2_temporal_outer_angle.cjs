'use strict';

// The fitted angle is a source-to-material map. The physical field at a
// material point uses its inverse and retains the original target metric.
function cubic(x) {
  const t=Math.abs(x);
  if(t>=2)return [0,0];
  if(t>=1)return [(2-t)**3/6,-Math.sign(x)*(2-t)**2/2];
  return [2/3-t*t+t**3/2,-2*x+1.5*x*t];
}
function basis(R,M,Q,q,u,f) {
  const x=4*(q/Q-.75), a=[], b=[], ids=[];
  if(!(x>0&&x<1))return {a,b,ids};
  const y=R*x, i0=Math.max(0,Math.floor(y)-3), i1=Math.min(R-4,Math.floor(y));
  for(let i=i0;i<=i1;i++) {
    const [B,D]=cubic(y-i-2);
    for(let k=1;k<=M;k++) {
      ids.push(i*M+k-1);
      a.push(f*(4*R/Q)*D*Math.sin(k*u));
      b.push(k*B*Math.cos(k*u));
    }
  }
  return {a,b,ids};
}
function push(m,a,b) {
  const d=1+b;if(!(d>0))throw Error('folded material circle');
  const p=a/d,[e,f,g]=m;
  return [e-2*p*f+p*p*g,(f-p*g)/d,g/(d*d)];
}
function deriv(m,a,b,da,db) {
  const B=db/(1+b),A=da-a*B;
  return [-2*m[1]*A,-m[2]*A-m[1]*B,-2*m[2]*B];
}
function peak([e,f,g]) {return (Math.abs(e+g-2)+Math.hypot(e-g,2*f))/2;}
function monotonicity(R,M,c) {
  let largest=0;
  for(let i=0;i<R-3;i++) {
    let row=0;for(let k=1;k<=M;k++)row+=k*Math.abs(c[i*M+k-1]);
    largest=Math.max(largest,row);
  }
  return largest*(1+2**-45);
}
function solveBand(A,b,width) {
  const n=b.length,L=A.slice(),x=b.slice();
  for(let i=0;i<n;i++) {
    const off=i*width;let p=L[off];
    for(let k=1;k<=Math.min(i,width-1);k++)p-=L[off+k]**2;
    if(!(p>0))throw Error('nonpositive angular normal pivot');
    L[off]=Math.sqrt(p);
    for(let j=i+1;j<Math.min(n,i+width);j++) {
      const q=j*width,d=j-i;let v=L[q+d];
      for(let k=1;k<=Math.min(i,width-1-d);k++)v-=L[q+d+k]*L[off+k];
      L[q+d]=v/L[off];
    }
  }
  for(let i=0;i<n;i++){let v=x[i];for(let d=1;d<=Math.min(i,width-1);d++)v-=L[i*width+d]*x[i-d];x[i]=v/L[i*width];}
  for(let i=n-1;i>=0;i--){let v=x[i];for(let j=i+1;j<Math.min(n,i+width);j++)v-=L[j*width+j-i]*x[j];x[i]=v/L[i*width];}
  return x;
}
function at(c,s) {
  let a=0,b=0;for(let j=0;j<s.ids.length;j++){const v=c[s.ids[j]];a+=v*s.a[j];b+=v*s.b[j];}
  return [a,b];
}
function evaluate(rows,R,M,Q,c,exterior) {
  let G=exterior,where=null;
  for(const row of rows){const [q,u,f,e,x,g]=row,s=basis(R,M,Q,q,u,f),[a,b]=at(c,s);
    const val=peak(push([e,x,g],a,b));if(val>G){G=val;where={q,u};}}
  return {G,where};
}
function fit(rows,R,M,Q,c,exterior,passes=6) {
  const n=(R-3)*M,width=4*M,history=[];
  for(let pass=0;pass<passes;pass++) {
    const current=evaluate(rows,R,M,Q,c,exterior),mat=new Float64Array(n*width),rhs=new Float64Array(n);
    let wt=0;
    for(const row of rows) {
      const [q,u,f,e,x,g]=row,s=basis(R,M,Q,q,u,f),[a,b]=at(c,s);
      const m=push([e,x,g],a,b),d=[m[0]-1,Math.SQRT2*m[1],m[2]-1];
      const weight=.008+.992*(peak(m)/current.G)**10;
      const J=s.ids.map((_,i)=>{const v=deriv(m,a,b,s.a[i],s.b[i]);v[1]*=Math.SQRT2;return v;});
      wt+=weight;
      for(let i=0;i<s.ids.length;i++){
        const k=s.ids[i],z=J[i];rhs[k]-=weight*(z[0]*d[0]+z[1]*d[1]+z[2]*d[2]);
        for(let j=0;j<=i;j++){const v=J[j];mat[k*width+k-s.ids[j]]+=weight*(z[0]*v[0]+z[1]*v[1]+z[2]*v[2]);}
      }
    }
    for(let i=0;i<n;i++)mat[i*width]+=.0003*wt*(1+((i%M+1)*.1)**4);
    const direction=solveBand(mat,rhs,width);let best=null;
    for(const scale of [1,.75,.5,.25,.125,.0625]) {
      const trial=c.map((v,i)=>v+scale*direction[i]),du=monotonicity(R,M,trial);
      if(du>=.45)continue;
      const score=evaluate(rows,R,M,Q,trial,exterior);
      if(score.G<current.G&&(!best||score.G<best.score.G))best={trial,scale,score,du};
    }
    history.push({old:current,selected:best&&{scale:best.scale,...best.score,du:best.du},sites:rows.length});
    if(!best)break;
    c=best.trial;
  }
  return {controls:c,history};
}
function fixture(){
  const rows=[],Q=3,R=8,M=4,reference=Array((R-3)*M).fill(0);
  for(let i=0;i<reference.length;i++)reference[i]=.0021*Math.sin(1.438*i);
  let err=0;
  for(let i=1;i<35;i++)for(let j=0;j<48;j++){
    const q=Q*(.75+.25*i/35),u=(j+.13)*2*Math.PI/48,f=1.65+.12*Math.cos(q),s=basis(R,M,Q,q,u,f),[a,b]=at(reference,s);
    const m=[1+a*a,a*(1+b),(1+b)**2]; rows.push([q,u,f,...m]);
    const da=.47,db=-.3,h=2**-18,v=push(m,0.33,.071),dv=deriv(v,.33,.071,da,db);
    const l=push(m,.33-h*da,.071-h*db),r=push(m,.33+h*da,.071+h*db);
    err=Math.max(err,...dv.map((x,k)=>Math.abs(x-(r[k]-l[k])/(2*h))));
  }
  const z=fit(rows,R,M,Q,reference.map(()=>0),0,6);
  const peak=evaluate(rows,R,M,Q,z.controls,0).G;
  if(err>5e-10||peak>3e-7)throw Error('independent angular pullback or recovery failed: '+[err,peak]);
  return {sites:rows.length,initial:z.history[0].old.G,final:peak,differentialError:err};
}
module.exports={basis,push,deriv,peak,monotonicity,evaluate,fit,fixture};
