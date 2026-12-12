function findHuRigidFaceShiftWindows(base,balanced,screw,t,pitches,yaws,cuts,ns=9,ne=120,nv=9){
 const R=.270259,old=balanced.make(0,22),st=base.straight,B=base.bend,P=base.period,k=base.elbow,j=x=>1-k*old.ring(x).x;
 const ss=Array.from({length:ns},(_,i)=>.8*i/(ns-1)-.4),e=[];
 for(let i=0;i<ne;i++){const z=2*(i+.5)/ne-1,a=i*2.39996322972865,r=Math.sqrt(1-z*z);e.push([r*Math.cos(a),r*Math.sin(a),z]);}
 const dot=(a,b)=>a.reduce((x,v,i)=>x+v*b[i],0),angle=(a,b)=>Math.acos(Math.max(-1,Math.min(1,dot(a,b)))),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
 const yaw=(x,c,s)=>[c*x[0]+s*x[2],x[1],-s*x[0]+c*x[2]];
 const norm=(u,v)=>{const a=cross(u,v),h=Math.hypot(...a);return a.map(q=>q/h);};
 function support(L,A,B){
   if(Math.abs(A-B)>L/R+1e-10)return -10;
   if(R*(A+B)<=L)return L-R*(A+B-Math.sin(A)-Math.sin(B));
   return R*(Math.sin(A)+Math.sin(B)-2*Math.sin(.5*(A+B-L/R)));
 }
 function subtract(windows,l,u){
  const result=[];for(const [a,b] of windows){if(l>=b||u<=a)result.push([a,b]);else {if(l>=a)result.push([a,l]);if(u<=b)result.push([u,b]);}}
  return result;
 }
 const kt=k*(1-t);
 const near=ss.map(s=>{const a=kt*s,U=[Math.cos(a),Math.sin(a),0],V=[0,0,1],C=[kt===0?s:Math.sin(a)/kt,kt===0?0:2*Math.sin(a/2)**2/kt,st/2];
  return {C,U,V,N:norm(U,V)};
 });
 const rows=[];
 for(const cut of cuts){
  const v=st+cut*B,values=Array.from({length:660},(_,i)=>j(st+(i+.5)*cut*B/660)),J=j(v);
  const costs=ss.map((s,i)=>{let l=0,h=.99999999;for(let it=0;it<53;it++){const m=(l+h)/2,ds=cut*B*values.reduce((a,j)=>a+m/(j*Math.sqrt(j*j-m*m)),0)/values.length;if(ds<i*.8/(ns-1))l=m;else h=m;}
   return [l,cut*B*values.reduce((a,j)=>a+j/Math.sqrt(j*j-l*l),0)/values.length];});
  const nearPaths=[];
  for(let i=0;i<ns;i++)for(let l=0;l<ns;l++){const [u,L]=costs[Math.abs(l-i)],p=u*Math.sign(l-i),A=near[i],ua=A.U.map((z,q)=>p*z+Math.sqrt(1-p*p)*A.V[q]);nearPaths.push({i,l,p,L,ua,theta:e.map(d=>angle(ua,d))});}
  for(const pitch of pitches){
   const shell=screw(base,balanced,pitch),boundary=ss.map(s=>shell.at(v).at(s)),fixed=[];
   for(let n=0;n<=nv;n++){const pos=v+(P-cut*B-v)*n/nv,lat=shell.at(pos);for(const s of ss){const [C,U,V]=lat.at(s);fixed.push([C,norm(U,V)]);}}
   for(const turn of yaws){const c=Math.cos(turn),si=Math.sin(turn);let lower=-1.6,upper=1,mustTurn=0;
    for(const path of nearPaths){
     const {i,l,p,L,ua,theta}=path,A=near[i],b=boundary[l],D=yaw(b[0],c,si).map((x,i)=>x-A.C[i]),ub=yaw(b[1].map((x,i)=>p*x/(J*J)+Math.sqrt(1-(p/J)**2)*b[2][i]),c,si);
     mustTurn=Math.max(mustTurn,R*angle(ua,ub)-L);
     for(let n=0;n<e.length;n++){const d=e[n],room=support(L,theta[n],angle(d,ub))-dot(d,D);
       if(d[1]>1e-10)upper=Math.min(upper,room/d[1]);else if(d[1]<-1e-10)lower=Math.max(lower,room/d[1]);else if(room<0)lower=Infinity;
     }
    }
    let windows=mustTurn<1e-9&&lower<=upper?[[lower,upper]]:[];
    for(const [p0,n0] of fixed){if(!windows.length)break;const q=yaw(p0,c,si),u=yaw(n0,c,si);
     for(const a of near){if(!windows.length)break;
      for(const h of [-.5*st,0,.5*st]){const d=[q[0]-a.C[0],q[1]-a.C[1],q[2]-h],d2=dot(d,d);
       for(const N of [u,a.N])for(const sig of [-1,1]){
        const b=d[1]-sig*R*N[1],z=d2-2*sig*R*dot(N,d),s=b*b-z;
        if(s>0){const w=Math.sqrt(s);windows=subtract(windows,-b-w,-b+w);}
       }
      }
     }
    }
    rows.push({cut,pitch,turn,lower,upper,mustTurn,windows});
   }
  }
 }
 return rows;
}
module.exports=findHuRigidFaceShiftWindows;
if(require.main===module){
 const base=require('./r940_bend_a_complete_closed_section_of_the_Hu_groove_through_its_true_material_axial_sliding_and_price_every_spatial_jet.js');
 const balanced=require('./r940_balance_each_Hu_groove_curvature_birth_inside_its_own_ramp_and_keep_two_complete_width_sectors_exact.js')(base);
 const screw=require('./r940_continue_the_positive_side_of_the_Hu_elbow_through_two_moving_parabolic_stations_as_an_exact_open_screw_patch.js');
 const oldSweep=findHuRigidFaceShiftWindows(base,balanced,screw,1,[0,.12,.3,.55,.8],[-.7,-.3,0,.12,.3,.7],[.7,.8,.91,1],7,62,8);
 const newMotion=[0,.25,.5,.75,1].map(t=>findHuRigidFaceShiftWindows(base,balanced,screw,t,[.55*t],[-.3*t],[.95,.97,.985,1],13,196,15));
 console.log(JSON.stringify({oldSweep,newMotion}));
}
