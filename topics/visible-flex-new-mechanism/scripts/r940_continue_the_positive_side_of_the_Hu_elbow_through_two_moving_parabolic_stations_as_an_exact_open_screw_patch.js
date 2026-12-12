// One open far shell can have its own screw even though a single screw on the full closed section cannot unfold the protected face.
function makeHuOpenScrew(base,balanced,pitch,cutFraction=.46){
  const old=balanced.make(0,22),k=base.elbow,a=.28,B=base.bend,st=base.straight;
  const center=1-k*old.ring(st+B/2).x,dk=k*a,p2=pitch*pitch;
  const left=st+cutFraction*B,right=base.period-cutFraction*B,mid=st+B+st/2;
  function stationary(c){const j=center-dk*c;return c*j*(j*j-p2)-dk*p2*(1-c*c);}
  if(Math.abs(pitch)>.85||cutFraction>.49||(cutFraction<.42&&cutFraction!==0))throw Error('outside the tracked strip input');
  let lo=0,hi=.18;for(let i=0;i<72;i++){const mid=(lo+hi)/2;if(stationary(mid)>0)hi=mid;else lo=mid;}
  const c0=pitch===0?0:(lo+hi)/2,J0=center-dk*c0,omega=k*Math.sqrt((1-c0*c0)/(1-p2/(J0*J0))),h=k*k/(omega*omega);
  const b2=h*dk*dk,b1=-2*h*center*dk+2*c0*b2,b0=h*center*center+(1-h)*dk*dk+2*c0*b1-c0*c0*b2;
  const or=1/k;
  function jets(v){
    const input=old.ring(v),J=1-k*input.x,J1=-k*input.c,J2=k*input.s*input.curvature[0],D=Math.sqrt(J*J-p2);
    const r=D/omega,r1=J*J1/(omega*D),r2=J*J2/(omega*D)-p2*J1*J1/(omega*D**3);
    const c=input.s,cp=input.c*input.curvature[0],u=(v<st+B?v-st:base.period-v);
    const plateau=u>=.3*B-1e-13&&u<=.7*B+1e-13;
    let z1,z2;
    if(plateau){
      const q=Math.sqrt(b0+c*(b1+c*b2));z1=(c-c0)*q/J;
      z2=cp*(q+(c-c0)*(b1+2*c*b2)/(2*q))/J-z1*J1/J;
    }else{
      const H=1-p2/(J*J)-J1*J1/(omega*omega);
      if(H<=0)throw Error('the square-root branch has left the regular far shell');
      z1=Math.sign(c-c0)*Math.sqrt(H);z2=(p2*J1/(J**3)-J1*J2/(omega*omega))/z1;
    }
    const v1=-pitch*z1/(omega*r*r),v2=-pitch/omega*(z2/(r*r)-2*z1*r1/(r*r*r));
    return {r,r1,r2,z1,z2,v1,v2,J};
  }
  const nodes=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],weights=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
  function integral(l,u){
    const mid=(l+u)/2,half=(u-l)/2;let Z=0,V=0;
    for(let i=0;i<4;i++)for(const s of [-1,1]){const j=jets(mid+s*half*nodes[i]);Z+=weights[i]*j.z1;V+=weights[i]*j.v1;}return [Z*half,V*half];
  }
  // Integrate both continuous primitives with all initial spline joins as nodes.
  const breaks=[left,st+.15*B,st+.3*B,st+.7*B,st+.85*B,st+B,mid,2*st+B,2*st+1.15*B,2*st+1.3*B,2*st+1.7*B,2*st+1.85*B,right].filter(v=>v>=left&&v<=right).sort((a,b)=>a-b);
  const xs=[breaks[0]];
  for(let i=1;i<breaks.length;i++){
    const n=Math.ceil((breaks[i]-breaks[i-1])/(.045*B));
    for(let j=1;j<=n;j++)xs.push(breaks[i-1]+j*(breaks[i]-breaks[i-1])/n);
  }
  let values=[[0,0]];for(let i=1;i<xs.length;i++){const d=integral(xs[i-1],xs[i]);values.push(d.map((z,j)=>z+values.at(-1)[j]));}
  const im=xs.findIndex(v=>Math.abs(v-mid)<1e-11),shift=values[im];
  function at(v){
    if(v<left-1e-12||v>right+1e-12)throw Error('outside the exact open meridian');
    let l=0,u=xs.length-1;while(u-l>1){const m=(u+l)>>1;if(xs[m]<=v)l=m;else u=m;}
    const add=integral(xs[l],v),Z=values[l][0]+add[0]-shift[0],V=values[l][1]+add[1]-shift[1];
    const {r,r1,r2,z1,z2,v1,v2,J}=jets(v);
    return {J,at(s){
      const q=omega*s+V,si=Math.sin(q),co=Math.cos(q),A=r2-r*v1*v1,C=2*r1*v1+r*v2;
      return [[r*si,or-r*co,Z+pitch*s],[omega*r*co,omega*r*si,pitch],[r1*si+r*v1*co,-r1*co+r*v1*si,z1],
        [-omega*omega*r*si,omega*omega*r*co,0],[omega*(r1*co-r*v1*si),omega*(r1*si+r*v1*co),0],
        [A*si+C*co,-A*co+C*si,z2]];
    }};
  }
  return {at,jets,omega,c0,left,right,mid,initial:old};
}
if(typeof module!=='undefined')module.exports=makeHuOpenScrew;
if(typeof module!=='undefined'&&require.main===module){
  const base=require('./r940_bend_a_complete_closed_section_of_the_Hu_groove_through_its_true_material_axial_sliding_and_price_every_spatial_jet.js');
  const balanced=require('./r940_balance_each_Hu_groove_curvature_birth_inside_its_own_ramp_and_keep_two_complete_width_sectors_exact.js')(base);
  for(const pitch of [0,.1,.2,.4,.6,.8]){
    const sh=makeHuOpenScrew(base,balanced,pitch),tally={pitch,omega:sh.omega,c0:sh.c0,gram:0,focal:0};
    for(let j=0;j<=120;j++){
      const v=sh.left+(sh.right-sh.left)*j/120,g=sh.at(v);
      for(const s of [-.4,0,.4]){const [err,f]=base.price(g,s);tally.gram=Math.max(tally.gram,err);tally.focal=Math.max(tally.focal,f);}
    }
    console.log(tally);
  }
}
