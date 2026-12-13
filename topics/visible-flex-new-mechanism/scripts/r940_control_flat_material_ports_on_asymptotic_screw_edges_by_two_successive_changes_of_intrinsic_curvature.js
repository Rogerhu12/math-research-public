'use strict';
const {certifiedBase}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {localTongueFrame}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {deflatedCenterJet}=require('./r940_certify_two_disjoint_complete_material_meridians_and_two_compression_disks_on_the_same_rolling_screw.js');

// Angles are in half degrees, latitudes in hundredths of pi, and stage factors in thousandths.
function verifyPorts(cases,maxDepth=16,sharpen=false){
  const {base,cfg}=certifiedBase();
  const {Q,I,pi,zero,one,add,sub,div,mul,sq,scale,neg,root,trig}=base.g;
  const abs=v=>[Math.max(0,v[0],-v[1]),Math.max(-v[0],v[1])];
  const dot=(x,y)=>x.map((v,i)=>mul(v,y[i])).reduce(add);
  const hull=(a,b)=>[a[0],b[1]];
  const meet=(x,y)=>{const r=[Math.max(x[0],y[0]),Math.min(x[1],y[1])];if(r[0]>r[1])throw Error('inconsistent directed bounds');return r;};
  const extrema=new Map();
  function extremum(x){if(!extrema.has(x))extrema.set(x,base.analytic.extrema(I(x)));return extrema.get(x);}
  function pitch(index,count){
    const h=hull(Q(-245*count+1802*index,1000*count),Q(-245*count+1802*(index+1),1000*count));
    const low=extremum(abs(h)[0]),high=extremum(abs(h)[1]);
    return {h,h2:sq(h),om:hull(low.omega,high.omega),peak:hull(high.peak,low.peak)};
  }
  const trig2=t=>{const x=mul(pi,Q(t,360));return [trig(x,true),trig(x,false)];};
  return cases.map(([w0,w1,first,frac,second])=>{
    const [c,s]=trig2(first),[C,S]=trig2(second),[cd,sd]=trig2(second-first),f=Q(frac,1000);
    const record={w0,w1,first,frac,second,visits:0,leaves:0,failed:0,minFirst:1e10,minSecond:1e10,minTransverse:1e10,maxIntermediate:0,maxFlat:0};
    function price(i,n,j,k,level){
      record.visits++;
      const H=pitch(i,n),h=H.h,w=mul(pi,hull(Q(w0*k+(w1-w0)*j,100*k),Q(w0*k+(w1-w0)*(j+1),100*k)));
      const d=base.analytic.evaluate(w),K=neg(div(sub(d.jpp,div(mul(d.jp,d.Kp),scale(d.K,2))),mul(d.j,d.K)));
      const rk=root(d.K),J=sq(d.j),gg=root(sub(J,H.h2)),m=div(mul(H.om,h),J),v=localTongueFrame(base,cfg,H,w);
      const bank=div(add(mul(gg,v.T[1]),mul(h,v.T[2])),d.j);
      const trn=abs(div(sub(mul(c,rk),mul(s,bank)),root(add(d.K,sq(bank)))))[0];
      let q=neg(div(mul(mul(H.om,gg),v.n[0]),J));
      const wall=div(one,Q(92,100))[1];
      let l=[-wall,wall];
      if(abs(q)[0]>0)l=meet(l,div(add(K,sq(m)),q));
      // At a turning latitude the analytic signed square root directly gives the radial normal and its first derivative.
      if(l[1]-l[0]>.02||abs(q)[0]<.055){
        const df=deflatedCenterJet(base,w,H,zero,-1);
        if(df){
          q=meet(q,neg(div(mul(mul(H.om,gg),df.normal[0]),J)));
          if(abs(q)[0]>0)l=meet(l,div(add(K,sq(m)),q));
          const Np=df.firstNormal.map((x,j)=>meet(x,v.Np[j]));
          const F=[div(mul(d.j,d.jp),mul(mul(H.om,gg),rk)),div(mul(gg,v.up),rk),div(add(v.zp,mul(h,v.up)),rk)];
          l=meet(l,neg(div(add(dot(Np,F),mul(bank,m)),rk)));
        }
      }
      const aa=add(add(mul(sq(c),q),scale(mul(mul(c,s),m),2)),mul(sq(s),l));
      let middle=Infinity,flat=Infinity,amin=0,bmin=0;
      if(abs(aa)[0]>0){
        const bb=add(mul(mul(s,c),sub(l,q)),mul(sub(sq(c),sq(s)),m));
        const k1=mul(f,K),dq=div(mul(sub(f,one),K),aa),d1=div(add(k1,sq(bb)),aa),trace=add(add(q,l),dq);
        const qr=add(mul(cd,aa),mul(sd,bb)),lr=add(mul(cd,bb),mul(sd,d1));
        const bbase=add(add(mul(sq(C),q),scale(mul(mul(C,S),m),2)),mul(sq(S),l));
        const a2=meet(add(mul(cd,qr),mul(sd,lr)),add(bbase,mul(dq,sq(sd))));
        if(abs(a2)[0]>0){
          amin=abs(aa)[0];bmin=abs(a2)[0];
          const discriminant=sub(sq(trace),scale(k1,4)); 
          middle=scale(add(abs(trace),root([Math.max(0,discriminant[0]),discriminant[1]])),.5)[1];
          flat=Math.min(abs(sub(trace,div(k1,a2)))[1],div(add(sq(qr),sq(lr)),abs(a2))[1]);
          if(sharpen){
            // The update is rank one. On a semidefinite intermediate form, a Rayleigh quotient of S_1^2 against |S_1| cannot exceed its norm.
            middle=Math.min(middle,add(I(wall),abs(dq))[1]);
            if(k1[0]>=0)flat=Math.min(flat,middle);
          }
        }
      }
      if(trn>.001&&middle<1.13&&flat<1.13){
        record.leaves++;record.minFirst=Math.min(record.minFirst,amin);record.minSecond=Math.min(record.minSecond,bmin);
        record.minTransverse=Math.min(record.minTransverse,trn);record.maxIntermediate=Math.max(record.maxIntermediate,middle);record.maxFlat=Math.max(record.maxFlat,flat);return;
      }
      if(level>=maxDepth){record.failed++;if(!record.example)record.example={i,n,j,k,h,w,aa,q,l,m,K,flat,middle,trn};return;}
      if(level%2===0){price(2*i,2*n,j,k,level+1);price(2*i+1,2*n,j,k,level+1);}
      else{price(i,n,2*j,2*k,level+1);price(i,n,2*j+1,2*k,level+1);}
    }
    for(let i=0;i<36;i++)for(let j=0;j<8;j++)price(i,36,j,8,0);
    return record;
  });
}
function oneStage(cases,nt=384,nw=64) {
 const {base,cfg}=certifiedBase(),{Q,I,pi,zero,one,add,sub,div,mul,sq,scale,neg,root,trig}=base.g;
 const norm=v=>root(v.map(sq).reduce(add)),abs=x=>[Math.max(0,x[0],-x[1]),Math.max(-x[0],x[1])];
 const data=cases.map(([w0,w1,direction])=>({w0,w1,direction,minimumEntry:Infinity,minimumTransverse:Infinity,maximumFlat:0,failed:0}));
 for(let hidx=0;hidx<nt;hidx++){
   const h=[Q(-245*nt+1802*hidx,1000*nt)[0],Q(-245*nt+1802*(hidx+1),1000*nt)[1]];
   const lo=base.analytic.extrema(I(Math.max(0,h[0],-h[1]))),hi=base.analytic.extrema(I(Math.max(-h[0],h[1]))),H={h,h2:sq(h),om:[lo.omega[0],hi.omega[1]],peak:[hi.peak[0],lo.peak[1]]};
   for(const z of data){
     const angle=mul(pi,Q(z.direction,360)),c=trig(angle,true),s=trig(angle,false);
     for(let i=0;i<nw;i++){
       const w=mul(pi,[Q(z.w0*nw+(z.w1-z.w0)*i,100*nw)[0],Q(z.w0*nw+(z.w1-z.w0)*(i+1),100*nw)[1]]);
       const d=base.analytic.evaluate(w),k=neg(div(sub(d.jpp,div(mul(d.jp,d.Kp),scale(d.K,2))),mul(d.j,d.K)));
       const j2=sq(d.j),gap=root(sub(j2,H.h2)),m=div(mul(H.om,h),j2),v=localTongueFrame(base,cfg,H,w);
       const q=neg(div(mul(mul(H.om,gap),v.n[0]),j2));
       if(abs(q)[0]===0){z.failed++;continue;}
       const l=div(add(k,sq(m)),q),first=add(mul(q,c),mul(m,s)),second=add(mul(m,c),mul(l,s)),a=add(mul(first,c),mul(second,s));
       const aa=abs(a);if(aa[0]===0){z.failed++;continue;}
       const ray=div(add(sq(first),sq(second)),aa)[1],other=abs(sub(add(q,l),div(k,a)))[1];
       const e=div(add(mul(v.T[1],gap),mul(v.T[2],h)),d.j),trans=abs(div(sub(mul(c,root(d.K)),mul(s,e)),norm(v.T)))[0];
       z.minimumEntry=Math.min(z.minimumEntry,aa[0]);z.minimumTransverse=Math.min(z.minimumTransverse,trans);
       z.maximumFlat=Math.max(z.maximumFlat,Math.min(ray,other));
     }
   }
 }
 return data;
}

function verify() {
  const first=oneStage([[110,115,0],[165,175,-25]],256,32);
  const second=verifyPorts([[328,332,235,950,45],[332,337,230,950,40],[383,387,20,500,200],[387,391,15,500,205]],12);
  if(first.some(row=>row.failed||row.minimumEntry<=0||row.minimumTransverse<=0||row.maximumFlat>=1.13)||
     second.some(row=>row.failed||row.minFirst<=0||row.minSecond<=0||row.minTransverse<=0))
    throw Error('an open port condition was not certified');
  return {first,second};
}
if(require.main===module) console.log(JSON.stringify(verify(),null,2));
module.exports={oneStage,verifyPorts,verify};