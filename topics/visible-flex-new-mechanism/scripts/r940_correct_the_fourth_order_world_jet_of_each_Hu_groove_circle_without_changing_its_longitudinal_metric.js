// Use the attained closed ring and an actual periodic C² transverse field.
function fourthGroove(base) {
  const {val,add,sub,mul,div,scale,coefficients}=base.jet;
  const dot=(a,b)=>a.reduce((sum,x,i)=>sum+x*b[i],0);
  function squareRoot(a){
    const r=Math.sqrt(a[0]),d=a[1]/(2*r);
    return [r,d,(a[2]-2*d*d)/(2*r)];
  }
  function proposed(r){
    const J=r.Jjet, w2=add(mul(r.W[0],r.W[0]),mul(r.W[1],r.W[1]));
    const D=scale(div(w2,J),-1);
    const tang=(J[0]*D[1]-3*D[0]*J[1])/2;
    const dtang=(J[0]*D[2]-2*D[1]*J[1]-3*D[0]*J[2])/2;
    const nearzero=.06; // Fixed physical taper where the transverse curvature vanishes.
    if(r.curvature<=nearzero)return [0,0];
    const q=Math.min(1,(r.curvature-nearzero)/.30);
    const cutoff=q*q*q*(10+q*(-15+6*q));
    const norm=(dtang+3*r.W.reduce((s,v)=>s+v[1]*v[1],0)+4*J[1]*D[1])/r.curvature;
    const A=w2[0]/(J[0]*J[0]);
    return r.W.map((w,i)=>cutoff*(tang*r.T[i][0]+norm*r.N[i][0]+A*w[0]));
  }
  function rawBasis(x){
    const q=Math.abs(x),sg=Math.sign(x);
    if(q>=2)return [0,0,0];
    if(q>=1){const p=2-q;return [p**3/6,-sg*p*p/2,p];}
    return [2/3-q*q+q**3/2,sg*(-2*q+1.5*q*q),-2+3*q];
  }
  function ringCorrection(old,moving,t,n){
    const h=base.bend/n;
    // Both open arcs have independent physical components. Leaving two
    // knot cells next to each end empty preserves the complete flat faces.
    const data=[[],[]];
    for(let side=0;side<2;side++){
      const lo=(side+1)*base.straight+side*base.bend;
      for(let j=2;j<=n-2;j++){
        const v=lo+j*h;
        data[side][j]=t===0?[0,0]:proposed(base.geometry(old.ring(v),moving.ring(v)));
      }
    }
    return function field(v){
      v=((v%base.period)+base.period)%base.period;
      const value=[val(0),val(0)];
      for(let side=0;side<2;side++){
        const loc=(v-(side+1)*base.straight-side*base.bend)/h;
        if(loc<=0||loc>=n)continue;
        const start=Math.max(2,Math.floor(loc)-1),end=Math.min(n-2,Math.floor(loc)+2);
        for(let j=start;j<=end;j++){
          const w=rawBasis(loc-j);w[1]/=h;w[2]/=h*h;
          for(let k=0;k<2;k++)value[k]=add(value[k],scale(w,data[side][j][k]));
        }
      }
      return value;
    };
  }
  const nodes=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],
    gw=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
  function corrected(r,U,gain,limit,integration){
    const J=r.Jjet,A=div(add(mul(r.W[0],r.W[0]),mul(r.W[1],r.W[1])),mul(J,J));
    function frame(s,needSecond){
      const z=scale(A,s*s),co=coefficients(z,0),si=coefficients(z,1);
      const a=s*s/(limit*limit),h=gain*s**3/(6*(1+a));
      const q=[co,...r.W.map((w,i)=>div(add(scale(mul(si,w),s),scale(U[i],h)),J))];
      const norm=squareRoot(q.reduce((a,v)=>add(a,mul(v,v)),val(0)));
      const ds=q.map(v=>mul(J,div(v,norm)));
      if(!needSecond)return ds;
      const dh=gain*s*s*(3+a)/(6*(1+a)**2);
      const d=[-s*A[0]*si[0],...r.W.map((w,i)=>(co[0]*w[0]+dh*U[i][0])/J[0])];
      const u=q.map(v=>v[0]/norm[0]),inner=dot(u,d);
      return {ds,dss:d.map((v,i)=>J[0]*(v-u[i]*inner)/norm[0])};
    }
    return {J:r.J,at(s){
      if(gain===0)return r.at(s);
      const pos=[val(0),...r.Y.map(v=>v.slice())];
      for(let j=0;j<integration;j++){
        const h=s/(2*integration),mid=(2*j+1)*h;
        for(let k=0;k<4;k++)for(const sign of [-1,1]){
          const d=frame(mid+sign*h*nodes[k],false);
          d.forEach((v,i)=>{pos[i]=add(pos[i],scale(v,h*gw[k]));});
        }
      }
      const {ds,dss}=frame(s,true);
      return [pos.map(v=>v[0]),ds.map(v=>v[0]),pos.map(v=>v[1]),dss,ds.map(v=>v[1]),pos.map(v=>v[2])];
    }};
  }
  // Finite gains and damping lengths are true world parameters, rather than
  // independent per material site fits. All use the same preserved initial body.
  function scan(nv,times,widths,states,integration=1){
    const old=base.makeArc(0,13),samples=[0,base.straight,base.straight+base.bend,2*base.straight+base.bend];
    for(let i=0;i<nv;i++)samples.push(base.period*(i+.3497)/nv);
    const before=samples.map(v=>old.ring(v));
    const result=states.map(()=>widths.map(()=>[0,0,0]));
    for(const t of times){
      const moving=base.makeArc(t,13);
      const cb=ringCorrection(old,moving,t,120);
      samples.forEach((v,i)=>{
        const r=base.geometry(before[i],moving.ring(v)),u=cb(v);
        states.forEach(([gain,limit],j)=>{
          const body=corrected(r,u,gain,limit,integration);
          widths.forEach((s,k)=>{
            const val=base.price(body,s);
            for(let b=0;b<3;b++)result[j][k][b]=Math.max(result[j][k][b],val[b]);
          });
        });
      });
    }
    return states.map((z,i)=>({gain:z[0],length:z[1],rows:widths.map((v,k)=>[v,...result[i][k]])}));
  }
  return {scan,proposed,ringCorrection,corrected};
}
if(typeof module!=="undefined"&&require.main===module){
  const base=require('./r940_bend_a_complete_closed_section_of_the_Hu_groove_through_its_true_material_axial_sliding_and_price_every_spatial_jet.js');
  const widths=[.001,.0025,.005,.01,.025,.05,.1,.2,.4];
  const result=fourthGroove(base).scan(320,Array.from({length:13},(_,i)=>i/12),widths,[[0,.03],[.5,.025],[1,.025],[1,.05]],2);
  console.log(JSON.stringify(result,null,2));
}