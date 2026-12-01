'use strict';

const K = require('./3f95_r262_fixed_extreme_ray_kernel.cjs');
const dot=(x,y)=>x.reduce((s,a,i)=>s+a*y[i],0);

function ray(v,u,reference,sign,rotation) {
  if(sign!==1&&sign!==-1)throw Error('one spectral sign required');
  const [e,f,g]=reference, a=Math.sqrt(e), b=f/a, c=Math.sqrt(g-b*b);
  if(!(a>0&&c>0))throw Error('the immutable reference metric must be positive');
  const first=v.map(z=>z/a);
  const second=u.map((z,i)=>(z-b*first[i])/c);
  const E=dot(first,first)-1,F=dot(first,second),G=dot(second,second)-1;
  const angle=.5*Math.atan2(2*sign*F,sign*(E-G));
  const s=Math.cos(angle),t=Math.sin(angle);
  const p=s/a-t*b/(a*c),q=t/c;
  const w=v.map((x,i)=>p*x+q*u[i]),co=Math.cos(rotation),si=Math.sin(rotation);
  const local=[co*w[0]+si*w[1],-si*w[0]+co*w[1],w[2]];
  return {p,q,value:sign*(dot(w,w)-1),world:local.map(x=>2*sign*x)};
}

// The caller supplies the actual angular vectors from its own stored basis.
// Bprime is the derivative in spline coordinate q. qPrime converts it to
// the meridional material parameter used for the two physical tangents.
function row(site,sign) {
  const d=ray(site.V,site.U,site.reference,sign,site.rotation);
  return {time:site.time, index:site.index,
    rad:site.B.map((b,j)=>[d.p*site.qPrime*site.Bprime[j],d.q*b]),
    az:site.F.map((x,k)=>[x,site.Fprime[k]]),world:d.world,value:d.value};
}

function reconstruct(rows,weights,scalar,trust) {
  const radial=weights.radial,N=radial.length,T=weights.time.length,A=weights.angular.length;
  const out=new Float64Array(T*N*A*3);
  for(let i=0;i<rows.length;i++){
    if(scalar[i]===0)continue;
    const m=rows[i], smooth=new Float64Array(2*N);
    for(let r=0;r<N;r++)for(let j=0;j<m.index.length;j++){
      const h=radial[(r-m.index[j]+N)%N];
      smooth[2*r]+=h*m.rad[j][0];smooth[2*r+1]+=h*m.rad[j][1];
    }
    for(let l=0;l<T;l++){
      const coef=-trust*scalar[i]*m.time[l]*weights.time[l];
      for(let r=0;r<N;r++)for(let k=0;k<A;k++){
        const s=coef*weights.angular[k]*(smooth[2*r]*m.az[k][0]+smooth[2*r+1]*m.az[k][1]);
        const pos=((l*N+r)*A+k)*3;
        for(let c=0;c<3;c++)out[pos+c]+=s*m.world[c];
      }
    }
  }
  return out;
}

function contract(row,controls,N,A) {
  let total=0;
  for(let l=0;l<row.time.length;l++)for(let j=0;j<row.index.length;j++)
    for(let k=0;k<A;k++){
      const pos=((l*N+row.index[j])*A+k)*3;
      const mix=row.rad[j][0]*row.az[k][0]+row.rad[j][1]*row.az[k][1];
      for(let c=0;c<3;c++)total+=row.time[l]*mix*row.world[c]*controls[pos+c];
    }
  return total;
}

function direction(rows,weights,trust,steps,tolerance) {
  const kernel=K.gram(rows,weights), dual=K.solve(rows,kernel,trust,steps,tolerance);
  const d=reconstruct(rows,weights,dual.weights,trust);
  const predicted=rows.map((r,i)=>r.value+contract(r,d,weights.radial.length,weights.angular.length));
  const error=predicted.reduce((a,x,i)=>Math.max(a,
    Math.abs(x-(rows[i].value-trust*dot(kernel[i],dual.weights)))),0);
  if(error>2e-11*(1+Math.max(0,...rows.map(x=>Math.abs(x.value)))))
    throw Error('explicit full control re-contraction differs from factored proposal');
  return {controls:d,summary:{control_shape:[weights.time.length,weights.radial.length,weights.angular.length,3],
    contacts:rows.length,affine_peak:dual.predicted_peak,affine_gap:dual.numerical_affine_gap,
    active_contacts:dual.weights.filter(w=>w>0).length,kernel_reconstruction_error:error}};
}


