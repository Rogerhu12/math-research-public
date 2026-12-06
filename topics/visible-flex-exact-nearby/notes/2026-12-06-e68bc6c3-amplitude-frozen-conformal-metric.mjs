/* Floating evaluator of an explicitly defined continuous metric. Hexadecimal
 * inputs are the dyadic coefficients in the mathematical definition. The
 * primitives defining log(w) there are exact integrals. This observer uses
 * split Gauss quadrature and does not certify a numerical enclosure.
 */
const b64real=s=>{const a=new DataView(new ArrayBuffer(8));a.setBigUint64(0,BigInt('0x'+s),false);return a.getFloat64(0,false);};
function step(t,l,h){
 if(t<=l)return [0,0];if(t>=h)return [1,0];const x=(t-l)/(h-l),v=1/x-1/(1-x),q=Math.exp(-Math.abs(v)),s=v>=0?q/(1+q):1/(1+q);
 return [s,q/(1+q)**2*(1/(x*x)+1/(1-x)**2)/(h-l)];
}
function repair(t){
 const s=(t-.02732)/.001;if(Math.abs(s)>=1)return [0,0,0];
 const y=1/(1-s*s),v=Math.exp(1-y),l=-2*s*y*y,lp=-2*y*y-8*s*s*y*y*y;
 return [1.1e-10*v,1.1e-7*v*l,.00011*v*(l*l+lp)];
}
function northCap(s){
 const alpha=.835,beta=-.3975,as=.835/2,b=1-as,u=.75,y=as+b*Math.cosh(2*s)+u*Math.sinh(2*s),x=1/Math.sqrt(y),U=-(b*Math.sinh(2*s)+u*Math.cosh(2*s))/y,k=alpha/y+2*beta/(y*y);return {u:U,k,x};}
function chart(spec){
 const P=spec.knots.map(row=>row.map(b64real)),d=P.map(p=>p[3]),n=P.length-1,seam=spec.seam,te=P[n][0],ss=P[seam][0],left=spec.weakLeft,B=spec.bump.map(b64real),h=.998,vs=Math.sqrt(1-h*h),bs=Math.atanh(vs),bf=Math.acosh(Math.exp(4)/h);
 const poly=P.slice(0,-1).map((p,i)=>{let [t,a,v]=p,[tt,aa,vv]=P[i+1],H=tt-t,b=v*H,c=3*(aa-a)-2*b-vv*H,e=-2*(aa-a)+b+vv*H;return z=>{let f=(z-t)/H;return [a+f*(b+f*(c+f*e)),(b+f*(2*c+3*f*e))/H];};});
 const low=t=>{let u=Math.tanh(bs-t);return [u,u*u-1];},high=t=>{let r=northCap(t-te);return [r.u,-r.k];};
 function blend(z,l,h,L,U){const [s,ds]=step(z,l,h);if(z<=l)return L(z);if(z>=h)return U(z);const a=L(z),b=U(z);return [a[0]+s*(b[0]-a[0]),a[1]+s*(b[1]-a[1])+ds*(b[0]-a[0])];}
 function value(t){if(t<=0)return low(t);if(t>=te)return high(t);let lo=0,hi=n;while(hi-lo>1){let j=(lo+hi)>>1;if(P[j][0]<=t)lo=j;else hi=j;}const i=lo,a=P[i][0],b=P[i+1][0];let v;
 if(i===seam&&t<a+d[i])v=left?blend(t,a+.2*d[i],a+d[i],poly[i-1],poly[i]):poly[i](t);
 else if(i+1===seam&&t>b-d[i+1])v=left?poly[i](t):blend(t,b-d[i+1],b-.2*d[i+1],poly[i],poly[i+1]);
 else if(t<a+d[i])v=i?blend(t,a-d[i],a+d[i],poly[i-1],poly[i]):blend(t,a,a+d[i],low,poly[i]);
 else if(t>b-d[i+1])v=i+1<n?blend(t,b-d[i+1],b+d[i+1],poly[i],poly[i+1]):blend(t,b-d[i+1],b,poly[i],high);
 else v=poly[i](t);
 if(t>B[0]&&t<B[1]){const p=(t-B[0])/(B[1]-B[0]),u=Math.exp(4-1/(p*(1-p))),du=u*(1-2*p)/((B[1]-B[0])*p*p*(1-p)**2);v=[v[0]-B[2]*u,v[1]-B[2]*du];}
 return v;}
 const cuts=[0,te,B[0],B[1],ss-.2*d[seam],ss+.2*d[seam]];for(const p of P)for(const x of [p[0]-p[3],p[0],p[0]+p[3]])if(x>=0&&x<=te)cuts.push(x);
 return {value,cuts,te,ss,bs,bf,h};}
