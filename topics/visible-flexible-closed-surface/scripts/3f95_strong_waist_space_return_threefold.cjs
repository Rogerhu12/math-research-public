'use strict';
const {setup,edge,evalEdge,six,measure}=require('./3f95_strong_waist_geodesic_space_return.cjs');
const twopi=2*Math.PI;
const add=(x,y)=>x.map((a,i)=>a+y[i]),mul=(s,x)=>x.map(a=>s*a);
const dot=(x,y)=>x.reduce((a,z,i)=>a+z*y[i],0),norm=x=>Math.sqrt(dot(x,x));
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],unit=x=>mul(1/norm(x),x);

function radialTable(i,v0,Ns){
 const z=(i-v0)*Ns/(1-v0),L=Ns/(1-v0),tab=[];
 for(let k=Math.max(0,Math.floor(z)-3);k<=Math.min(Ns-4,Math.floor(z));k++){
  const x=z-k,cc=[0,0,0];
  if(x<=0||x>=4)continue;
  const B=[1,-4,6,-4,1];
  for(let j=0;j<5;j++){let a=x-j;if(a<=0)continue;cc[0]+=B[j]*a**3/6;cc[1]+=B[j]*a*a*L/2;cc[2]+=B[j]*a*L*L;}
  tab.push([k,cc]);
 }return tab;
}
function angularBasis(u,h,m){
 const er=[Math.cos(u),Math.sin(u),0],et=[-Math.sin(u),Math.cos(u),0],ez=[0,0,1],tab=[];
 for(let i=0;i<=m;i++){
  const k=3*i,c=Math.cos(k*(u-h)),s=Math.sin(k*(u-h));
  tab.push([mul(c,er),add(mul(-k*s,er),mul(c,et)),add(mul(-(k*k+1)*c,er),mul(-2*k*s,et))]);
  if(i)tab.push([mul(s,et),add(mul(k*c,et),mul(-s,er)),add(mul(-(k*k+1)*s,et),mul(-2*k*c,er))]);
  tab.push([mul(c,ez),mul(-k*s,ez),mul(-k*k*c,ez)]);
 }
 return tab;
}
function nodes(state,h,side,opts,dr,du){
 let {rad,angles,nmode,spans,left,seedLeft}=opts,pts=[];
 const trace=edge(state,h,side,56),L=Math.round(seedLeft*state.N);
 const radii=Array.from({length:rad},(_,i)=>Math.round(state.N*(left+(1-left)*(i+dr)/rad)));
 if(opts.knots)for(let j=0;j<=spans;j++){let v=state.N*(left+(1-left)*j/spans);radii.push(Math.floor(v),Math.ceil(v));}
 if(opts.knots)for(let v of [.706,.806,.906,.65,1])radii.push(Math.round(v*state.N));
 const actual=Array.from(new Set(radii)).sort((a,b)=>a-b);
 const anglesReal=[...(opts.knots?[0,1]:[]),...Array.from({length:angles},(_,i)=>(i+du)/angles)];
 for(let angle of anglesReal){
  const u=h+(Math.PI/3)*angle,delta=evalEdge(trace,u),modes=angularBasis(u,h,nmode),nA=modes.length;
  for(let i of actual){
   const row=state.native[i],v=i/state.N;
   const z=six(state,i,L,side,delta,u,h);
   const rb=radialTable(v,left,spans),ids=[],jets=[[],[],[],[],[],[]],pairs=[[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]];
   for(let [b,rv] of rb)for(let k=0;k<nA;k++){
    ids.push(b*nA+k);for(let d=0;d<6;d++){let [rs,as]=pairs[d];jets[d].push(...mul(rv[rs],modes[k][as]));}
   }
   pts.push({z,row,side,ids:Int32Array.from(ids),jets:jets.map(x=>Float64Array.from(x)),v,u});
  }
 }
 return pts;
}
function current(p,c){
 let z=p.z.map(q=>q.slice());
 for(let j=0;j<p.ids.length;j++){
  let a=c[p.ids[j]];
  for(let n=0;n<6;n++){let t=p.jets[n];z[n][0]+=a*t[3*j];z[n][1]+=a*t[3*j+1];z[n][2]+=a*t[3*j+2];}
 }return z;
}
function coneDebt(p,z){
 if(p.row.Kg<=1e-10)return 0;
 let [,v,u,A,B,D]=z,n=unit(cross(v,u)),e=dot(v,v),f=dot(v,u),g=dot(u,u),den=e*g-f*f;
 let l=dot(n,A),m=dot(n,B),d=dot(n,D),tr=(l*g+d*e-2*m*f)/den;
 let gap=Math.sqrt(Math.max(0,tr*tr-4*(l*d-m*m)/den));
 return Math.max(0,p.row.Kg/2.7-(-p.side*tr-gap)/2);
}
function scores(pts,c){
 let peaks=[0,0,0],where=[null,null,null],sq=0;
 for(let p of pts){let z=current(p,c),v=measure(z,p.row);v.push(coneDebt(p,z));
 for(let j=0;j<3;j++)if(v[j]>peaks[j]){peaks[j]=v[j];where[j]=[p.v,p.u];}sq+=v[0]*v[0];}
 return {peaks,where,mean:sq/pts.length};
}
function outerAdd(H,n,id,F,w){
 for(let j=0;j<id.length;j++){
  let base=id[j]*n,delta=w*F[j];
  for(let k=0;k<=j;k++) H[base+id[k]]+=delta*F[k];
 }
}
function dotj(a,j,i){return a[0]*j[3*i]+a[1]*j[3*i+1]+a[2]*j[3*i+2];}
function jac(p,z){
 let [,v,u]=z,e=p.row.e,g=p.row.g,m=p.ids.length,f=Math.sqrt(2/(e*g));
 let vals=[dot(v,v)/e-1,dot(v,u)*f,dot(u,u)/g-1],x=p.jets[1],y=p.jets[2],J=Array.from({length:3},()=>new Float64Array(m));
 for(let i=0;i<m;i++){
  J[0][i]=2*dotj(v,x,i)/e;J[1][i]=f*(dotj(v,y,i)+dotj(u,x,i));J[2][i]=2*dotj(u,y,i)/g;
 }
 return {vals,J};
}
function curvRows(p,z){
 let [,v,u,A,B,D]=z,n=unit(cross(v,u)),e=dot(v,v),f=dot(v,u),g=dot(u,u),den=e*g-f*f;
 let L=dot(n,A),M=dot(n,B),N=dot(n,D),trace=(g*L+e*N-2*f*M)/den;
 let d=Math.sqrt(Math.max(0,trace**2-4*(L*N-M*M)/den));let res=[];
 for(let k of [(trace-d)/2,(trace+d)/2]){
  let l=L-k*e,m=M-k*f,t=N-k*g,a,b;
  if(Math.abs(l)>Math.abs(t)){a=m;b=-l}else{a=t;b=-m}
  let size=Math.sqrt(a*a*e+2*a*b*f+b*b*g);
  if(size<1e-15){a=1/Math.sqrt(e);b=0}else{a/=size;b/=size}
  const tangent=add(mul(a,v),mul(b,u)),acc=add(add(mul(a*a,A),mul(2*a*b,B)),mul(b*b,D));
  let p0=dot(v,acc),p1=dot(u,acc),c0=(g*p0-f*p1)/den,c1=(-f*p0+e*p1)/den;
  let j=new Float64Array(p.ids.length);
  for(let s=0;s<j.length;s++){
   j[s]=a*a*dotj(n,p.jets[3],s)+2*a*b*dotj(n,p.jets[4],s)+b*b*dotj(n,p.jets[5],s)
   -c0*dotj(n,p.jets[1],s)-c1*dotj(n,p.jets[2],s)
   -2*k*(a*dotj(tangent,p.jets[1],s)+b*dotj(tangent,p.jets[2],s));
  }
  res.push([k,j]);
 }return res;
}

