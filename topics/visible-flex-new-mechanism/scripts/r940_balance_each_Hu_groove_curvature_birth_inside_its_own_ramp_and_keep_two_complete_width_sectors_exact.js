// A separate interpolation on each curvature birth ramp fixes the angular plateau exactly.
function balancedHuSections(base){
  const {val,add,sub,mul,div,scale}=base.jet,one=val(1);
  const a=.28,l=.30*base.bend;
  const choose=(n,k)=>{let c=1;for(let i=1;i<=k;i++)c*=((n-i+1)/i);return Math.round(c);};
  const pow=(q,k)=>{let z=one;for(let j=0;j<k;j++)z=mul(z,q);return z;};
  const tail=(q,k)=>{let y=val(0);for(let i=0;i<k;i++)y=add(y,scale(mul(pow(q,i),pow(sub(one,q),k-1-i)),choose(2*k-1,k+i)));return y;};
  const scalar=(p,k)=>{let u=0;for(let i=k;i<2*k;i++)u+=choose(2*k-1,i)*p**i*(1-p)**(2*k-1-i);return u;};
  function local(v){
    if(v>=l&&v<=base.bend-l)return null;
    const fromLeft=v<l,root=fromLeft?v:base.bend-v;
    const q=Math.min(1,Math.max(0,root/l)),low=q<=.5;
    return {p:low?q:1-q,d:(fromLeft?1:-1)*(low?1:-1)/l,low};
  }
  function rate(v,t){
    const loc=local(v);if(!loc)return 1/a;
    const p=loc.p,b=scalar(p,8),c=scalar(p,4),j=scalar(2*p,8);
    const h=p===0?0:(t===1?c:b/((1-t)+t*b/c));
    const f=(1-j)*h+j*((1-t)*b+t*c);
    return (loc.low?f:1-f)/a;
  }
  function values(v,t){
    const loc=local(v);if(!loc)return [val(1/a),one];
    const p=[loc.p,loc.d,0],p4=pow(p,4),b8=tail(p,8),b4=tail(p,4);
    const x=mul(mul(p4,p4),b8),y=mul(p4,b4),xy=mul(p4,div(b8,b4));
    const doubled=scale(p,2),t8=tail(doubled,8),j=mul(pow(doubled,8),t8);
    const jo=scale(mul(p4,mul(t8,div(b4,b8))),256);
    const den=add(val(1-t),scale(xy,t)),mix=add(scale(x,1-t),scale(y,t));
    const harmonic=t===1?y:div(x,den);
    const k=add(mul(sub(one,j),harmonic),mul(j,mix));
    if(!loc.low)return [scale(sub(one,k),1/a),div(sub(one,x),sub(one,k))];
    const ratio=div(den,add(sub(one,j),mul(den,add(scale(j,1-t),scale(jo,t)))));
    return [scale(k,1/a),ratio];
  }
  const profile={cuts:[l*.5,base.bend-l*.5],rate,values};
  const make=(t,n)=>base.makeArc(t,n,profile);
  function scan(times,widths,nv){
    const old=make(0,18),v=Array.from({length:nv},(_,i)=>base.period*(i+.28517)/nv);
    const p=v.map(z=>old.ring(z)),out=widths.map(s=>({s,exactSectorGram:0,wholeGram:0,exactSectorFocal:0,wholeFocal:0}));
    let ringClosure=0,turnError=0;
    for(const t of times){
      const moving=make(t,18);ringClosure=Math.max(ringClosure,moving.error);turnError=Math.max(turnError,moving.angleError);
      for(const [i,tau] of v.entries()){
        const u=tau%(base.bend+base.straight),rel=u-base.straight;
        const exact=u<=base.straight||(rel>l&&rel<base.bend-l);
        const jet=base.geometry(p[i],moving.ring(tau));
        for(const row of out){
          const cost=base.price(jet,row.s);
          row.wholeGram=Math.max(row.wholeGram,cost[0]);row.wholeFocal=Math.max(row.wholeFocal,cost[1]);
          if(exact){row.exactSectorGram=Math.max(row.exactSectorGram,cost[0]);row.exactSectorFocal=Math.max(row.exactSectorFocal,cost[1]);}
        }
      }
    }
    return {out,ringClosure,turnError,exactFraction:(.4*base.bend+base.straight)/(base.bend+base.straight)};
  }
  return {make,profile,scan};
}
if(typeof module!=="undefined")module.exports=balancedHuSections;
if(typeof module!=="undefined"&&require.main===module){
 const base=require('./r940_bend_a_complete_closed_section_of_the_Hu_groove_through_its_true_material_axial_sliding_and_price_every_spatial_jet.js');
 const b=balancedHuSections(base);console.log(JSON.stringify(b.scan(Array.from({length:21},(_,i)=>i/20),[0,.001,.004,.025,.05,.1,.2,.4],480),null,2));
}