const gx=[.09501250983763744,.2816035507792589,.4580167776572274,.6178762444026438,.755404408355003,.8656312023878318,.9445750230732326,.9894009349916499];
const gw=[.1894506104550685,.1826034150449236,.16915651939500254,.14959598881657673,.12462897125553387,.09515851168249278,.06225352393864789,.027152459411754096];
function gauss16(f,a,b){const h=(b-a)/2,m=(a+b)/2;let s=0;for(let j=0;j<8;j++)s+=gw[j]*(f(m-h*gx[j])+f(m+h*gx[j]));return h*s;}
function primitive(f,cuts){const tab=[0],area=(a,b)=>gauss16(f,a,(a+b)/2)+gauss16(f,(a+b)/2,b);
 for(let j=0;j<cuts.length-1;j++)tab.push(tab[j]+area(cuts[j],cuts[j+1]));return x=>{if(x<=cuts[0])return 0;if(x>=cuts.at(-1))return tab.at(-1);let l=0,r=cuts.length-1;while(r-l>1){let j=(l+r)>>1;if(cuts[j]<=x)l=j;else r=j;}return tab[l]+area(cuts[l],x);};}
/** Time t for mid(t) starts at the southern w=1 join; time tau for at(tau) starts at the southern artificial cut.
 * eta scales the exact secant column. Optional (lambda, logBump(t)) adds an exact log(w) control.
 * logBump must be supported strictly inside (0,tEnd) and return [h,h',h''].
 */
export function createFrozenMetric(data,{eta=0,lambda=0,logBump=()=>[0,0,0]}={}){
 const base=chart(data),lo=chart(data.amplitude.minus),hi=chart(data.amplitude.plus),T=base.te,ts=base.bf-base.bs;
 function column(t){if(t<=1/64||t>=17/8)return [0,0];const [a,ap]=step(t,1/64,1/16),[b,bp]=step(t,2,17/8),w=a*(1-b),dw=ap*(1-b)-a*bp,L=lo.value(t),H=hi.value(t);return [(H[0]-L[0])*16384*w,16384*(dw*(H[0]-L[0])+w*(H[1]-L[1]))];}
 const cuts=Array.from(new Set(base.cuts.concat(lo.cuts,hi.cuts,[1/64,1/16,2,17/8]).filter(x=>x>=0&&x<=T))).sort((a,b)=>a-b),prim=primitive(t=>base.value(t)[0],cuts),dc=primitive(t=>column(t)[0],cuts),logW=prim(T)+eta*dc(T),W=Math.exp(logW);
 function mid(t){if(t<0){const v=base.bs-t,r=Math.tanh(v);return {w:1/(base.h*Math.cosh(v)),u:r,k:1/Math.cosh(v)**2,dEta:[0,0,0]};}
 if(t>=T){const p=northCap(t-T);return {w:W*p.x,u:p.u,k:p.k,dEta:[dc(T),0,0]};}
 const a=base.value(t),d=column(t),b=logBump(t),g=dc(t),q=repair(t);return {w:Math.exp(prim(t)+eta*g+q[0]+lambda*b[0]),u:a[0]+eta*d[0]+q[1]+lambda*b[1],k:-a[1]-eta*d[1]-q[2]-lambda*b[2],dEta:[g,d[0],-d[1]]};}
 function wrapMesh(ref){let R=[],offset=0,ends=[0,ts,ts+base.ss,ts+T,ts+T+5.2];for(let j=0;j<4;j++){let slices=ref.R.slice(offset,offset+ref.group[j]),weights=slices.map(r=>r.dt),scale=(ends[j+1]-ends[j])/weights.reduce((a,b)=>a+b,0),t=ends[j];for(let i=0;i<slices.length;i++){let start=t,dt=i===slices.length-1?ends[j+1]-t:weights[i]*scale;t+=dt;const at=f=>({...mid(start+f*dt-ts),dt});let m=at(.5);m.at=at;R.push(m);}offset+=slices.length;}return {...ref,R};}
 return {mid,at:tau=>mid(tau-ts),column,wrapMesh,southJoin:ts,northJoin:ts+T,negativeReferenceSeam:ts+base.ss,tEnd:T,northW:W,logWMass:logW,amplitudeMass:dc(T),pieceBreaks:cuts};
}
