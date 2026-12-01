'use strict';

// Reproduce the across-seam chart from a fixed three-coordinate finite parent.
// Native target factors are enclosed separately in the original R395 sources.
// This program evaluates smooth nonlinear chart proposals on finite grids.
const fs=require('node:fs');
const path=require('node:path');
const crypto=require('node:crypto');
const F=require('./3f95_short_waist_d2_prefix_finite.cjs');
const Gr=require('./3f95_short_waist_d2_cooriented_graph.cjs');
const rings=require('./3f95_short_waist_d2_full_complement.cjs');
const si=require('./3f95_short_waist_d2_prefix_six.cjs');
const metric=require('./3f95_short_waist_d2_periodic_cauchy_positions.cjs');
const exchange=require('./3f95_short_waist_d2_prefix_position_exchange.cjs');
const mark=require('./3f95_short_waist_d2_whole_meridian_mark.cjs');
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const mul=(v,t)=>v.map(x=>x*t);

function target(j,t){
 if(j===3){const r=rings.ring(-1,1-t,-1,false);return [r.w*r.w,r.r,-r.rv,r.rw]}
 if(j===4){const a=flatGeom(1+.12*t);const f=a.f,fp=a.fp,rv=.12,r=1+rv*t;const q=1e-5,lo=flatGeom(r-q),hi=flatGeom(r+q),fx=(hi.fp-lo.fp)/(2*q),cd=(()=>{let x=Math.max(0,(r-1.02)/.1),pa=1.12**4,p=pa*1.12/3,d=3*pa,dd=3*8*.8*pa/1.12;return x*x*(3*(10*p-.4*d+.005*dd)+x*(4*(-15*p+.7*d-.01*dd)+5*x*(6*p-.3*d+.005*dd)))*10})();return [rv*rv*(1+cd*cd/320000),f,rv*fp,rv*rv*fx]}
 if(t<1e-9)t=1e-9;const st=metric.inletShooting(1400,t),q=metric.metric(t,...st);return [q.w*q.w,q.f,q.fp*q.w,-q.K*q.f*q.w*q.w+q.fp*q.wv];
}
function flatGeom(r){
 const x=Math.max(0,(r-1.02)/.1),pa=1.12**4,p=pa*1.12/3,w=.1,z=3*pa,t=3*8*.8*pa/1.12;
 const c3=10*p-4*w*z+w*w*t/2,c4=-15*p+7*w*z-w*w*t,c5=6*p-3*w*z+w*w*t/2;
 const C=x**3*(c3+x*(c4+x*c5)),Cp=x*x*(3*c3+x*(4*c4+x*5*c5))/w;
 const Cpp=x*(6*c3+x*(12*c4+20*x*c5))/(w*w),e=1+Cp*Cp/320000,g=r*r+9*C*C/320000,f=Math.sqrt(g),fp=(r+9*C*Cp/320000)/f;
 const dd=(1+9*(Cp*Cp+C*Cpp)/320000-fp*fp)/f,ed=2*Cp*Cpp/320000,W=e-fp*fp,K=-(dd/e-fp*ed/(2*e*e))/f;
 return {f,fp,W,K};
}

