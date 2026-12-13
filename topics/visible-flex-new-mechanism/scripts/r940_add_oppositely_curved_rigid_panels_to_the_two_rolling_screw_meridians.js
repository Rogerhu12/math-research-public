'use strict';

const kernel = require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {controls} = require('./r940_keep_a_straight_exterior_channel_through_a_real_compact_inner_rolling_body_over_every_revised_screw_pitch.js');
const {relativeTongueTable} = require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {deflatedCenterJet} = require('./r940_certify_two_disjoint_complete_material_meridians_and_two_compression_disks_on_the_same_rolling_screw.js');

const angles = {
  sphere: {1: [[140,200,4], [200,280,4], [180,250,7]], 121: [[85,180,4], [180,275,4], [115,240,8], [170,190,12]]},
  saddle: {1: [[145,250,23]], 121: [[90,180,32], [180,270,32]]},
};

function priceWings(b, table, station, family) {
  const {I,Q,zero,one,pi,add,sub,mul,div,sq,scale,root,trig} = b.g;
  const R = Q(87,100), a = Q(90,100), threshold = sq(scale(R,2))[1];
  const F = table.world.length, anchorIndex = station*F/192, sphere = family === 'sphere';
  const plus = (x,y) => x.map((v,i) => add(v,y[i]));
  const minus = (x,y) => x.map((v,i) => sub(v,y[i]));
  const times = (s,x) => x.map(v => mul(s,v));
  const dot = (x,y) => x.reduce((s,v,i) => add(s,mul(v,y[i])),zero);
  const norm2 = x => x.reduce((s,v) => add(s,sq(v)),zero);
  const unit = x => times(div(one,root(norm2(x))),x);
  const cross = (a,b) => [sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))];
  function meet(x,y) {
    return x.map((v,i) => {
      const z = [Math.max(v[0],y[i][0]),Math.min(v[1],y[i][1])];
      if(z[0] > z[1]) throw Error('inconsistent independently enclosed material foot');
      return z;
    });
  }
  if(station === 1) {
    const jet = deflatedCenterJet(b,scale(table.dt,anchorIndex),table.H,zero,-1);
    if(!jet) throw Error('missing root-deflated normal at the second meridian');
    table.anchor.Np = meet(table.anchor.Np,jet.firstNormal);
    table.anchor.N = meet(table.anchor.N,jet.normal);
  }
  const N = table.anchor.N, E = unit(minus(table.anchor.T,times(R,table.anchor.Np)));
  const J = cross(E,N), O = minus(table.anchor.v[0],times(a,N));
  const circle = deg => {
    const p = mul(pi,Q(deg,180));
    return [trig(p,true),trig(p,false)];
  };
  function trigRange(u,v,coord) {
    const A = circle(u)[coord], B = circle(v)[coord];
    let lo = Math.min(A[0],B[0]), hi = Math.max(A[1],B[1]);
    for(let k=Math.ceil(u/90); k<=Math.floor(v/90); k++) {
      const n = (k%4+4)%4, val = coord===0 ? [1,0,-1,0][n] : [0,1,0,-1][n];
      lo = Math.min(lo,val);
      hi = Math.max(hi,val);
    }
    return [lo,hi];
  }
  const windows = angles[family][station].map(([lo,hi,p]) => {
    const boxes = [], top = sphere ? p : 0;
    for(let x=lo; x<hi; x+=5) {
      const ct = trigRange(x,Math.min(hi,x+5),0), st = trigRange(x,Math.min(hi,x+5),1);
      for(let y=-p; y<top; y+=2) {
        const cp = trigRange(y,Math.min(top,y+2),0), sp = trigRange(y,Math.min(top,y+2),1);
        if(sphere) boxes.push([mul(ct,cp),mul(st,cp),sp]);
        else boxes.push([ct,st,cp,sp]);
      }
    }
    return [circle(lo),circle(hi),circle(p),boxes];
  });
  const stats = windows.map(() => [Infinity,Infinity,Infinity,Infinity]);
  for(const sign of [-1,1]) {
    const ci = sign===-1 ? 2 : 1, rad = sphere ? sub(a,scale(R,sign)) : add(a,scale(R,sign));
    // Integrating the signed center derivative from the exact common frame
    // avoids separately subtracting the uncertain anchor in adjacent cells.
    const coordinates = new Map();
    for(const side of [-1,1]) {
      let A = [add(a,scale(R,sign)),zero,zero];
      for(let k=0; k<Math.ceil(F/8); k++) {
        const i=(anchorIndex+(side>0?k:-1-k)+F)%F, cell=table.world[i];
        const wi=[scale(table.dt,i)[0],scale(table.dt,i+1)[1]];
        const df=deflatedCenterJet(b,wi,table.H,cell.phase,sign);
        const np=df ? meet(cell.Np,df.firstNormal) : cell.Np;
        const tangent=plus(cell.T,times(scale(R,sign),np));
        const step=side>0 ? table.dt : scale(table.dt,-1);
        const Z=plus(A,times(step,[dot(tangent,N),dot(tangent,J),dot(tangent,E)]));
        coordinates.set(i,A.map((v,n)=>[Math.min(v[0],Z[n][0]),Math.max(v[1],Z[n][1])]));
        A=Z;
      }
    }
    function test(pos,arm,idx) {
      const d=minus(pos,O), raw=[dot(d,N),dot(d,J),dot(d,E)];
      const [x,y,z]=coordinates.has(idx) ? meet(raw,coordinates.get(idx)) : raw;
      const ds=meet([norm2(d)],[norm2([x,y,z])])[0], nr=add(sq(x),sq(y));
      const amp=root([Math.max(0,nr[0]),nr[1]]), az=I(Math.max(-z[0],z[1]));
      const v0=sphere ? add(ds,sq(rad)) : add(add(ds,sq(scale(a,2))),sq(rad));
      for(let i=0; i<windows.length; i++) {
        const [u,v,fp,boxes]=windows[i];
        let H=amp[1];
        if(sub(mul(u[0],y),mul(u[1],x))[1]<0 || sub(mul(x,v[1]),mul(y,v[0]))[1]<0) {
          H=Math.max(add(mul(x,u[0]),mul(y,u[1]))[1],add(mul(x,v[0]),mul(y,v[1]))[1]);
        }
        let gap;
        if(sphere) {
          const hh=I(H);
          const endpoint=H<=0 || sub(mul(az,fp[0]),mul(hh,fp[1]))[0]>0;
          const sp=endpoint ? add(mul(hh,fp[0]),mul(az,fp[1])) : root(add(sq(hh),sq(az)));
          gap=sub(v0,scale(mul(rad,sp),2))[0]-threshold;
        } else {
          const hh=sub(scale(a,2),I(H)), Z=I(-z[0]);
          let sp;
          if(Z[1]<=0 && hh[0]>=0) sp=hh;
          else if(hh[1]<=0 || sub(mul(Z,fp[0]),mul(hh,fp[1]))[0]>0) {
            const end=add(mul(hh,fp[0]),mul(Z,fp[1]));
            sp=[Math.min(hh[0],end[0]),Math.max(hh[1],end[1])];
          } else sp=root(add(sq(hh),sq(Z)));
          gap=sub(sub(v0,scale(mul(a,I(H)),4)),scale(mul(rad,sp),2))[0]-threshold;
        }
        if(gap<.015) {
          let lower=Infinity;
          for(const n of boxes) {
            let newCenter;
            if(sphere) newCenter=times(rad,n);
            else {
              const rho=sub(scale(a,2),mul(rad,n[2]));
              newCenter=[mul(rho,n[0]),mul(rho,n[1]),mul(rad,n[3])];
            }
            const dx=sq(sub(x,newCenter[0])), dy=sq(sub(y,newCenter[1])), dz=sq(sub(z,newCenter[2]));
            lower=Math.min(lower,add(add(dx,dy),dz)[0]-threshold);
            if(lower<=gap) break;
          }
          gap=Math.max(gap,lower);
        }
        const slot=(arm?2:0)+(sign===-1?0:1);
        stats[i][slot]=Math.min(stats[i][slot],gap);
      }
    }
    for(let i=0; i<F; i++) {
      const cell=table.world[i], wi=[scale(table.dt,i)[0],scale(table.dt,i+1)[1]];
      const df=deflatedCenterJet(b,wi,table.H,cell.phase,sign);
      const v=df ? meet(cell.v[ci],plus(cell.v[0],times(scale(R,sign),meet(cell.N,df.normal)))) : cell.v[ci];
      test(v,false,i);
    }
    const k=73*F/96,l=table.world[k-1],r=table.world[k],point=meet(l.v[ci],r.v[ci]),direction=meet(l.D,r.D);
    for(let i=0;i<32;i++) test(plus(point,times(mul(Q(6,5),[i/32,(i+1)/32]),direction)),true);
  }
  return {stats,minimum:Math.min(...stats.flat())};
}

