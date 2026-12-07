'use strict';
/** Fixed rotational metric from a signed optical curvature profile B(tau).
 * U(tau) is the integral of B. Then r=r0 exp(-int tanh U), ds=r d tau,
 * z'=r sech U, r_s=-tanh U and r_ss=-(1-tanh(U)^2) B/r.
 * The Gaussian quadratures below evaluate these same quantities. The step
 * limits quadrature-cell size and does not enter the metric definition.
 * The optional polar coefficients set H(v^2) in lambda=ell exp(H)/(1+a v^2).
 */
function opticalProfile(w){
 const lens=w.layers,B=w.signs,ramp=w.ramp??.035,loc=[],widths=[];
 if(!lens.length||B.length!==lens.length||!(w.waist_perimeter_radius>0)||
    !(ramp>0)||lens.some(v=>!(v>0))||!B.every(Number.isFinite))throw Error('invalid optical word');
 let sum=0;
 for(let i=0;i<lens.length;i++){
  sum+=lens[i];loc.push(sum);widths.push(Math.min(ramp,.3*lens[i],.3*(lens[i+1]||.1)));
 }
 function move(t){
  let u=B[0]*t,b=B[0];
  for(let i=0;i<lens.length;i++){
   const h=widths[i],d=t-(loc[i]-h),k=(B[i+1]??1)-B[i],v=d/(2*h);
   if(v<=0)continue;
   if(v>=1){b+=k;u+=k*(d-h);}
   else{b+=k*v*v*(3-2*v);u+=k*2*h*v**3*(1-v/2);}
  }
  return [u,b];
 }
 return {move,total:sum+widths.at(-1)};
}
function polarProfile(R,p,c){
 const a=(1-p)/(1+p),ell=R*(1+a),h=c[3]||0;
 return {metric(t){
  const s=1-t,z=1+a*t,A=c[0]+c[1]*t+c[2]*t*t,B=c[1]+2*c[2]*t,C=2*c[2];
  const H=A*s**3+h*s*s,Hp=B*s**3-3*A*s*s-2*h*s,Hpp=C*s**3-6*B*s*s+6*A*s+2*h;
  const la=ell*Math.exp(H)/z,f=-a/z+Hp,ff=a*a/(z*z)+Hpp,ar=Math.sqrt(-4*f*(1+t*f));
  return [la,2*t*f,ar,-4*(f+t*ff)/(la*la),-2*(ff*(1+2*t*f)+f*f)/ar];
 }};
}
function integralMetric(w,step=.055){
 if(!(step>0&&Number.isFinite(step)))throw Error('positive quadrature step required');
 const {move,total}=opticalProfile(w),rs=w.waist_perimeter_radius;
 const N=[.09501250983763744,.2816035507792589,.4580167776572274,.6178762444026438,.755404408355003,.8656312023878318,.9445750230732326,.9894009349916499];
 const W=[.1894506104550685,.1826034150449236,.16915651939500254,.14959598881657674,.12462897125553387,.09515851168249278,.06225352393864789,.027152459411754095];
 function quad(f,a,b){const h=(b-a)/2,m=(a+b)/2;let v=0;for(let i=0;i<N.length;i++)v+=W[i]*(f(m-h*N[i])+f(m+h*N[i]));return h*v;}
 let end=0;const knots=[0,total];
 w.layers.forEach((h,i)=>{end+=h;const d=Math.min(w.ramp??.035,.3*h,.3*(w.layers[i+1]||.1));knots.push(end-d,end,end+d);});
 knots.sort((a,b)=>a-b);const edges=[0];for(let i=1;i<knots.length;i++){
  const a=edges.at(-1),b=knots[i],n=Math.ceil((b-a)/step);for(let k=1;k<=n;k++)edges.push(a+(b-a)*k/n);}
 const states=[[rs,0,0]];
 function local(i,t){const a=edges[i],[r,s,z]=states[i],rr=t=>r*Math.exp(-quad(x=>Math.tanh(move(x)[0]),a,t));
  return [rr(t),s+quad(rr,a,t),z+quad(x=>rr(x)/Math.cosh(move(x)[0]),a,t)];}
 for(let i=0;i+1<edges.length;i++)states.push(local(i,edges[i+1]));
 const [R,E]=states.at(-1),p=Math.tanh(move(total)[0]);
 function bracket(a,target,fn){let l=0,h=a.length-1;while(h-l>1){const m=(l+h)>>1;if(fn(a[m])>target)h=m;else l=m;}return l;}
 const cache=new Map();
 function at(x){if(cache.has(x))return cache.get(x);const s=E*Math.max(0,Math.min(x,1)),i=bracket(states,s,row=>row[1]),a=edges[i],b=edges[i+1];let t=a+(b-a)*(s-states[i][1])/(states[i+1][1]-states[i][1]),v;
  for(let k=0;k<3;k++){v=local(i,t);t=Math.max(a,Math.min(b,t+(s-v[1])/v[0]));}
  v=local(i,t);const [u,B]=move(t),p=Math.tanh(u),r=v[0],z=v[2],val=[r,p,(1-p*p)*B/(r*r)],out={r,p,B,z,t,r_s:-p,r_ss:-(1-p*p)*B/r,K:val[2],val};cache.set(x,out);return out;}
 const kn=Array.from(new Set(knots.map(t=>local(bracket(edges,t,v=>v),t)[1]/E))).sort((a,b)=>a-b);
 return {val:x=>at(x).val,at,E,rs,L:E,st:0,kn,port:polarProfile(R,p,w.polar_profile||[0,0,0,0]),tip:{R,p},move,nodes:edges,vals:states,total,knots:kn};}

module.exports={integralMetric,opticalProfile};