function normal(pts,c,peak,reg,wall=0,target=2.60,cones=false){
 let n=c.length,H=new Float64Array(n*n),rhs=new Float64Array(n);
 for(let p of pts){
  let z=current(p,c),{vals,J}=jac(p,z),m=p.ids.length,[a,b,d]=vals;
  let val=(Math.abs(a+d)+Math.hypot(a-d,Math.SQRT2*b))/2,w=.045+(val/peak)**2;
  for(let k=0;k<3;k++){let row=J[k];outerAdd(H,n,p.ids,row,w);
  for(let j=0;j<m;j++)rhs[p.ids[j]]-=w*row[j]*vals[k];}
  if(wall>0){for(let [k,line] of curvRows(p,z)){
    let cases=[];
    if(Math.abs(k)>target)cases.push([wall,k-Math.sign(k)*target]);
    if(cones && p.row.Kg>1e-10 && -p.side*k<p.row.Kg/2.7+.02)cases.push([wall*(1+p.row.Kg),k+p.side*(p.row.Kg/2.7+.02)]);
    for(let [weight,excess] of cases){
      outerAdd(H,n,p.ids,line,weight);
      for(let j=0;j<m;j++)rhs[p.ids[j]]-=weight*line[j]*excess;
    }
  }}
  for(let der=3;der<6;der++){
   let ww=reg*[1/p.row.e**2,2/(p.row.e*p.row.g),1/p.row.g**2][der-3],vec=p.jets[der];
   for(let axis=0;axis<3;axis++){let row=new Float64Array(m);for(let j=0;j<m;j++)row[j]=vec[3*j+axis];outerAdd(H,n,p.ids,row,ww);}
  }
 }
 let max=0;for(let i=0;i<n;i++)max=Math.max(max,H[i*n+i]);
 for(let i=0;i<n;i++)H[i*n+i]+=1e-10*max;
 // Positive normal system with the original radial bandwidth.
 const band=cones?Math.max(...pts.map(p=>p.ids.length?p.ids.at(-1)-p.ids[0]:0)):Math.min(n,4*pts[0].jets[0].length); // a loose upper bound; the dense row has exact mathematical zeros.
 for(let i=0;i<n;i++)for(let j=Math.max(0,i-band);j<=i;j++){
  let a=H[i*n+j];
  for(let k=Math.max(0,i-band);k<j;k++)a-=H[i*n+k]*H[j*n+k];
  if(i===j&&!(a>0))throw Error('nonpositive physical normal '+i);
  H[i*n+j]=i===j?Math.sqrt(a):a/H[j*n+j];
 }
 function inverse(b){
  let x=Float64Array.from(b);
  for(let i=0;i<n;i++){for(let j=Math.max(0,i-band);j<i;j++)x[i]-=H[i*n+j]*x[j];x[i]/=H[i*n+i];}
  for(let i=n-1;i>=0;i--){for(let j=i+1;j<Math.min(n,i+band+1);j++)x[i]-=H[j*n+i]*x[j];x[i]/=H[i*n+i];}
  return x;
 }
 return {d:inverse(rhs),inverse};
}
function merit(q,K){return q[0]+.13*Math.max(0,q[1]-K)+.1*q[2];}
function stage(state,side,h,opts){
 let nd=(opts.spans-3)*(3*opts.nmode+2),c=opts.warm?Float64Array.from(opts.warm):new Float64Array(nd);
 let fit=nodes(state,h,side,opts,.28,.35),valid=nodes(state,h,side,{...opts,rad:opts.rad+3,angles:opts.angles+3},.72,.69);
 let all=[...fit,...valid],val=scores(all,c),history=[val.peaks];
 for(let it=0;it<opts.steps;it++){
  let op=normal(fit,c,val.peaks[0],opts.reg,opts.wall,opts.target,opts.knots);
  let best=null;
  for(let alpha of [1,.55,.25,.1,.04,.014]){
   let q=Float64Array.from(c,(x,i)=>x+alpha*op.d[i]);
   let si=scores(all,q);
   const improve=opts.knots?(merit(si.peaks,opts.K)<merit(val.peaks,opts.K)*(1-1e-6)&&si.peaks[0]<Math.max(opts.gramCap,val.peaks[0]+.000001)):
       si.peaks[0]<val.peaks[0];
   const better=(!best||(opts.knots?merit(si.peaks,opts.K)<merit(best.s.peaks,opts.K):si.peaks[0]<best.s.peaks[0]));
   if(improve&&better&&si.peaks[1]<=Math.max(opts.K,val.peaks[1]+.00001))best={q,s:si,alpha};
  }
  if(!best)break;c=best.q;val=best.s;history.push([...val.peaks,best.alpha]);
 }
 return {c:Array.from(c),history,where:val.where};
}

