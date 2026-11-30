"use strict";
// Two independent transverse closures in the R407 material coordinates.
// An actual-position proposal with a changed relative grip/exterior pose.
function construct(P){
 const {gauss,packet}=P,w=.0097,theta=.0406,r=.673,xc=.111,yc=w/2;
 const [xx,ww]=gauss(14),edges=[0,.00714,.46886,.476,.524,.53114,.99286,1];
 const nodes=[];
 for(let j=0;j<7;j++)for(let i=0;i<xx.length;i++){
  const l=edges[j],h=edges[j+1]-l,u=l+h*(1+xx[i])/2,p=packet(u,.048,.015)[0];
  nodes.push([p,4*p*(1-p),ww[i]*h/2,Math.max(0,u-.5)]);
 }
 const m=Array(15).fill(0),mq=Array(15).fill(0);for(const [p,q,w0] of nodes)for(let j=0;j<m.length;j++){m[j]+=w0*p**j;mq[j]+=w0*q*p**j;}
 const sinc=x=>Math.abs(x)<.004?1-x*x*(1/6-x*x*(1/120-x*x/5040)):Math.sin(x)/x;
 function baseline(a){
  const k=a*theta,mu=[];
  for(let j=0;j<48;j++){
   const t=Math.PI*j/48,c=Math.cos(t),s=Math.sin(t),v=[c,s,-r*s,-r*c];
   let num=0,den=0;
   for(const z of v){let pow=1,fac=1;den+=mq[0];for(let d=1;d<=7;d++){fac*=2*d*(2*d-1);const s=(d%2?1:-1)*z**(2*d)*pow/fac;num+=s*m[2*d];den-=s*mq[2*d]*k*k;pow*=k*k;}}
   mu.push(num/den);
  }
  const first=mu.reduce((a,b)=>a+b,0)/48,second=mu.reduce((a,b)=>a+b*b,0)/48;
  const tube=p=>{const q=4*p*(1-p),h=2*first*q+k*k*second*q*q,b=Math.sqrt(1+k*k*h);return [b,h/(1+b)];};
  // The arrays integrate Lambda*p^j and (Lambda-1)/k^2. Summing the
  // short sine/cosine series avoids subtracting nearly equal lengths.
  const M=Array(15).fill(0),N=Array(15).fill(0);let ex=0,ey=0;for(const [p,q,w0,v] of nodes){const [h,d]=tube(p);ex+=w0*d;ey+=w0*v*d;let pow=1;for(let j=0;j<M.length;j++){M[j]+=w0*h*pow;N[j]+=w0*v*h*pow;pow*=p;}}
  function force(c){
   let H=0,B=ex,dh=0,db=0,HB=ey;
   for(let j=0,re=1,fac=1;j<=6;j++){
    const d=2*j,term=(j&1?-1:1)*re/fac;
    H+=term*c*M[d+1]/(d+1);dh+=term*M[d+1];
    B-=term*c*c*M[d+2]/((d+1)*(d+2));HB-=term*c*c*N[d+2]/((d+1)*(d+2));db-=term*c*M[d+2]/(d+1);
    fac*=(d+1)*(d+2);re*=k*k*c*c;
   }
   return [H,B,dh,db,HB];
  }
  return {force,tube,k,ex};
 }
 const vec3=[1/Math.sqrt(2),0,-1/Math.sqrt(2)],vec4=[.5,-.5,.5,-.5];
 function wing(base,c0,v){
  const c=base.force(c0),n=v.length;let mean=-c0/(2*n),rad=Math.sqrt(Math.max(.1,(n+.5)*2*base.ex/m[2]-.5*c0*c0-n*mean*mean)),last;
  for(let j=0;j<14;j++){
   const cf=v.map(h=>mean+rad*h),tab=cf.map(base.force);
   const x=c[0]/2+tab.reduce((a,h)=>a+h[0],0),y=c[1]/2+tab.reduce((a,h)=>a+h[1],0);
   const p=tab.reduce((a,h)=>a+h[2],0),q=tab.reduce((a,h,i)=>a+h[2]*v[i],0);
   const b=tab.reduce((a,h)=>a+h[3],0),d=tab.reduce((a,h,i)=>a+h[3]*v[i],0),det=p*d-b*q;
   last={cf,res:Math.max(Math.abs(x),Math.abs(y)),det,flux:[x,y],mean,rad};
   if(last.res<5e-15)break;
   if(rad<.2||Math.abs(det)<.04)throw Error("transverse moment branch");
   mean+=(-d*x+q*y)/det;rad+=(b*x-p*y)/det;
  }
  return last;
 }
 function price(base,c0,n,ang){const ca=Math.cos(ang),sa=Math.sin(ang),f=Math.SQRT1_2,g=1/Math.sqrt(6);
  const v=n===3?[f*ca+g*sa,-2*g*sa,-f*ca+g*sa]:[(ca+sa)/2,(-ca+sa)/2,(ca-sa)/2,(-ca-sa)/2];
  const w=wing(base,c0,v),b=base.force(c0)[4]+w.cf.reduce((sum,c,i)=>sum+(i+1)*base.force(c)[1],0);
  return {w,b,ang};
 }
 function matched(base,c){
  const left=price(base,c,4,0);let lo=-.22,hi=.48,x=.04;
  const fn=a=>price(base,c,3,a);
  if((fn(lo).b-left.b)*(fn(hi).b-left.b)>=0)throw Error("mixed-action branch");
  let v=fn(x),jac=0;
  for(let j=0;j<14;j++){const e=v.b-left.b;if(Math.abs(e)<2e-15)break;
   const eps=2e-5;jac=(fn(x+eps).b-fn(x-eps).b)/(2*eps);
   const now=x-e/jac;if(e<0)lo=x;else hi=x;
   x=(now>lo&&now<hi)?now:(lo+hi)/2;v=fn(x);
  }
  if(Math.abs(v.b-left.b)>5e-12)throw Error("root did not close closed mixed-action moment "+c+" "+v.b+" "+left.b+" "+jac);
  return {r:v.w,l:left.w,angle:x,weight:v.b-left.b,jac};
 }
 return {baseline,wing,matched};
}