function priceInitialInwardDiameters(b,t,station) {
 const {I,Q,zero,one,pi,add,sub,mul,div,sq,scale,root,trig}=b.g,R=Q(87,100),a=Q(9,10),k=add(a,R),F=t.world.length;
 const vsub=(x,y)=>x.map((v,i)=>sub(v,y[i])),vmul=(s,x)=>x.map(v=>mul(s,v)),vadd=(x,y)=>x.map((v,i)=>add(v,y[i])),dot=(x,y)=>x.reduce((s,v,i)=>add(s,mul(v,y[i])),zero),n2=x=>x.reduce((s,v)=>add(s,sq(v)),zero),cross=(a,b)=>[sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))];
 const N=t.anchor.N,E0=vsub(t.anchor.T,vmul(R,t.anchor.Np)),E=vmul(div(one,root(n2(E0))),E0),J=cross(E,N),O=vsub(t.anchor.v[0],vmul(a,N));
 function trigSpan(l,u,c){const p=mul(pi,[Q(l,180)[0],Q(u,180)[1]]);return trig(p,c);}
 const boxes=[],[lo,hi,p]=station===121?[90,270,32]:[145,250,23];
 for(let i=lo;i<hi;i+=3){const C=trigSpan(i,Math.min(i+3,hi),true),S=trigSpan(i,Math.min(i+3,hi),false);for(let v=-p;v<0;v++){const rr=sub(scale(a,2),mul(k,trigSpan(v,v+1,true)));boxes.push([mul(rr,C),mul(rr,S),mul(k,trigSpan(v,v+1,false))]);}}
 const maxRad=root(sub(add(sq(scale(a,2)),sq(k)),scale(mul(mul(a,k),trig(mul(pi,Q(p,180)),true)),4)))[1],stats=[0,0];let pairs=0;
 function check(pos,arm){const d=vsub(pos,O),raw=[dot(d,N),dot(d,J),dot(d,E)],coarse=add(root(n2(d)),I(maxRad))[1];
 if(coarse<=6.85){stats[arm]=Math.max(stats[arm],coarse);return;}
 let best=0;for(const q of boxes)best=Math.max(best,n2(vsub(raw,q))[1]);pairs+=boxes.length;stats[arm]=Math.max(stats[arm],root([0,best])[1]);}
 for(const v of t.world)check(v.v[2],0);
 const j=73*F/96,L=t.world[j-1],U=t.world[j],meet=(a,b)=>a.map((v,i)=>[Math.max(v[0],b[i][0]),Math.min(v[1],b[i][1])]),P=meet(L.v[2],U.v[2]),D=meet(L.D,U.D);
 for(let i=0;i<32;i++)check(vadd(P,vmul(mul(Q(6,5),[i/32,(i+1)/32]),D)),1);
 return {station,maxRad,stats,pairs};
}