function fit(field,NX,NU,ANG,R,M,STEPS,existing,positions=null,fixedLength=null) {
 const rows=[], targ=[];
for(const [j,n,end] of [[3,NX,1],[4,Math.ceil(NX/4),1],[5,NX,.5564285714285715]]){
 for(let i=0;i<=n;i++){
 const t=end*i/n,g=target(j,t),o={j,t,g,q:0,dt:end/n,N:[]},a=F.fieldAt(field,j,j===5&&i===n?t-Number.EPSILON:t);
 if(i===0&&rows.length)o.q=rows.at(-1).q;else if(rows.length){const mid=target(j,t-end/(2*n));o.q=rows.at(-1).q+end/n/6*(Math.sqrt(rows.at(-1).g[0])+4*Math.sqrt(mid[0])+Math.sqrt(g[0]));}
 for(let k=0;k<NU;k++){const u=2*Math.PI*(k+ANG)/NU,x=Gr.jets(si.six(a,j,t,u,0,false),j,t,.024,.54,.55,1.196),[P,Vt,U,At,Bt,C]=x;const v=mul(Vt,1/Math.sqrt(g[0])),b=mul(Bt,1/Math.sqrt(g[0])),E=dot(v,v),Fv=dot(v,U),G=dot(U,U),L=Math.sqrt(E),Lu=dot(v,b)/L;o.N.push(positions ? [v,U] : [E,Fv,G,L,Lu]);}
 rows.push(o);if(i!==0||!targ.length)targ.push(o);
 }}
const Q=rows.at(-1).q;
const radialScale=fixedLength===null?1:Q/fixedLength;
if(positions){
 const {positionSix}=require('./3f95_short_waist_d2_marked_meridian_physical_step.cjs');
 for(const r of rows)for(let k=0;k<NU;k++){
   const u=2*Math.PI*(k+ANG)/NU,[v,U]=r.N[k];
   for(const f of positions){
     const jet=positionSix(r.q,u,Q,f.radial_spans,f.angular_order,f.coefficients,!!f.inner_equator_free);
     for(let a=0;a<3;a++){v[a]+=jet[1][a];U[a]+=jet[2][a];}
   }
   r.N[k]=[dot(v,v),dot(v,U),dot(U,U)];
 }
}

function fOf(q){if(q<=0)return targ[0].g[1];if(q>=Q)return targ.at(-1).g[1];let l=0,r=targ.length-1;while(r-l>1){let m=(l+r)>>1;if(targ[m].q>q)r=m;else l=m;}let a=targ[l],b=targ[r],h=b.q-a.q,v=(q-a.q)/h,w=1-v;return w*w*((1+2*v)*a.g[1]+v*h*a.g[2]/Math.sqrt(a.g[0]))+v*v*((3-2*v)*b.g[1]-w*h*b.g[2]/Math.sqrt(b.g[0]));}

 // Jacobian columns are evaluated at each native physical point.
 // A fixed signed Rayleigh direction gives the actual variation of the chart metric.
 
const nr=R-3,nc=2*M+1,ncoef=nr*nc,sites=[];
function bs(x){const t=Math.abs(x),v=2-t;return t<1?[2/3-t*t+.5*t**3,-2*x+1.5*x*t]:t<2?[v**3/6,-Math.sign(x)*.5*v*v]:[0,0];}
const angles=Array.from({length:NU},(_,k)=>{
 const u=2*Math.PI*(k+ANG)/NU;
 return {u,values:Array.from({length:M+1},(_,m)=>[Math.cos(m*u),Math.sin(m*u)])};
});
for(const r of rows){
 const radial=[];
 for(let i=0;i<nr;i++){const [B,H]=bs(R*r.q/Q-(i+2));if(B||H)radial.push([i,B,H*R/Q]);}
 for(let k=0;k<NU;k++)sites.push({j:r.j,t:r.t,q:r.q,u:angles[k].u,f:r.g[1],
   radial,angular:angles[k].values,metric:r.N[k]});
}
function stencil(s,visit){
 for(const [i,B,H] of s.radial)for(let m=0;m<=M;m++){
   const [co,si]=s.angular[m];
   visit(i*nc+m,radialScale*B*co,radialScale*H*co,-radialScale*m*B*si,0,0);
   if(m)visit(i*nc+M+m,0,0,0,H*si,m*B*co);
 }
}
function evaluate(c){const mx=[0,0,0],terms=[];let jd=1,peak;
 for(const s of sites){let disp=0,xx=1,xy=0,yx=0,yy=1;
 stencil(s,(i,v0,v1,v2,w0,w1)=>{const h=c[i];disp+=h*v0;xx+=h*v1;xy+=h*v2;yx+=h*w0;yy+=h*w1;});let det=xx*yy-xy*yx,Fg=fOf(s.q+disp),[e,b,g]=s.metric,A=(yy*yy*e-2*yy*yx*b+yx*yx*g)/(det*det)-1,
 B=(-xy*yy*e+(xx*yy+xy*yx)*b-xx*yx*g)/(det*det*Fg),C=(xy*xy*e-2*xx*xy*b+xx*xx*g)/(det*det*Fg*Fg)-1,op=.5*(Math.abs(A+C)+Math.hypot(A-C,2*B)),gt=[e-xx*xx-Fg*Fg*yx*yx,(b-xx*xy-Fg*Fg*yx*yy)/s.f,(g-xy*xy-Fg*Fg*yy*yy)/(s.f*s.f)];
 if(STEPS)terms.push([op,gt,A,B,C,xx,xy,yx,yy,Fg,disp]);mx[s.j-3]=Math.max(mx[s.j-3],op);if(!peak||op>peak[0])peak=[op,s.j,s.t,s.u,A,B,C];jd=Math.min(jd,det);}
 return {mx,peak,jd,terms};}
const K=exchange;
function hot(c,prev){
 let bins=new Map();
 for(let p=0;p<sites.length;p++){const s=sites[p],[op,,A,B,C,xx,xy,yx,yy,f,disp]=prev.terms[p],det=xx*yy-xy*yx;
 for(let sign of [-1,1]){let arg=.5*Math.atan2(sign*2*B,sign*(A-C)),a=Math.cos(arg),b=Math.sin(arg),lv=1+a*a*A+2*a*b*B+b*b*C,nu=sign*(lv-1);
 let cell=[sign,Math.min(29,Math.floor(30*s.q/Q)),Math.floor(18*(Math.acos(Math.cos(s.u)))/Math.PI)].join('/');if(bins.has(cell)&&bins.get(cell).b>=nu)continue;
 bins.set(cell,{b:nu,p,sign,lv,a,b0:b,det,f,disp,xx,xy,yx,yy});}}
 let cuts=[...bins.values()].sort((a,b)=>b.b-a.b).slice(0,160);
 for(let z of cuts){const s=sites[z.p],a=z.a,b=z.b0/z.f,x=(z.yy*a-z.xy*b)/z.det,y=(-z.yx*a+z.xx*b)/z.det,h=1e-6,fq=(fOf(s.q+z.disp+h)-fOf(s.q+z.disp-h))/(2*h);
 z.J=new Float64Array(ncoef);z.kind='G';stencil(s,(i,v0,v1,v2,w0,w1)=>{z.J[i]=-2*z.sign*z.lv*(a*(v1*x+v2*y)+z.f*z.f*b*(w0*x+w1*y)+z.f*fq*b*b*v0);});}
 const d=cuts[0];cuts.push({...d,kind:'D'});return cuts;}
let c=existing??Array(ncoef).fill(0),old=evaluate(c);const record=r=>({mx:r.mx,peak:r.peak,jd:r.jd});let hist=[record(old)];
const inv=row=>row.map((x,i)=>{let k=i%nc,m=k>M?k-M:k;return x/(1+.01*m**4)});for(let it=0;it<STEPS;it++){const cuts=hot(c,old);let best;
 for(let trust of [.04,.1,.22]){let d=K.direction(cuts,inv,trust);for(let gain of [1,.5,.25,.1,.04]){let cc=c.map((v,i)=>v+gain*d[i]),e=evaluate(cc);if(e.jd>.8&&e.peak[0]<old.peak[0]&&(!best||e.peak[0]<best.e.peak[0]))best={cc,e,gain,trust};}}
 if(!best)break;c=best.cc;old=best.e;hist.push({...record(old),gain:best.gain,trust:best.trust});}
return {Q,c,hist};
}
function readField(dir,expected) {
 const raw=fs.readFileSync(path.join(dir,'pva.f64le'));
 const meta=JSON.parse(fs.readFileSync(path.join(dir,'identity.json'),'utf8'));
 const sha=crypto.createHash('sha256').update(raw).digest('hex');
 if(sha!==expected||meta.sha256!==sha||meta.width!==41)throw Error('wrong finite input');
 if(raw.length!==meta.knots.reduce((sum,x)=>sum+x.length,0)*9*41*8)throw Error('native table shape');
 let k=0;
 const charts=meta.knots.map((knots,i)=>({j:3+i,knots,
   rows:knots.map(()=>[0,1,2].map(()=>[0,1,2].map(()=>Array.from({length:41},()=>{const x=raw.readDoubleLE(k);k+=8;return x;}))))}));
 return {charts,body:{end:Infinity}};
}
module.exports={fit,readField,target};
if(require.main===module) {
 const [input,expected,out]=process.argv.slice(2);
 if(!input||!out||!/^[a-f0-9]{64}$/.test(expected||''))throw Error('usage: node fit input-dir expected-bare-sha output.json');
 const field=readField(input,expected),z=fit(field,40,58,.36,13,6,9,null);
 const chart=mark.mark(13,6,z.c,z.Q);
 const checks=[];
 for(const [nr,na,off] of [[74,116,.419],[117,181,.133]]) {
   checks.push({grid:[nr,na,off],parent:fit(field,nr,na,off,13,6,0,null).hist[0],
                child:fit(field,nr,na,off,13,6,0,z.c).hist[0]});
 }
 const bytes=Buffer.alloc(8*z.c.length);
 z.c.forEach((x,i)=>bytes.writeDoubleLE(x,8*i));
 const identity={parent:expected,controls:crypto.createHash('sha256').update(bytes).digest('hex'),
   source:crypto.createHash('sha256').update(fs.readFileSync(__filename)).digest('hex'),
   radial:13,angular:6,chart_length:z.Q,inverse_bound_numerator:chart.numerators,
   inverse_bound_denominator:chart.denominator,history:z.hist,checks};
 fs.writeFileSync(out,JSON.stringify({...identity,coefficients:z.c})+'\n');
 console.log(JSON.stringify(identity));
}