function fixture(){
  const rotate=(v,h)=>[Math.cos(h)*v[0]-Math.sin(h)*v[1],
    Math.sin(h)*v[0]+Math.cos(h)*v[1],v[2]];
  const sites=[];
  for(let i=0;i<17;i++){
    const v=.25+.21*i,u=.11+.69*i,h=.1+(i%7)*.15,mu=.06,r=.37,R=.86;
    const p=u-h+mu*v,rr=R+r*Math.cos(v),rp=-r*Math.sin(v),co=Math.cos(p),si=Math.sin(p);
    const V=[rp*co-mu*rr*si+.003*h*(2*Math.cos(2*v)*co-mu*Math.sin(2*v)*si),
      rp*si+mu*rr*co+.002*h*(-Math.sin(v)*Math.sin(2*p)+2*mu*Math.cos(v)*Math.cos(2*p)),
      r*Math.cos(v)+.006*h*(1+mu)*Math.cos(v+p)];
    const U=[-rr*si-.003*h*Math.sin(2*v)*si,rr*co+.004*h*Math.cos(v)*Math.cos(2*p),
      .006*h*Math.cos(v+p)];
    const q=v+.1*Math.sin(v),z=u-h;
    sites.push({V:rotate(V,h),U:rotate(U,h),reference:[r*r+rr*rr*mu*mu,rr*rr*mu,rr*rr],
      rotation:h,time:[h,h*(2*h-1)],index:[0,1,2],B:[1,Math.cos(q),Math.sin(q)],
      Bprime:[0,-Math.sin(q),Math.cos(q)],qPrime:1+.1*Math.cos(v),
      F:[1,Math.cos(z),Math.sin(z),Math.cos(2*z)],Fprime:[0,-Math.sin(z),Math.cos(z),-2*Math.sin(2*z)],
      signs:[-1,1]});
  }
  const rows=sites.flatMap(s=>s.signs.map(k=>row(s,k)));
  const weights={radial:[1,.1,.1],angular:[1,.8,.8,.25],time:[1,.6]};
  const proposal=direction(rows,weights,.0003,20000,1e-14);
  function update(s,alpha){
    const dv=[0,0,0],du=[0,0,0];
    for(let l=0;l<2;l++)for(let j=0;j<3;j++)for(let k=0;k<4;k++)for(let c=0;c<3;c++){
      const a=proposal.controls[((l*3+j)*4+k)*3+c]*s.time[l];
      dv[c]+=a*s.qPrime*s.Bprime[j]*s.F[k];du[c]+=a*s.B[j]*s.Fprime[k];
    }
    const v=rotate(dv,s.rotation),u=rotate(du,s.rotation);
    return {...s,V:s.V.map((x,i)=>x+alpha*v[i]),U:s.U.map((x,i)=>x+alpha*u[i])};
  }
  let fd=0,normalization=0;
  for(let j=0;j<sites.length;j++)for(let a=0;a<2;a++){
    const s=sites[j],sg=s.signs[a],d=ray(s.V,s.U,s.reference,sg,s.rotation),[e,f,g]=s.reference;
    normalization=Math.max(normalization,Math.abs(d.p*d.p*e+2*d.p*d.q*f+d.q*d.q*g-1));
    const evaluate=ss=>sg*(ss.V.reduce((z,x,i)=>z+(d.p*x+d.q*ss.U[i])**2,0)-1);
    const deriv=(evaluate(update(s,.1))-evaluate(update(s,-.1)))/.2;
    fd=Math.max(fd,Math.abs(deriv-contract(rows[2*j+a],proposal.controls,3,4)));
  }
  const old=Math.max(...rows.map(x=>x.value));
  const after=Math.max(...sites.flatMap(s=>{
    const a=update(s,1);return a.signs.map(sign=>row(a,sign).value);
  }));
  if(normalization>1e-13||fd>1e-12||!(after<old))throw Error('nonzero analytic torus fixture');
  return {...proposal.summary,analytic_sites:sites.length,old_actual:old,new_actual:after,
    reference_unit_error:normalization,signed_physical_fd_error:fd,production_accepts:0};
}

module.exports={ray,row,reconstruct,contract,direction,fixture};
if(require.main===module && process.argv.length===2)console.log(JSON.stringify(fixture()));
else if(require.main===module) {
  const fs=require('fs'), os=require('os'), crypto=require('crypto');
  if(os.endianness()!=='LE')throw Error('little endian output required');
  const input=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
  const rows=input.sites.flatMap(p=>p.signs.map(s=>row(p,s)));
  const result=direction(rows,input.weights,input.trust,input.steps,input.tolerance);
  const bytes=Buffer.from(result.controls.buffer);
  fs.writeFileSync(process.argv[3],bytes);
  console.log(JSON.stringify({...result.summary,control_sha256:crypto.createHash('sha256').update(bytes).digest('hex')}));
}