function integratedPanels(b) {
 const {Q,I,pi,zero,add,sub,mul,scale,sq,trig}=b.g;
 const rad=deg=>mul(pi,Q(deg,180)), a2=sq(Q(9,10));
 let positive=zero,negative=zero,saddleArea=zero;
 for(const [span,latitude] of [[20,12],[105,8],[65,4],[70,7],[70,4]]) {
   positive=add(positive,mul(rad(span),trig(rad(latitude),false)));
 }
 for(const [span,latitude] of [[180,32],[105,23]]) {
   const p=rad(latitude),d=rad(span),sn=trig(p,false);
   negative=add(negative,mul(d,sn));
   saddleArea=add(saddleArea,mul(a2,mul(d,sub(scale(p,2),sn))));
 }
 return {positive,negative,sphereArea:mul(a2,positive),saddleArea,area:add(mul(a2,positive),saddleArea)};
}

function coverWings(family,station,start,end) {
  if(!(family in angles) || !angles[family][station]) throw Error('unknown wing');
  const {base,cfg}=kernel.certifiedBase(),cache=new Map(),out=[];
  function get(F,s) {
    const key=F+'x'+s;
    if(!cache.has(key)) cache.set(key,kernel.makeSharedLatitudeTable(base,F,s));
    return cache.get(key);
  }
  for(let ix=start;ix<=end;ix++) {
    const ca=controls[ix], cb=controls[ix+1], leaves=[],fail=[];
    let visits=0;
    function walk(k,d) {
      const n=2**d;
      const lo=base.g.Q(ca.h*n+k*(cb.h-ca.h),1000*n)[0];
      const hi=base.g.Q(ca.h*n+(k+1)*(cb.h-ca.h),1000*n)[1];
      const width=family==='sphere' ? (hi<1?.025:hi<1.4?.009:hi<1.52?.003:.0018)
                                   : (hi<1?.03:hi<1.4?.012:hi<1.52?.005:.0024);
      if(hi-lo>width) {walk(2*k,d+1);walk(2*k+1,d+1);return;}
      const F=station===121&&hi<1.3 ? 1536 : (family==='sphere'&&station===1&&hi<-.12 ?4608:3072);
      const s=24,b=get(F,s),table=relativeTongueTable(b,cfg,lo,hi,F,s,station,192);
      const r=priceWings(b,table,station,family);
      visits++;
      if(r.minimum>.0003) {leaves.push([k,d,F,s,r.stats]);return;}
      if(d>=8) {fail.push([k,d,F,s,r.minimum,r.stats]);return;}
      walk(2*k,d+1);
      walk(2*k+1,d+1);
    }
    walk(0,0);
    if([...leaves,...fail].reduce((sum,row)=>sum+2**(-row[1]),0)!==1) throw Error('incomplete pitch segment');
    out.push({station,ix,visits,leaves,fail});
  }
  return out;
}

