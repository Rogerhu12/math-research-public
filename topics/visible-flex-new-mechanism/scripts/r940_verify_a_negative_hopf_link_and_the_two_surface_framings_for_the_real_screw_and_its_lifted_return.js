'use strict';
const {certifyCurrentMetric,input} = require('./r940_change_the_initial_screw_pitch_and_the_physical_meridian_after_the_four_ball_failure.js');
const {setup} = require('./r940_interval_geometry_of_the_two_lifted_helicoids_in_their_initial_rigid_placements.js');

function verifyInitialLink(base, choice=0, options={}) {
  const N=options.N||131072,nlat=options.latitudes||1024;
  const {I,Q,one,zero,pi,add,sub,neg,mul,div,sq,scale,root,trig}=base.g;
  const {evaluate}=base.analytic;
  const {p,h,T,omega,dt,step,H,coef,mat,transform,hull,shape,shearValue}=setup(base,choice,N,nlat);
  const vector=v=>mat.map(row=>row.map((a,j)=>mul(a,v[j])).reduce(add,zero));
  const rdir=choice===0?[3,5]:[-7,-11];
  const [nx,ny]=rdir;
  const ip=(a,b)=>a.map((x,i)=>mul(x,b[i])).reduce(add,zero);
  const cross=(a,b)=>[sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))];
  const n=[I(nx),I(ny),zero];
  const mid=v=>(v[0]+v[1])/2;
  const planar=v=>[sub(scale(v[0],ny),scale(v[1],nx)),v[2]];
  function derivative(ww,ns){
    const sh=trig(scale(ww,.5),false),ch=trig(scale(ww,.5),true),s=trig(ww,false),c=trig(ww,true),c2=trig(scale(ww,2),true);
    const l=[mul(Q(655,2000),ch),mul(Q(7*874,2000),mul(mul(sq(sh),sq(sq(sh))),ch)),
      mul(Q(123,1000),sub(mul(ch,c),scale(mul(sh,s),.5))),mul(Q(706,1000),c2)].reduce(add,zero);
    if(!ns)return l;
    return coef.reduce((v,b,i)=>{
      const k=(1+Math.floor(i/2))/2;return add(v,scale(mul(b,trig(scale(ww,k),i%2===1)),i%2?k:-k));
    },mul(Q(Math.round(100*p.meanShear),100),l));
  }
  function geometry(wbox,j,ns,U,Z) {
    const v=shape(j,wbox,ns),hs=ns?H:h,L=shearValue(j,wbox,ns),xi=add(L,U),ang=mul(omega,xi),co=trig(ang,true),si=trig(ang,false);
    const xx=[mul(v.r,co),mul(v.r,si),add(Z,mul(hs,xi))],nn=[sub(mul(v.nr,co),mul(v.nf,si)),add(mul(v.nr,si),mul(v.nf,co)),v.nz];
    const xp=add(derivative(wbox,ns),v.up),rp=div(mul(j.j,j.jp),mul(omega,root(sub(sq(j.j),T)))),az=mul(mul(v.r,omega),xp);
    const tang=[sub(mul(rp,co),mul(az,si)),add(mul(rp,si),mul(az,co)),add(v.zp,mul(hs,xp))];
    const xw=ns?transform(xx):xx,Tw=ns?vector(tang):tang,Nw=ns?vector(nn):nn;
    // The signs and winding of these coordinates compare the surface normal
    // to the projection-plane normal framing. No square root of |Tw| is needed.
    return {point:xw,point2:planar(xw),derivative2:planar(Tw),framing:[ip(Nw,cross(n,Tw)),ip(Nw,n)]};
  }
  function collect(ns){
    let tab=[],U=zero,Z=zero,ub=zero,zb=zero;
    for(let i=0;i<N;i++){
      const left=scale(dt,i),right=scale(dt,i+1),ww=[left[0],right[1]],d=evaluate(ww),v=shape(d,ww,ns);
      if(i%(N/nlat)===0){
        const q=geometry(left,evaluate(left),ns,U,Z);
        tab.push({vertex:q.point.map(a=>Math.round(mid(a)*1e6)),frame:q.framing.map(a=>Math.round(mid(a)*1e9))});
      }
      ub=hull(ub,add(U,mul([0,dt[1]],v.up)));zb=hull(zb,add(Z,mul([0,dt[1]],v.zp)));
      U=add(U,mul(dt,v.up));Z=add(Z,mul(dt,v.zp));
      if((i+1)%(N/nlat))continue;
      let k=tab.length-1,wbox=[scale(step,k)[0],scale(step,k+1)[1]],cell=geometry(wbox,evaluate(wbox),ns,ub,zb);
      tab[k].bounds=cell;ub=U;zb=Z;
    }
    for(let i=0;i<nlat;i++){
      const p=tab[i],q=tab[(i+1)%nlat],v=p.vertex.map(x=>Q(x,1000000)),w=q.vertex.map(x=>Q(x,1000000)),pv=planar(v),pw=planar(w);
      p.box=p.bounds.point.map((a,j)=>hull(hull(a,v[j]),w[j]));
      p.bounds2=p.bounds.point2.map((a,j)=>hull(hull(a,pv[j]),pw[j]));
      p.projSign=p.bounds.derivative2.map((a,j)=>{let b=sub(pw[j],pv[j]);return a[0]>0&&b[0]>0?1:a[1]<0&&b[1]<0?-1:0;});
      p.frameBox=p.bounds.framing.map((a,j)=>hull(hull(a,Q(p.frame[j],1e9)),Q(q.frame[j],1e9)));
    }
    return tab;
  }
  const A=collect(false),B=collect(true);
  function disjoint(a,b){return a.some((w,i)=>w[1]<b[i][0]||b[i][1]<w[0]);}
  function monotone(tab,i,j){
    const span=(j-i+nlat)%nlat;
    if(span>nlat/2)return monotone(tab,j,i);
    if(span>nlat/6)return false;
    for(let d=0;d<2;d++){const sign=tab[i].projSign[d];if(!sign)continue;
      let ok=true;for(let k=1;k<=span;k++)if(tab[(i+k)%nlat].projSign[d]!==sign){ok=false;break;}
      if(ok)return true;
    }
    return false;
  }
  function reviewSelf(tab){
    let ambiguous=0,frames=0,first=[];
    for(let i=0;i<nlat;i++){if(!disjoint(tab[i].frameBox,[[0,0],[0,0]]))frames++;
      for(let j=0;j<=i;j++)if(!disjoint(tab[i].bounds2,tab[j].bounds2)&&!monotone(tab,i,j)){ambiguous++;if(first.length<5)first.push([i,j]);}}
    return {ambiguous,frames,first};
  }
  const self=[reviewSelf(A),reviewSelf(B)];let ambiguousCross=0;
  for(const a of A)for(const b of B)if(!disjoint(a.box,b.box))ambiguousCross++;
  const proj=v=>[BigInt(ny)*BigInt(v[0])-BigInt(nx)*BigInt(v[1]),BigInt(v[2]),BigInt(nx)*BigInt(v[0])+BigInt(ny)*BigInt(v[1])];
  const oa=A.map(a=>proj(a.vertex)),ob=B.map(a=>proj(a.vertex));
  const det=(a,b)=>a[0]*b[1]-a[1]*b[0],subtract=(a,b)=>a.map((x,i)=>x-b[i]);
  let score=0,events=[],degenerate=0;
  for(let i=0;i<nlat;i++)for(let j=0;j<nlat;j++){
    const a=oa[i],b=ob[j],u=subtract(oa[(i+1)%nlat],a),v=subtract(ob[(j+1)%nlat],b),d=subtract(b,a),den=det(u,v);
    if(!den){if(det(d,u)===0n)degenerate++;continue;}
    let I=det(d,v),J=det(d,u),sign=den>0n?1n:-1n,max=sign*den;
    I*=sign;J*=sign;
    if(I<0n||I>max||J<0n||J>max)continue;
    if(I===0n||J===0n||I===max||J===max){degenerate++;continue;}
    const height=max*(a[2]-b[2])+I*u[2]-J*v[2];
    if(!height){degenerate++;continue;}
    // The rows (ny,-nx,0),(0,0,1),(nx,ny,0) give a negative basis.
    const k=-Number(sign*(height>0n?1n:-1n));score+=k;events.push([i,j,k]);
  }
  function winding(tab){let value=0;for(let i=0;i<nlat;i++){const a=tab[i].frame.map(BigInt),b=tab[(i+1)%nlat].frame.map(BigInt),d=det(a,b);
    if(a[1]<=0n&&b[1]>0n&&d>0n)value++;
    if(a[1]>0n&&b[1]<=0n&&d<0n)value--;
  }return value;}
  return {self,ambiguousCross,degenerate,crossings:events,link:score/2,framing:[winding(A),winding(B)]};
}
if(require.main===module){
 const base=certifyCurrentMetric(input,1024,128);
 const result=verifyInitialLink(base,Number(process.argv[2]||0));
 console.log(JSON.stringify(result));
 if(result.self.some(x=>x.ambiguous||x.frames)||result.ambiguousCross||result.degenerate||result.crossings.length!==2||result.link!==-1||result.framing.some(x=>x!==-1))throw Error('Unresolved projected link or framing.');
}
module.exports={verifyInitialLink};