function positionProbe(P,M,nx=31,nt=23,ng=9){
 const w=.0097,th=.0406,rr=.673,H=w/2,F=.111,L=.309,dx=1.8e-4;
 const {baseline,matched}=construct(P),knot=[0,.00714,.46886,.476,.5,.524,.53114,.99286,1];
 let edges=Array.from(new Set(Array.from({length:8},(_,j)=>knot.map(q=>(j-4+q)*w)).flat().map(v=>+v.toFixed(12)))).sort((a,b)=>a-b);
 const orig=edges;edges=[...new Set([...orig,...orig.slice(0,-1).flatMap((v,j)=>[v+(orig[j+1]-v)*.5]),.0096])].sort((a,b)=>a-b);
 const ic=edges.findIndex(v=>Math.abs(v-H)<2e-8);
 const [xx,ws]=P.gauss(ng);const nodes=xx.map(a=>(a+1)/2),gs=ws.map(a=>a/2);
 function poly(a,v){return a.reduceRight((x,y)=>x*v+y,0);}
 const int=a=>[0,...a.map((v,i)=>v/(i+1))];
 const cv=(a,b)=>{let r=Array(a.length+b.length-1).fill(0);a.forEach((v,i)=>b.forEach((w,j)=>r[i+j]+=v*w));return r;};
 const cardinal=nodes.map((x,i)=>{let v=[1],dd=1;nodes.forEach((y,j)=>{if(i!==j){v=cv(v,[-y,1]);dd*=x-y;}});return int(v.map(t=>t/dd));});
 const IW=nodes.map(x=>cardinal.map(p=>poly(p,x)));
 function pkt(y){const a=Math.min(3.99999999999999,Math.abs(y)/w),j=Math.floor(a),u=a-j,[p]=P.packet(u,.048,.015);return [p,4*p*(1-p),j,y<0?-1:1];}
 const en=edges.map(pkt),dn=edges.slice(0,-1).map((v,j)=>nodes.map(x=>pkt(v+(edges[j+1]-v)*x)));
 const m=Array(15).fill(0),mq=Array(15).fill(0);
 for(let j=0;j<dn.length;j++)if(edges[j]>=0&&edges[j+1]<=w*(1+1e-10))for(let i=0;i<ng;i++){let d=gs[i]*(edges[j+1]-edges[j])/w,[p,q]=dn[j][i],pow=1;for(let l=0;l<15;l++){m[l]+=d*pow;mq[l]+=d*q*pow;pow*=p;}}
 const acache=new Map();
 function table(a){let b=acache.get(a);if(!b){b=baseline(a);acache.set(a,b);}return b;}
 function stack(a,t,old){
  const c=Math.cos(t),s=Math.sin(t),cs=[c,s,-rr*s,-rr*c],b=old?null:table(a);
  const result=old?null:matched(b,c); const pos=old?null:[c,...result.r.cf],neg=old?null:result.l.cf,k=th*a;
  let h=0;if(old){
   let num=0,den=0;for(const d of cs){let fac=1,pow=1;den+=mq[0];
   for(let l=1;l<=7;l++){fac*=2*l*(2*l-1);const v=(l%2?1:-1)*d**(2*l)*pow/fac;num+=v*m[2*l];den-=v*mq[2*l]*k*k;pow*=k*k;}}
   h=k*k*num/den;
  }
  return cell=>{const [p,q,j,sgn]=cell;const coeff=old?sgn*cs[j]:(sgn<0?neg[j]:pos[j]),v=k*p*coeff,l=old?1+h*q:b.tube(p)[0];return [l*Math.cos(v),l*Math.sin(v)];};
 }
 const smooth=u=>u*u*u*(10+u*(-15+6*u)),dsm=u=>30*u*u*(1-u)*(1-u);
 function make(a,ap,app,t,old){
  const vel=[-1,0,1].map(k=>stack(a+dx*k,t,old));
  const pull=cell=>{const [l,c,r]=vel.map(v=>v(cell));return [c[0],c[1],(r[0]-l[0])/(2*dx),(r[1]-l[1])/(2*dx),(r[0]-2*c[0]+l[0])/(dx*dx),(r[1]-2*c[1]+l[1])/(dx*dx)];};
  const ejet=en.map(pull),arr=dn.map(row=>row.map(pull)),E=[[0,0,0,0,0,0]];let U=[0],Ua=[0];
  for(let j=0;j<arr.length;j++)E.push(E[j].map((v,k)=>v+(edges[j+1]-edges[j])*arr[j].reduce((z,row,i)=>z+gs[i]*row[k],0)));
  const origin=[...(old?E[0]:E[ic])];for(let v of E)for(let k=2;k<6;k++)v[k]-=origin[k];
  // origin must remain a distinct copy while coordinates are shifted.
  for(let j=0;j<arr.length;j++){
   let u=0,ua=0;const h=edges[j+1]-edges[j];
   for(let i=0;i<ng;i++){
    const v=arr[j][i],gam=E[j].map((z,k)=>z+h*arr[j].reduce((s,row,n)=>s+IW[i][n]*row[k],0));
    u+=gs[i]*(gam[2]*v[0]+gam[3]*v[1]);
    ua+=gs[i]*(gam[4]*v[0]+gam[5]*v[1]+gam[2]*v[2]+gam[3]*v[3]);
   }
   U.push(U[j]+u*h);Ua.push(Ua[j]+ua*h);
  }
  const uc=0,dc=0,width=edges.at(-1)-edges[0];
  return E.map((g,j)=>{const e=ejet[j];let u=U[j]-uc,d=Ua[j]-dc,uy=g[2]*e[0]+g[3]*e[1];
   if(!old){const end=edges.length-1,p=(edges[j]-edges[0])/width,q=smooth(p);u-=q*U[end];d-=q*Ua[end];uy-=dsm(p)/width*U[end];}
   const v=[1-app*u-ap*ap*d,ap*g[2],ap*g[3]],w=[-ap*uy,e[0],e[1]];
   return [v.reduce((s,b)=>s+b*b,0),v.reduce((s,b,i)=>s+b*w[i],0),w.reduce((s,b)=>s+b*b,0)];
  });
 }
 let top=[0,0,0],site=[null,null,null],native=0;
 for(let i=0;i<nx;i++){
  const s=(i+.17)/nx,x=F+L*s,[a,p,pp]=M(x),g=edges.map(()=>[0,0,0]);
  for(let j=0;j<48;j++){const tab=make(a,p,pp,Math.PI*j/48,true);tab.forEach((v,k)=>v.forEach((b,l)=>g[k][l]+=b/48));}
  for(let j=0;j<nt;j++){
   const t=j*Math.PI/(nt-1),r=make(a,p,pp,t,false),old=make(a,p,pp,t,true);
   r.forEach((v,k)=>{const [e,f,h]=g[k],Q=f/e,z=h-f*Q;const norm=v=>{const d=v.map((v,i)=>v-g[k][i]),a=d[0]/e,b=(d[1]-Q*d[0])/Math.sqrt(e*z),c=(d[2]-2*Q*d[1]+Q*Q*d[0])/z;return [(Math.abs(a+c)+Math.hypot(a-c,2*b))/2,Math.abs(b),Math.abs(c)];};
    native=Math.max(native,norm(old[k])[0]);norm(v).forEach((w,l)=>{if(w>top[l]){top[l]=w;site[l]=[x,edges[k],t,v,g[k]];}});
   });
  }
 }
 return {ng,nx,ny:edges.length,nt,native,top,site};
}