function priceOpenLine(b,t,station,ca,cb,l,u) {
 const {I,Q,zero,one,pi,add,sub,mul,div,sq,scale,root,trig}=b.g,R=Q(87,100),a=Q(9,10),rad=add(a,R);
 const minus=(x,y)=>x.map((v,i)=>sub(v,y[i])),plus=(x,y)=>x.map((v,i)=>add(v,y[i])),sv=(s,x)=>x.map(v=>mul(s,v)),dot=(x,y)=>x.reduce((s,v,i)=>add(s,mul(v,y[i])),zero),n2=x=>x.reduce((s,v)=>add(s,sq(v)),zero),cross=(a,b)=>[sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))],unit=x=>sv(div(one,root(n2(x))),x),N=t.anchor.N,E=unit(minus(t.anchor.T,sv(R,t.anchor.Np))),J=cross(E,N),O=minus(t.anchor.v[0],sv(a,N));
 const blend=(x,y)=>add(Q(x,1000),mul([l,u],Q(y-x,1000))),axis=ca.e.map((x,i)=>blend(x,cb.e[i])),point=ca.p.map((x,i)=>blend(x,cb.p[i])),cs=trig(t.absPose.angle,true),sn=trig(t.absPose.angle,false),rot=v=>[sub(mul(cs,v[0]),mul(sn,v[1])),add(mul(sn,v[0]),mul(cs,v[1])),v[2]],ro=rot(O);
 ro[2]=add(ro[2],t.absPose.z);
 const origin=cross(minus(ro,point),axis),xn=cross(rot(N),axis),xj=cross(rot(J),axis),xe=cross(rot(E),axis),ax=n2(axis),[p,q,h]=station===1?[145,250,23]:[90,270,32];
 const trigRange=(x,y,ch)=>trig(mul(pi,[Q(x,180)[0],Q(y,180)[1]]),ch);
 let least=Infinity;
 for(let x=p;x<q;x+=6){const ct=trigRange(x,Math.min(x+6,q),true),st=trigRange(x,Math.min(x+6,q),false),angle=plus(sv(ct,xn),sv(st,xj));for(let y=-h;y<0;y+=3){const cp=trigRange(y,Math.min(0,y+3),true),sp=trigRange(y,Math.min(0,y+3),false),rho=sub(scale(a,2),mul(rad,cp)),C=plus(origin,plus(sv(rho,angle),sv(mul(rad,sp),xe)));least=Math.min(least,root(div(n2(C),ax))[0]);}}
 return {least};
}

