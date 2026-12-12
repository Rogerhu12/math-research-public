// Alternating coframe projection and integration on the four physical curvature-birth ramps.
function fitHuGrooveCartesianPatches(base,balanced){
  const extent=.4,width=balanced.transitions?.width??(.30*base.bend);
  const starts=balanced.transitions?.starts??[base.straight,base.straight+base.bend-width,2*base.straight+base.bend,2*base.straight+2*base.bend-width];
  const dot=(u,v)=>u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
  function cubic(q){
    const x=Math.abs(q),sg=Math.sign(q);if(x>=2)return [0,0,0];
    if(x>=1){const d=2-x;return [d**3/6,-sg*d*d/2,d];}
    return [2/3-x*x+x*x*x/2,sg*(-2*x+1.5*x*x),-2+3*x];
  }
  function rowAt(ns,nv,s,v){
    const hs=extent/ns,hv=width/nv,a=s/hs,b=v/hv,out=[];
    for(let i=Math.max(2,Math.floor(a)-1);i<=Math.min(ns+1,Math.floor(a)+2);i++){
      const [p,p1,p2]=cubic(a-i);
      for(let j=Math.max(2,Math.floor(b)-1);j<=Math.min(nv-2,Math.floor(b)+2);j++){
        const [q,q1,q2]=cubic(b-j);
        out.push({i:(i-2)*(nv-3)+j-2,b:[p*q,p1*q/hs,p*q1/hv,p2*q/(hs*hs),p1*q1/(hs*hv),p*q2/(hv*hv)]});
      }
    }
    return out;
  }
  function factor(A){
    const m=A.length,L=Array.from({length:m},()=>new Float64Array(m));
    for(let i=0;i<m;i++)for(let j=0;j<=i;j++){
      let x=A[i][j];for(let k=0;k<j;k++)x-=L[i][k]*L[j][k];
      if(i===j){if(!(x>1e-12))throw Error("singular integration matrix");L[i][j]=Math.sqrt(x);}
      else L[i][j]=x/L[j][j];
    }
    return b=>{
      const z=Float64Array.from(b);
      for(let i=0;i<m;i++){for(let k=0;k<i;k++)z[i]-=L[i][k]*z[k];z[i]/=L[i][i];}
      for(let i=m-1;i>=0;i--){for(let k=i+1;k<m;k++)z[i]-=L[k][i]*z[k];z[i]/=L[i][i];}
      return z;
    };
  }
  const old=balanced.make(0,18);
  function prepare(t,ns,nv,na,nb,damp){
    const mov=balanced.make(t,18),num=ns*(nv-3);
    return starts.map(lo=>{
      const A=Array.from({length:num},()=>new Float64Array(num)),pts=[];
      for(let j=0;j<nb;j++){
        const off=width*(j+.39)/nb,v=lo+off,r=base.geometry(old.ring(v),mov.ring(v)),J=r.J;
        for(let i=0;i<=na;i++){
          const s=extent*(i===na?1:(i+.38)/na),D=r.at(s),row=rowAt(ns,nv,s,off);
          const z=row.map(x=>({i:x.i,u:x.b[1]/J,v:x.b[2],p:damp*x.b[3]/(J*J),q:Math.SQRT2*damp*x.b[4]/J,h:damp*x.b[5]}));
          for(const x of z)for(const y of z)A[x.i][y.i]+=x.u*y.u+x.v*y.v+x.p*y.p+x.q*y.q+x.h*y.h;
          pts.push({z,U:D[1].map(x=>x/J),V:D[2]});
        }
      }
      for(let i=0;i<num;i++)A[i][i]+=1e-7;
      return {pts,solve:factor(A),num};
    });
  }
  function fit(t,ns,nv,na,nb,damp,steps){
    if(t===0)return starts.map(()=>Array.from({length:3},()=>new Float64Array(ns*(nv-3))));
    return prepare(t,ns,nv,na,nb,damp).map(({pts,solve,num})=>{
      let coef=Array.from({length:3},()=>new Float64Array(num));
      for(let it=0;it<steps;it++){
        const rhs=Array.from({length:3},()=>new Float64Array(num));
        for(const p of pts){
          const u=p.U.slice(),v=p.V.slice();
          for(const x of p.z)for(let k=0;k<3;k++){u[k]+=x.u*coef[k][x.i];v[k]+=x.v*coef[k][x.i];}
          const a=dot(u,u),b=dot(u,v),c=dot(v,v),det=Math.sqrt(Math.max(1e-26,a*c-b*b));
          const sum=Math.sqrt(a+c+2*det),den=det*sum;
          const u0=(c+det)/den,u1=-b/den,v1=(a+det)/den;
          for(let k=0;k<3;k++){
            const du=u0*u[k]+u1*v[k]-p.U[k],dv=u1*u[k]+v1*v[k]-p.V[k];
            for(const x of p.z)rhs[k][x.i]+=x.u*du+x.v*dv;
          }
        }
        const next=rhs.map(solve);
        for(let k=0;k<3;k++)for(let j=0;j<num;j++)coef[k][j]=.15*coef[k][j]+.85*next[k][j];
      }
      return coef;
    });
  }
  function train(nodes,ns,nv,na,nb,damp,steps){return {nodes,ns,nv,damp,steps,bank:nodes.map(t=>fit(t,ns,nv,na,nb,damp,steps))};}
  function check(coeff,times,widths,gains,nc){
    const {bank,nodes,ns,nv}=coeff,ans=gains.map(gain=>({gain,rows:widths.map(s=>({s,gram:0,focal:0,minJac:Infinity,maxAt:null,focusAt:null}))}));
    for(const t of times){
      let ti=0;while(ti+2<nodes.length&&t>nodes[ti+1])ti++;
      const mix=(t-nodes[ti])/(nodes[ti+1]-nodes[ti]),mov=balanced.make(t,18);
      for(let j=0;j<nc;j++){
        const v=base.period*(j+.7313)/nc,r=base.geometry(old.ring(v),mov.ring(v));
        const side=starts.findIndex(a=>v>a&&v<a+width);
        for(const [k,s] of widths.entries()){
          const orig=r.at(s),d=Array.from({length:6},()=>[0,0,0]);
          if(side>=0)for(const {i,b} of rowAt(ns,nv,s,v-starts[side])){
            for(let c=0;c<3;c++){
              const amp=(1-mix)*bank[ti][side][c][i]+mix*bank[ti+1][side][c][i];
              for(let h=0;h<6;h++)d[h][c]+=amp*b[h];
            }
          }
          for(const o of ans){
            const y=orig.slice(0,6).map((z,h)=>z.map((x,c)=>x+o.gain*d[h][c]));
            const val=base.price({J:r.J,at:()=>y},s),row=o.rows[k],A=y[1],B=y[2],jac=Math.hypot(A[1]*B[2]-A[2]*B[1],A[2]*B[0]-A[0]*B[2],A[0]*B[1]-A[1]*B[0])/r.J;
            if(val[0]>row.gram){row.gram=val[0];row.maxAt=[t,v];}if(val[1]>row.focal){row.focal=val[1];row.focusAt=[t,v];}
            row.minJac=Math.min(row.minJac,jac);
          }
        }
      }
    }
    return ans;
  }
  return {train,check,rowAt};
}
if(typeof module!=='undefined')module.exports=fitHuGrooveCartesianPatches;
if(typeof module!=='undefined'&&require.main===module){
 const base=require('./r940_bend_a_complete_closed_section_of_the_Hu_groove_through_its_true_material_axial_sliding_and_price_every_spatial_jet.js');
 const balanced=require('./r940_balance_each_Hu_groove_curvature_birth_inside_its_own_ramp_and_keep_two_complete_width_sectors_exact.js')(base);
 const fit=fitHuGrooveCartesianPatches(base,balanced);
 const coeff=fit.train([0,.25,.5,.75,1],6,12,16,29,.018,24);
 const result=fit.check(coeff,Array.from({length:13},(_,i)=>i/12),Array.from({length:17},(_,i)=>i*.025),[0,.5,.75,1],380);
 console.log(JSON.stringify(result,null,2));
}