function start(nx,nt,ng){
 const fs=require("fs"),path=require("path"),crypto=require("crypto");
 function read(n){return fs.readFileSync(path.join(__dirname,n),"utf8");}
 const strip=read("3f95_strong_packet_strip.cjs"),fourth=read("3f95_strong_unequal_packet_fourth.cjs"),hash=s=>crypto.createHash("sha256").update(s).digest("hex");
 if(hash(strip)!=="823c8d2b4bf693cb6bdcd0fa099f9dcc8aef16d692abe6d3f379baf1f7051dd1"||hash(fourth)!=="c7e5ca068694f2c90af76240aafad37631b3d94cb85baeceb3681f0dc4489b21")throw Error("registered native position helper");
 const P=Function("module","require",strip+"\nreturn {gauss,packet};")({},undefined);
 const n='return Function("module","require",body+"\\nreturn fourth;")({},undefined)(core);';
 if(fourth.split(n).length!==2)throw Error("native helper construction");
 const core=Function("require","module","__dirname",fourth.replace(n,"return core;")+"\nreturn build;")(require,{},__dirname)();
 const M=Function("module","require",core+"\nreturn value=>ajet(q(BigInt(Math.round(value*1e12)),1000000000000n)).map(a=>bigN(a[0]));")({},undefined);
 return positionProbe(P,M,nx,nt,ng);
}
if(require.main===module)console.log(JSON.stringify(start(...process.argv.slice(2).map(Number))));
module.exports={construct,positionProbe,start};