function coverOpenLine(start,end){const w=kernel,{base,cfg}=w.certifiedBase(),F=1536,s=16,b=w.makeSharedLatitudeTable(base,F,s),out=[];for(let ix=start;ix<=end;ix++){const ca=controls[ix],cb=controls[ix+1],leaves=[],failed=[];let visits=0;function walk(k,d){const n=2**d,g=b.g,lo=g.Q(ca.h*n+k*(cb.h-ca.h),1000*n)[0],hi=g.Q(ca.h*n+(k+1)*(cb.h-ca.h),1000*n)[1];if(hi-lo>(hi>1.45?.006:.035)){walk(2*k,d+1);walk(2*k+1,d+1);return;}const values=[121,1].map(j=>priceOpenLine(b,relativeTongueTable(b,cfg,lo,hi,F,s,j,192),j,ca,cb,k/n,(k+1)/n).least);visits++;if(Math.min(...values)>1.75001){leaves.push([k,d,...values]);return;}if(d>=9){failed.push([k,d,...values]);return;}walk(2*k,d+1);walk(2*k+1,d+1);}walk(0,0);if([...leaves,...failed].reduce((a,v)=>a+2**(-v[1]),0)!==1)throw Error('incomplete exterior-line clock');out.push({ix,visits,leaves,failed});}return out;}

function initial() {
  const {base,cfg}=kernel.certifiedBase(),F=3072,s=32,b=kernel.makeSharedLatitudeTable(base,F,s);
  const h=b.g.Q(-245,1000);
  return {diameters:[121,1].map(j=>priceInitialInwardDiameters(b,relativeTongueTable(b,cfg,h[0],h[1],F,s,j,192),j)), integrals:integratedPanels(b)};
}

if(require.main===module) {
  const [mode,station,start,end]=process.argv.slice(2);
  if(mode==='initial') console.log(JSON.stringify(initial()));
  else if(mode==='line') console.log(JSON.stringify(coverOpenLine(Number(station||0),Number(start||11))));
  else console.log(JSON.stringify(coverWings(mode,Number(station),Number(start||0),Number(end||11))));
}
module.exports={priceWings,coverWings,coverOpenLine,initial};