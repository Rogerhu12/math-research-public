'use strict';
// One registered six-chart position. The added three physical world vectors use
// common signed target arclength at the equator and vanish through order two at v=left.
const twopi=2*Math.PI,R=28/25,ep=1/400,width=.045,amp=.75,height=1.25;
const add=(x,y)=>x.map((a,i)=>a+y[i]),mul=(s,x)=>x.map(a=>s*a),sub=(x,y)=>add(x,mul(-1,y));
const dot=(x,y)=>x.reduce((a,z,i)=>a+z*y[i],0),norm=x=>Math.sqrt(dot(x,x));
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const unit=x=>mul(1/norm(x),x);
function terms(v,root){
 let y=v*Math.sqrt(2-v*v),yp=2*(1-v*v)/Math.sqrt(2-v*v);
 let ypp=-4*v/Math.sqrt(2-v*v)+2*v*(1-v*v)/(2-v*v)**1.5;
 let r=R+amp*y+root*y**6,ry=amp+6*root*y**5;
 let rv=ry*yp,rvv=ry*ypp+30*root*y**4*yp**2;
 let x=v/width,f,fp,fpp,be,al;
 if(x<1){
   f=width**2*x**5*(1-x+2*x*x/7);fp=width*x**4*(5-6*x+2*x*x);
   fpp=2*x**3*(10-15*x+6*x*x);
   be=v*(1-x+2*x*x/7)/(5-6*x+2*x*x);
   al=(1-x+2*x*x/7)*(20-30*x+12*x*x)/(5-6*x+2*x*x)**2;
 }else{
   f=v*v-width*v+2*width**2/7;fp=2*v-width;fpp=2;be=f/fp;al=f*fpp/fp**2;
 }
 return {r,rv,rvv,f,fp,fpp,be,al};
}
function ode(v,s,b){
 let t=terms(v,b),p=8*(t.rv*t.al-t.rvv*t.be)*s[1]/t.r;
 return [p,v===0?5*p/6:(s[0]-s[1])/t.be];
}
function integrate(b,N,table){
 let d=1/N,s=[1,1],invit=table?[[1,1]]:null;
 for(let i=0;i<N;i++){
  let v=i/N,k=ode(v,s,b),l=ode(v+d/2,add(s,mul(d/2,k)),b);
  let m=ode(v+d/2,add(s,mul(d/2,l)),b),n=ode((i+1)/N,add(s,mul(d,m)),b);
  s=add(s,mul(d/6,add(add(k,n),mul(2,add(l,m)))));
  if(table)invit.push(s.slice());
 }return table?invit:s[0];
}
function setup(N=4096){
 let a=-.389,b=-.387,fa=integrate(a,N,false);
 for(let j=0;j<42;j++){let m=(a+b)/2,fm=integrate(m,N,false);if(fm*fa<=0)b=m;else{a=m;fa=fm}}
 let root=(a+b)/2,q=integrate(root,N,true),f1=terms(1,root).f;
 let native=[],lengths=[0];
 for(let i=0;i<=N;i++){
   let v=i/N,t=terms(v,root),[p,pbar]=q[i],pv=ode(v,q[i],root)[0];
   let r=[t.r,t.rv,t.rvv],z=mul(height,[f1-t.f,-t.fp,-t.fpp]);
   let B=mul(-height*R**4*ep,[t.f*pbar,t.fp*p,t.fpp*p+t.fp*pv]);
   let C=mul(R**4*ep,[(t.r*p+8*t.rv*t.be*pbar)/3,3*t.rv*p,3*(t.rvv*p+t.rv*pv)]);
   let e=r[1]**2+z[1]**2+(10*B[1]**2+C[1]**2)/2,g=r[0]**2+(64*B[0]**2+9*C[0]**2)/2;
   let ev=2*(r[1]*r[2]+z[1]*z[2])+10*B[1]*B[2]+C[1]*C[2];
   let gv=2*r[0]*r[1]+64*B[0]*B[1]+9*C[0]*C[1];
   let gvv=2*(r[1]**2+r[0]*r[2])+64*(B[1]**2+B[0]*B[2])+9*(C[1]**2+C[0]*C[2]);
   let Kg=-(gvv/(2*g)-gv**2/(4*g*g)-ev*gv/(4*e*g))/e;
   let xc=(v-.806)/.1,cc=Math.max(0,1-xc*xc);
   if(cc>0)r=add(r,mul(.0005,[cc**3,-6*xc*cc**2/.1,(-6+36*xc**2-30*xc**4)/.01]));
   native.push({r,z,B,C,e,g,ev,Kg,v});
   if(i)lengths.push(lengths.at(-1)+(Math.sqrt(e)+Math.sqrt(native[i-1].e))/(2*N));
 }
 return {N,native,root,lengths};
}
function nativeSix(row,u,h,side){
 let cs=Math.cos(u),sn=Math.sin(u),c=Math.cos(3*(u-h)),s=Math.sin(3*(u-h));
 let {r,z,B,C}=row;
 function xyz(r,t,z){return [r*cs-t*sn,r*sn+t*cs,z]}
 const pos=i=>xyz(r[i]-3*B[i]*c,B[i]*s,side*(z[i]+C[i]*c));
 const du=i=>xyz(8*B[i]*s,r[i],-side*3*C[i]*s);
 return [pos(0),pos(1),du(0),pos(2),du(1),xyz(-r[0]+24*B[0]*c,8*B[0]*s,-side*9*C[0]*c)];
}
function frame(row,u,h){
 let b=row.B[0],r=row.r[0],a=.02*3*h/Math.PI,x=(64*b*b+9*a*a)/r**2;
 // The 32-mode cosine coefficients evaluate the periodic primitive of the speed.
 const key=[r,b,a].join(',');
 let tabs=frame.cache.get(key);
 if(!tabs){
  const n=96,l=Array.from({length:n},(_,i)=>Math.sqrt(1+x*Math.sin(Math.PI*i/n)**2));
  tabs=Array.from({length:33},(_,k)=>l.reduce((s,z,i)=>s+(k?2:1)*z*Math.cos(twopi*k*i/n),0)/n);
  frame.cache.set(key,tabs);
 }
 let w=u-h,theta=w;
 for(let i=0;i<6;i++){
   let l=theta;
   for(let k=1;k<tabs.length;k++)l+=tabs[k]*Math.sin(6*k*theta)/(6*k*tabs[0]);
   theta-=(l-w)*tabs[0]/Math.sqrt(1+x*Math.sin(3*theta)**2);
 }
 const sigma=Math.sqrt(row.g)/(r*tabs[0]);
 function order(k){
  let cc=[0,0];
  for(const [m,val] of [[1,r],[4,-b],[-2,-2*b]]){
    let t=m*theta+h+k*Math.PI/2,am=sigma*val*m**k;
    cc[0]+=am*Math.cos(t);cc[1]+=am*Math.sin(t);
  }
  return [...cc,sigma*a*3**k*Math.cos(3*theta+k*Math.PI/2)];
 }
 let p=order(0),v=order(1),d=order(2),j=order(3),ar=cross(v,d);
 let B=unit(ar),n=cross(B,unit(v)),k=norm(ar)/norm(v)**3,tau=dot(ar,j)/dot(ar,ar);
 return [p,B,mul((row.Kg+tau*tau)/k,n)];
}
frame.cache=new Map();
function basis(t){
 return [[1-10*t**3+15*t**4-6*t**5,-30*t**2+60*t**3-30*t**4,-60*t+180*t*t-120*t**3],
 [t-6*t**3+8*t**4-3*t**5,1-18*t*t+32*t**3-15*t**4,-36*t+96*t*t-60*t**3],
 [(t*t-3*t**3+3*t**4-t**5)/2,(2*t-9*t*t+12*t**3-5*t**4)/2,(2-18*t+36*t*t-20*t**3)/2]];
}
function edge(state,h,side,nmode=64){
 let row=state.native.at(-1),n=2*nmode+1;
 let feed=[];
 for(let i=0;i<n;i++){
   let u=twopi*i/n,gj=nativeSix(row,u,h,side),target=frame(row,u,h);
   let sfirst=-side*Math.sqrt(row.e), ssecond=-side*row.ev/(2*Math.sqrt(row.e));
   let v=mul(1/sfirst,gj[1]),acc=mul(1/row.e,sub(gj[3],mul(ssecond,v)));
   feed.push([sub(target[0],gj[0]),sub(target[1],v),sub(target[2],acc)].flat());
 }
 return Array.from({length:nmode+1},(_,k)=>{
   let c=Array(9).fill(0),s=Array(9).fill(0);
   for(let i=0;i<n;i++)for(let j=0;j<9;j++){
     c[j]+=Math.cos(k*twopi*i/n)*feed[i][j]*(k?2:1)/n;
     s[j]+=Math.sin(k*twopi*i/n)*feed[i][j]*(k?2:1)/n;
   }return [c,s];
 });
}
function evalEdge(coeff,u){
 let out=Array.from({length:3},()=>[Array(3).fill(0),Array(3).fill(0),Array(3).fill(0)]);
 for(let k=0;k<coeff.length;k++)for(let d=0;d<3;d++){
  let c=Math.cos(k*u+d*Math.PI/2)*k**d,s=Math.sin(k*u+d*Math.PI/2)*k**d;
  for(let col=0;col<9;col++)out[Math.floor(col/3)][d][col%3]+=coeff[k][0][col]*c+coeff[k][1][col]*s;
 }return out;
}
function six(state,i,Lindex,side,delta,u,h){
 let row=state.native[i],o=nativeSix(row,u,h,side);
 if(i<=Lindex)return o;
 let L=state.lengths.at(-1)-state.lengths[Lindex],t=(state.lengths.at(-1)-state.lengths[i])/L;
 let tv=-Math.sqrt(row.e)/L,tvv=-row.ev/(2*L*Math.sqrt(row.e));
 let weights=basis(t),slots=[[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]];
 for(let n=0;n<3;n++){
  let [w,p,pp]=weights[n],scale=(side*L)**n;
  let vals=[w,p*tv,pp*tv*tv+p*tvv];
  for(let q=0;q<6;q++)o[q]=add(o[q],mul(scale*vals[slots[q][0]],delta[n][slots[q][1]]));
 }
 return o;
}
function measure(z,row){
 const [p,v,u,a,b,d]=z,e=dot(v,v),f=dot(v,u),g=dot(u,u),det=e*g-f*f;
 const x=e/row.e-1,y=f/Math.sqrt(row.e*row.g),w=g/row.g-1;
 let gram=(Math.abs(x+w)+Math.hypot(x-w,2*y))/2,n=unit(cross(v,u));
 let A=dot(n,a),B=dot(n,b),D=dot(n,d),tr=(A*g-2*B*f+D*e)/det,ds=Math.sqrt(Math.max(0,tr*tr-4*(A*D-B*B)/det));
 return [gram,(Math.abs(tr)+ds)/2];
}
function run(o={}){
 let state=setup(o.n||2048),left=o.left||[.22,.4,.65,.8],nrad=o.rad||64,ku=o.angles||57,nt=o.times||9;
 let vals=left.map(y=>({left:y,gram:[0,[]],curvature:[0,[]],rim:0})),base=[0,0];
 for(let ti=0;ti<nt;ti++){let h=Math.PI*ti/(3*(nt-1));
 for(let side of [-1,1]){
  let coeff=edge(state,h,side);
  for(let i=0;i<ku;i++){let u=twopi*(i+.312)/ku,delta=evalEdge(coeff,u);
   for(let j=0;j<=nrad;j++){
    let ix=Math.round(state.N*(.21+.79*j/nrad)),row=state.native[ix],b=measure(nativeSix(row,u,h,side),row);
    base=base.map((a,k)=>Math.max(a,b[k]));
    for(let L of vals){
     let p=measure(six(state,ix,Math.round(L.left*state.N),side,delta,u,h),row);
     for(let k=0;k<2;k++){let key=k?'curvature':'gram';if(p[k]>L[key][0])L[key]=[p[k],[ix/state.N,u,h,side]];}
     if(ix===state.N)L.rim=Math.max(L.rim,p[0]);
    }
   }
  }
 }}
 const eq=state.native.at(-1);
 return {metric:'b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db',grid:[nrad,ku,nt],beta:state.root,eq:[eq.r[0],eq.B[0],eq.g,eq.e,eq.Kg],base,vals};
}
if(typeof module!=='undefined'&&module.exports){module.exports={run,setup,edge,evalEdge,six,measure,nativeSix,frame,basis};if(require.main===module)console.log(JSON.stringify(run()));}
