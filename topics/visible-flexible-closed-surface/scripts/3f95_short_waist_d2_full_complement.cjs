'use strict';
const base=require('./3f95_short_waist_d2_periodic_cauchy_positions.cjs');
const geom=require('./3f95_short_waist_nonplanar_inversion_cauchy.cjs');
// Freeze one set of spatial Cauchy rows regardless of the observation grid.
function nativeRows(o) {
 const native=[],n=o.sourceAngles;
 const res=geom.solve({...o,angles:n,panels:o.sourcePanels,onRow:({v,state,shooting:g})=>{
   const jets=[];
   for(let i=0;i<n;i++){
     const get=k=>state[2+k*n+i],m=get(0),N=get(1),L=(g.K+m*m)/N;
     const p=[2,3,4].map(get),v=[5,6,7].map(get),normal=[11,12,13].map(get);
     jets.push([p,v.map(x=>g.w*x),v.map((x,k)=>g.wv*x+g.w*g.w*L*normal[k])]);
   }
   if(native.length===0){
     // In the signed meridian arclength atlas the first row has odd P,
     // even P_q and odd P_qq. The raw v atlas adds (400/391) P_v to
     // the last row's second derivative at this rim.
     const a=400/391;
     for(let i=0;i<n/2;i++)for(let k=0;k<3;k++){
       const left=jets[i],right=jets[i+n/2];
       const p=(left[0][k]-right[0][k])/2,t=(left[1][k]+right[1][k])/2;
       const z=(left[2][k]-right[2][k])/2;
       left[0][k]=p;right[0][k]=-p;left[1][k]=right[1][k]=t;
       left[2][k]=z+a*t;right[2][k]=-z+a*t;
     }
   }
   native.push({v,jets});
 }});
 return {native,res};
}
function resample(rows,n,offset) {
 const m=rows.length;
 if(n===m&&!offset)return rows;
 return Array.from({length:n},(_,i)=>{
   const x=2*Math.PI*(i+offset)/n, cell=Array.from({length:3},()=>[0,0,0]);
   for(let j=0;j<m;j++){
     const d=x-2*Math.PI*j/m;
     let v=1+Math.cos(m*d/2);
     for(let k=1;k<m/2;k++)v+=2*Math.cos(k*d);
     for(let k=0;k<3;k++)for(let a=0;a<3;a++)cell[k][a]+=v/m*rows[j][k][a];
   }return cell;
 });
}
const H0=1.25*base.basic(1).F;
function ring(side,v,plane,flat) {
 if(flat) return {r:v,z:plane*H0, rv:1,zv:0,rw:0,zw:0,w:1,wv:0};
 const q=base.basic(v), y=side*v*Math.sqrt(2-v*v), yv=side*2*(1-v*v)/Math.sqrt(2-v*v);
 const yw=side*(2*v*(1-v*v)/(2-v*v)**1.5-4*v/Math.sqrt(2-v*v));
 const b=side===1?(-.3883029695-.3883029692)/2:.2,R=side===1?1.12:1;
 const r=R+.75*y+b*y**6,ry=.75+6*b*y**5,rv=ry*yv,rw=ry*yw+30*b*y**4*yv*yv;
 const z=plane*(H0-1.25*q.F),zv=-plane*1.25*q.Fv,zw=-plane*1.25*q.Fw;
 const w=Math.hypot(rv,zv),wv=(rv*rw+zv*zw)/w;
 return {r,z,rv,zv,rw,zw,w,wv};
}
function coefficientEnd(body,n,offset) {
  const spectra=body.rows.at(-1);
  return Array.from({length:n},(_,i)=>{
    const angle=2*Math.PI*(i+offset)/n;
    return Array.from({length:3},(_,order)=>Array.from({length:3},(_,axis)=>{
      let value=0;
      for(let k=0;k<spectra[axis][order].length;k++)value+=spectra[axis][order][k]*(axis===1?Math.sin(k*angle):Math.cos(k*angle));
      return value;
    }));
  });
}
function full(options) {
 const {angles:n,delta}=options,b=1+delta,provided=options.fixedBand;
 if(provided && provided.knots.at(-1)!==b)throw Error('cut field does not end at this radius');
 const M=provided ? {native:[],res:null} : nativeRows(options);
 const cut=provided ? coefficientEnd(provided,n,options.offset||0) : resample(M.native.at(-1).jets,n,options.offset||0);
 const facets=[[1,b,0,-1,0],[1,1.12,1,-1,1],[-1,0,1,-1,0],[-1,1,0,1,0],[1,1,1.12,1,1],[1,0,b,1,0]];
 let S=0, rows=[];
 for(let j=0;j<facets.length;j++) {
   const [side,start,end,plane,flat]=facets[j],sgn=Math.sign(end-start),N=flat?options.flatSamples||20:options.junctions;
   const n0=128, step=(end-start)/n0, lengths=[0];
   const arc=(a,b)=>{
     if(flat)return Math.abs(b-a);
     const mid=(a+b)/2,half=(b-a)/2;
     let sum=0;
     for(const [x,w] of [[.3399810435848563,.6521451548625461],[.8611363115940526,.34785484513745385]])
       sum+=w*(ring(side,mid+half*x,plane,flat).w+ring(side,mid-half*x,plane,flat).w);
     return Math.abs(half)*sum;
   };
   for(let i=0;i<n0;i++)lengths.push(lengths[i]+arc(start+i*step,start+(i+1)*step));
   const selected=options.chartRadii?.[j];
   const vs=selected ? [start,...selected,end] : Array.from({length:N+1},(_,i)=>{
     const fraction=i===0?0:i===N?1:(i+(options.radialOffset||0))/N;
     return start+(end-start)*fraction;
   });
   for(let i=0;i<vs.length;i++) {
      const v=vs[i],ratio=selected ? (v-start)/(end-start) :
       i===0?0:i===N?1:(i+(options.radialOffset||0))/N;
      if(ratio < -2e-14 || ratio > 1+2e-14)throw Error('requested radius outside chart');
      const k=Math.max(0,Math.min(n0-1,Math.floor(ratio*n0)));
      const len=(selected ? v===end : i===N)?lengths[n0]:lengths[k]+arc(start+k*step,v);
      rows.push({j,S:S+len,v,zz:ring(side,v,plane,flat),sgn,side,plane,flat});
   }
   S+=lengths[n0];
 }
 function nominal(i,zz,sgn) {
   const {r,z,rv,zv,rw,zw,w,wv}=zz,t=2*Math.PI*(i+(options.offset||0))/n,sc=[Math.cos(t),Math.sin(t)];
   const vector=(r,z)=>[r*sc[0],r*sc[1],z];
   return [vector(r,z),vector(sgn*rv/w,sgn*zv/w),vector(rw/w**2-rv*wv/w**3,zw/w**2-zv*wv/w**3)];
 }
 function scalar(zz,sgn,k) {
   const x=k===2?[zz.z,zz.zv,zz.zw]:[zz.r,zz.rv,zz.rw],w=zz.w;
   return [x[0],sgn*x[1]/w,x[2]/w**2-x[1]*zz.wv/w**3];
 }
 function boundary(i,row,second) {
   const idx=second?(i+n/2)%n:i,sgn=second?-1:1,zz=row.zz;
   const orig=cut[idx],N=nominal(i,zz,row.sgn),[P,V,A]=orig;
   const actual=[P.map(x=>sgn*x),V.map(x=>sgn*row.sgn*x/zz.w),A.map((x,l)=>sgn*(x/zz.w**2-V[l]*zz.wv/zz.w**3))];
   const diff=actual.map((v,k)=>v.map((x,l)=>x-N[k][l]));
   for(let l=0;l<3;l++) {
      const [s,sd,sw]=scalar(zz,row.sgn,l),v0=diff[0][l]/s,v1=(diff[1][l]-sd*v0)/s;
      const v2=(diff[2][l]-sw*v0-2*sd*v1)/s;diff[0][l]=v0;diff[1][l]=v1;diff[2][l]=v2;
   }
   return diff;
 }
 const data=Array.from({length:n},(_,i)=>[boundary(i,rows[0],false),boundary(i,rows.at(-1),true)]);
 function HH0(t,m) {
   const [p,v,a]=m;const h=S;
   const d=10*p-4*h*v+h*h*a/2,e=-15*p+7*h*v-h*h*a,f=6*p-3*h*v+h*h*a/2;
   return [t**3*(d+t*(e+t*f)),t*t*(3*d+t*(4*e+5*t*f))/h,t*(6*d+t*(12*e+20*t*f))/(h*h)];
 }
 function HH(t,m) {
   const out=HH0(t,[m[0],0,0]);
   for(let j=1;j<=2;j++){
     let elem=[0,0,0];elem[j]=m[j];const h=HH0(t,elem),w=j===1?options.decay1:options.decay2;
     const s=(1-t)*S/w, e=Math.exp(-s*s),ed=2*s/w*e,ew=(4*s*s-2)/(w*w)*e;
     out[0]+=e*h[0];out[1]+=ed*h[0]+e*h[1];out[2]+=ew*h[0]+2*ed*h[1]+e*h[2];
   }
   return out;
 }
 const tables=[];

 for(const row of rows){
   const {zz,side,flat,v}=row,x=row.S/S;
   let e=1,g=zz.r*zz.r,fs=row.sgn*zz.rv/zz.w,fss=zz.rw/zz.w**2-zz.rv*zz.wv/zz.w**3;
   if(side===1&&!flat){
      if(v>1e-12){const z=base.metric(v,...base.inletShooting(1024,v));e=(z.w/zz.w)**2;g=z.f*z.f;fs=z.fp*row.sgn*z.w/zz.w;fss=-z.K*z.f*e+z.fp*(z.wv/zz.w**2-z.w*zz.wv/zz.w**3)}
      else{let a=1.12**4; e=1+9*a*a/320000;g*=1+a*a/320000}
   } else if(flat&&zz.r>1.02) {
     const r=zz.r,x=(r-1.02)/.1,pa=1.12**4,p=pa*1.12/3,w=.1,z=3*pa,t=3*8*.8*pa/1.12;
     const c3=10*p-4*w*z+w*w*t/2,c4=-15*p+7*w*z-w*w*t,c5=6*p-3*w*z+w*w*t/2;
     const C=x**3*(c3+x*(c4+x*c5)),Cp=x*x*(3*c3+x*(4*c4+x*5*c5))/w;
     const Cpp=x*(6*c3+x*(12*c4+20*x*c5))/(w*w);
     e+=Cp*Cp/320000;g+=9*C*C/320000;const fv=(r+9*C*Cp/320000)/Math.sqrt(g);
     fs=row.sgn*fv;fss=(1+9*(Cp**2+C*Cpp)/320000-fv*fv)/Math.sqrt(g);
   }
   const positions=data.map((ab,i)=>{
     const no=nominal(i,zz,row.sgn);const a=ab[0],b=ab[1];
     for(let l=0;l<3;l++){
       const L=HH(1-x,[a[0][l],-a[1][l],a[2][l]]),R=HH(x,[b[0][l],b[1][l],b[2][l]]);
       const q=R.map((v,k)=>v+(k===1?-L[k]:L[k])),[s,sd,sw]=scalar(zz,row.sgn,l);
       const om=Math.PI/S,ph=Math.PI*x,si=Math.sin(ph),co=Math.cos(ph),alpha=options.innerRelease||0;
       const g0=1-alpha*si**4,g1=-4*alpha*om*si**3*co,g2=-4*alpha*om**2*(3*si*si*co*co-si**4);
       const t0=s*q[0],t1=s*q[1]+sd*q[0],t2=s*q[2]+2*sd*q[1]+sw*q[0];
       no[0][l]+=g0*t0;no[1][l]+=g0*t1+g1*t0;no[2][l]+=g0*t2+2*g1*t1+g2*t0;
     }
     return no;
   });
   tables.push({s:row.S,v, positions, e,g,chart:row.j,sgn:row.sgn,r:zz.r});
 }
 return {tables,S,band:M.res,native:M.native};
}
module.exports={full,ring,resample,nativeRows,coefficientEnd};