function interpolate(rows,t){
 let n=rows.length,p=rows[0].length,s=t*(n-1),i=Math.min(n-2,Math.floor(s)),a=s-i,b=1-a;
 if(a===0)return rows[i];if(a===1)return rows[i+1];
 const diag=new Float64Array(n),second=Array.from({length:n},()=>new Float64Array(p));
 for(let j=1;j<n-1;j++){
  diag[j]=1/(4-diag[j-1]);
  for(let k=0;k<p;k++)second[j][k]=diag[j]*(6*(rows[j+1][k]-2*rows[j][k]+rows[j-1][k])-second[j-1][k]);
 }
 for(let j=n-2;j>0;j--)for(let k=0;k<p;k++)second[j][k]-=diag[j]*second[j+1][k];
 return Float64Array.from(rows[i],(x,k)=>b*x+a*rows[i+1][k]+(b**3-b)*second[i][k]/6+(a**3-a)*second[i+1][k]/6);
}
function observe(state,o,C,nt,nr,na){
 let out={gram:[0,null],K:[0,null],minSigned:[10,null],maxDebt:[-10,null],unchanged:[]};
 for(let side of [-1,1])for(let n=0;n<nt;n++){
  let t=n/(nt-1),h=Math.PI*t/3,c=interpolate(C[side<0?0:1],t);
  const tr=edge(state,h,side,56),L=Math.round(o.seedLeft*state.N),left=Math.round(o.left*state.N);
  let ix=[...Array(nr).keys()].map(i=>Math.round(state.N*(.21+.79*(i+.723)/nr)));
  ix.push(state.N,left,L);
  for(let i=0;i<=o.spans;i++){const v=o.left+(1-o.left)*i/o.spans;
      const x=v*state.N;ix.push(Math.floor(x),Math.ceil(x));}
  ix=[...new Set(ix)].sort((a,b)=>a-b);
  for(let a=0;a<na;a++){
    const u=h+(Math.PI/3)*(a+.219)/na,delta=evalEdge(tr,u),m=angularBasis(u,h,o.nmode);
    for(let x of ix){
      let v=x/state.N,z=six(state,x,L,side,delta,u,h),rb=radialTable(v,o.left,o.spans);
      for(let [i,rs] of rb)for(let j=0;j<m.length;j++){
       let coeff=c[i*m.length+j];for(let dir=0;dir<3;dir++){
        z[0][dir]+=coeff*rs[0]*m[j][0][dir];z[1][dir]+=coeff*rs[1]*m[j][0][dir];
        z[2][dir]+=coeff*rs[0]*m[j][1][dir];z[3][dir]+=coeff*rs[2]*m[j][0][dir];
        z[4][dir]+=coeff*rs[1]*m[j][1][dir];z[5][dir]+=coeff*rs[0]*m[j][2][dir];
       }
      }
      let row=state.native[x],stat=measure(z,row);
      if(stat[0]>out.gram[0])out.gram=[stat[0],[side,t,v,u]];
      if(stat[1]>out.K[0])out.K=[stat[1],[side,t,v,u]];
      if(row.Kg>1e-10){
       let [,V,U,A,B,D]=z,E=dot(V,V),F=dot(V,U),G=dot(U,U),det=E*G-F*F,n=unit(cross(V,U));
       let l=dot(n,A),m=dot(n,B),d=dot(n,D),tr=(l*G-2*m*F+d*E)/det,di=Math.sqrt(Math.max(0,tr*tr-4*(l*d-m*m)/det));
       let sm=(-side*tr-di)/2,debt=row.Kg/2.7-sm;
       if(sm<out.minSigned[0])out.minSigned=[sm,[side,t,v,u]];
       if(debt>out.maxDebt[0])out.maxDebt=[debt,[side,t,v,u]];
      }
    }
  }
 }
 return out;
}
function sha256(data){
 const primes=[];for(let k=2;primes.length<64;k++)if(!primes.some(p=>p*p<=k&&k%p===0))primes.push(k);
 const K=primes.map(p=>Math.floor((Math.cbrt(p)%1)*2**32)>>>0);
 let H=primes.slice(0,8).map(p=>Math.floor((Math.sqrt(p)%1)*2**32)>>>0);
 const bytes=new Uint8Array(Math.ceil((data.length+9)/64)*64);bytes.set(data);bytes[data.length]=128;
 const dv=new DataView(bytes.buffer);dv.setUint32(bytes.length-8,Math.floor(data.length/2**29),false);dv.setUint32(bytes.length-4,data.length*8>>>0,false);
 const rot=(x,n)=>(x>>>n)|(x<<(32-n));
 for(let i=0;i<bytes.length;i+=64){
  let W=new Uint32Array(64);for(let j=0;j<16;j++)W[j]=dv.getUint32(i+4*j,false);
  for(let j=16;j<64;j++){let x=W[j-15],y=W[j-2];
   W[j]=(W[j-16]+(rot(x,7)^rot(x,18)^(x>>>3))+W[j-7]+(rot(y,17)^rot(y,19)^(y>>>10)))>>>0;}
  let [a,b,c,d,e,f,g,h]=H;
  for(let j=0;j<64;j++){let T1=(h+(rot(e,6)^rot(e,11)^rot(e,25))+((e&f)^(~e&g))+K[j]+W[j])>>>0,
   T2=((rot(a,2)^rot(a,13)^rot(a,22))+((a&b)^(a&c)^(b&c)))>>>0;
   [h,g,f,e,d,c,b,a]=[g,f,e,(d+T1)>>>0,c,b,a,(T1+T2)>>>0];}
  H=H.map((x,k)=>(x+[a,b,c,d,e,f,g,h][k])>>>0);
 }
 return H.map(x=>x.toString(16).padStart(8,'0')).join('');
}
function tensorSHA(C){
 let nums=C.flat(2),buf=new ArrayBuffer(nums.length*8),view=new DataView(buf);nums.forEach((x,i)=>view.setFloat64(8*i,x,true));return sha256(new Uint8Array(buf));
}
const settings={left:.22,seedLeft:.65,nmode:5,spans:15};
function produce(pass,folder){
 const fs=require('fs'),path=require('path'),state=setup(2048),coarse=pass==='coarse';
 if(!coarse&&pass!=='knots')throw Error('use coarse or knots');
 fs.mkdirSync(folder,{recursive:true});
 const options=coarse?{rad:23,angles:19,steps:18,reg:3e-7,wall:.003,target:2.50,K:2.69,knots:false}:
 {rad:20,angles:15,steps:12,reg:1e-6,wall:.004,target:2.55,K:2.67,gramCap:.045,knots:true};
 const ns=coarse?5:9,C=[],history=[];
 const prior=coarse?null:JSON.parse(fs.readFileSync(path.join(folder,'coarse-field.json'),'utf8'));
 if(prior&&tensorSHA(prior.C)!==prior.sha)throw Error('invalid first-stage controls');
 for(const side of [-1,1]){const blocks=[];for(let i=0;i<ns;i++){
   const h=Math.PI*i/(3*(ns-1)),warm=prior?interpolate(prior.C[side<0?0:1],i/(ns-1)):null;
   const result=stage(state,side,h,{...settings,...options,warm});blocks.push(result.c);
   history.push(result.history);console.log(JSON.stringify({side,i,steps:result.history.length-1,terminal:result.history.at(-1)}));
 }C.push(blocks);}
 const sha=tensorSHA(C),used=history.reduce((n,s)=>n+s.length-1,0);
 fs.writeFileSync(path.join(folder,pass+'-field.json'),JSON.stringify({pass,sha,prior:prior?.sha,C,history}));
 const stats=coarse?observe(state,settings,C,19,94,43):observe(state,settings,C,23,117,49);
 console.log(JSON.stringify({sha,used,stats,scope:'both modified exterior charts, all phases sampled, remaining original R447 charts unchanged'}));
}
module.exports={produce,stage,observe,nodes,values:current,curvRows,interpolate,tensorSHA,settings};
if(require.main===module)produce(process.argv[2],process.argv[3]);
