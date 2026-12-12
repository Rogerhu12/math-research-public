'use strict';
const geometry=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
const previous=require('./r940_compare_the_two_open_mouths_of_the_Hu_screw_patch_with_a_short_material_path.js');

function encloseAllMirrorRigidArms(g,source,part,parts=8,limit=100000){
 const {I,Q,one,pi,add,sub,neg,mul,div,sq,root,scale}=g,tr=source(g,100,4,10,97,true).trig;
 const a=Q(276,1000),R=Q(2669,10000),rho=Q(553,1000),l=Q(355,1000),L=scale(l,2),leg=Q(92,100),rim=Q(2704,10000),err=Q(12,10000),phi=Q(156,100),eta=Q(1000001000002,1e12),halfPi=div(pi,I(2)),si=x=>tr(x,false),co=x=>tr(x,true);
 const P=add(mul(rho,si(phi)),mul(add(leg,rim),co(phi))),V=add(mul(rho,sub(one,co(phi))),mul(add(leg,rim),si(phi))),arm=root(add(sq(P),sq(V))),nodes=Array.from({length:12},(_,k)=>[co(mul(pi,Q(k,6))),si(mul(pi,Q(k,6)))]),pairs=[];
 for(let k=0;k<=6;k++)for(let j=0;j<12;j++)for(const h of k===0||k===6?[1]:[-1,1]){const v=mul(pi,Q(k,6)),d=root(add(sq(L),sq(mul(scale(a,2),si(div(v,I(2))))))),u=div(d,mul(eta,scale(R,2))),m=[Math.min(u[0],halfPi[0]),Math.min(u[1],halfPi[1])];pairs.push([j,(j+h*k+12)%12,mul(scale(R,2),si(m))[0],mul(eta,root(add(sq(L),sq(mul(a,v)))))[1]]);}
 const Xp=add(l,mul(add(rho,a),si(one))),Yp=add(sub(rho,mul(add(rho,a),co(one))),Q(1,1000)),th=Q(3,5),B=mul(rim,si(th)),A=add(mul(rim,sub(one,co(th))),Q(2,10000));
 const Xq=add(add(l,mul(rho,si(phi))),add(mul(add(leg,B),co(phi)),mul(sub(a,A),si(phi)))),Yq=sub(add(mul(rho,sub(one,co(phi))),mul(add(leg,B),si(phi))),mul(a,co(phi))),D=root(add(sq(add(Xp,Xq)),sq(sub(Yq,Yp))));
 if(D[0]<=2.66924||scale(R,10)[1]>=D[0])throw Error('failed lower bound for the true initial diameter');
 const stack=[[[mul(pi,Q(2*part-parts,parts))[0],mul(pi,Q(2*part+2-parts,parts))[1]],[-halfPi[1],halfPi[1]],[-pi[1],pi[1]],0]];let count=0,empty=0,closed=0,depth=0,upper=0;
 while(stack.length&&count<limit){const box=stack.pop(),m=box.slice(0,3).map(x=>(x[0]+x[1])/2),w=box.slice(0,3).map((x,i)=>Math.max(sub(I(m[i]),I(x[0]))[1],sub(I(x[1]),I(m[i]))[1])),omega=add(add(I(w[0]),I(w[1])),I(w[2])),q=m.map(x=>[si(I(x)),co(I(x))]),[[sz,cz],[se,ce],[ss,cs]]=q;
  count++;const T=[mul(cz,ce),mul(sz,ce),se],E=[neg(sz),cz,I(0)],F=[neg(mul(cz,se)),neg(mul(sz,se)),ce],n=E.map((x,i)=>add(mul(x,cs),mul(F[i],ss))),b=E.map((x,i)=>sub(mul(F[i],cs),mul(x,ss))),pp=[],pm=[];
  for(const [c,s] of nodes){pp.push(n.map((x,i)=>mul(a,add(mul(x,c),mul(b[i],s)))));pm.push(n.map((x,i)=>mul(a,scale(sub(mul(x,c),mul(b[i],s)),i===1?1:-1))));}
  const e=mul(scale(a,2),omega);let ranges=[[0,mul(eta,L)[1]]];
  for(const [i,j,low,high] of pairs){const z=pp[i].map((v,k)=>sub(v,pm[j][k])),yz=add(sq(z[1]),sq(z[2])),usp=sub(sq(add(I(high),e)),yz)[1];
   if(usp<0){ranges=[];break;}const lq=Math.max(0,sub(I(low),e)[0]),lsp=Math.max(0,sub(sq(I(lq)),yz)[0]),lh=Math.max(0,root(I(lsp))[0]),hh=root(I(usp))[1],zz=neg(z[0]),rl=[[sub(zz,I(hh))[0],sub(zz,I(lh))[1]],[add(zz,I(lh))[0],add(zz,I(hh))[1]]],next=[];
   for(const [lo,hi] of ranges)for(const [lv,uv] of rl){const p=Math.max(lo,lv),q=Math.min(hi,uv);if(p<=q){const last=next.at(-1);if(last&&p<=last[1])last[1]=Math.max(last[1],q);else next.push([p,q]);}}
   ranges=next;if(!ranges.length)break;
  }
  if(!ranges.length){empty++;continue;}const xp=add(mul(P,T[0]),mul(V,n[0])),zp=add(mul(P,T[2]),mul(V,n[2]));let mx=0;
  for(const u of ranges)for(const d of u)mx=Math.max(mx,root(add(sq(add(div(I(d),I(2)),xp)),sq(zp)))[1]);
  const up=add(add(I(mx),mul(arm,omega)),err)[1];if(up<1.70){closed++;upper=Math.max(upper,up);continue;}
  let j=w.indexOf(Math.max(...w));const c1=box.slice(),c2=box.slice();c1[j]=[box[j][0],m[j]];c2[j]=[m[j],box[j][1]];c1[3]=c2[3]=box[3]+1;depth=Math.max(depth,c1[3]);stack.push(c1,c2);
 }
 return {part,parts,count,empty,closed,depth,upper,remaining:stack.length,diameterLower:D[0],initialPolarHalfLower:add(l,P)[0]};
}

function certifyAllArmPoses(g,source,part,parts=8,cap=120000){
 const {I,Q,pi,add,sub,neg,mul,div,sq,root,scale,one}=g,tr=source(g,100,4,10,97,true).trig;
 const a=Q(276,1000),R=Q(2669,10000),rho=Q(553,1000),L=Q(71,100),phi=Q(156,100),eta=Q(1000001000002,1e12),hp=div(pi,I(2)),si=x=>tr(x,false),co=x=>tr(x,true),er=Q(12,10000),M=Q(1716,1000);
 const A=add(mul(rho,si(phi)),mul(Q(11904,10000),co(phi))),B=add(mul(rho,sub(one,co(phi))),mul(Q(11904,10000),si(phi))),arm=root(add(sq(A),sq(B))),usc=sq(mul(eta,L))[1],P=Array.from({length:12},(_,j)=>[I(0),mul(a,co(mul(pi,Q(j,6)))),mul(a,si(mul(pi,Q(j,6))))]),constraints=[];
 for(let k=0;k<=6;k++)for(let j=0;j<6;j++)for(const d0 of k===0||k===6?[1]:[-1,1]){
  const v=mul(pi,Q(k,6)),du=root(add(sq(L),sq(mul(scale(a,2),si(div(v,I(2))))))),ratio=div(du,mul(scale(R,2),eta)),u=[Math.min(hp[0],ratio[0]),Math.min(hp[1],ratio[1])];constraints.push({i:(j+k*d0+12)%12,j,low:mul(scale(R,2),si(u))[0],high:mul(eta,root(add(sq(L),sq(mul(a,v)))))[1]});
 }
 const init=[[[mul(pi,Q(2*part-parts,parts))[0],mul(pi,Q(2*part+2-parts,parts))[1]],[-hp[1],hp[1]],[-pi[1],pi[1]],0]],guard=1e-9;
 let count=0,empty=0,cover=0,translations=0,depth=0;
 const mid1=u=>(u[0]+u[1])/2;
 const representative=vec=>{
  if(vec.some(x=>x[1]-x[0]>1e-6))throw Error('real central vector needs wider interval for the explicit bound');
  return vec.map(mid1);
 };
 while(init.length&&count<cap){const box=init.pop(),m=box.slice(0,3).map(mid1),width=box.slice(0,3).map((x,i)=>Math.max(sub(I(m[i]),I(x[0]))[1],sub(I(x[1]),I(m[i]))[1])),om=add(add(I(width[0]),I(width[1])),I(width[2])),vErr=add(mul(a,om),I(1e-6)),bErr=add(add(er,mul(div(arm,I(2)),om)),I(1e-6)),goal=sub(M,bErr);
  count++;const [[sz,cz],[se,ce],[ss,cs]]=m.map(x=>[si(I(x)),co(I(x))]),T=[mul(cz,ce),mul(sz,ce),se],E=[neg(sz),cz,I(0)],F=[neg(mul(cz,se)),neg(mul(sz,se)),ce],N=E.map((x,i)=>add(mul(x,cs),mul(F[i],ss))),V=E.map((x,i)=>sub(mul(F[i],cs),mul(x,ss))),W=representative(T.map((x,i)=>add(mul(A,add(x,I(i===0?1:0))),mul(B,sub(N[i],I(i===1?1:0)))))),right=P.map(p=>N.map((x,i)=>add(mul(x,p[1]),mul(V[i],p[2]))));
  let dlo=0,dhi=usc;const cc=[];
  for(const z of constraints){const v=representative(right[z.i].map((s,k)=>sub(s,P[z.j][k]))),r2=v.reduce((n,x)=>n+x*x,0),low=Math.max(0,sub(I(z.low),vErr)[0]),lo=sq(I(low))[0]-guard,hi=sq(add(I(z.high),vErr))[1]+guard;cc.push({v,r2,lo,hi});dlo=Math.max(dlo,lo-r2-guard);dhi=Math.min(dhi,hi-r2+guard);if(dlo>dhi)break;}
  if(dlo>dhi){empty++;continue;}
  if(om[1]<.45&&goal[0]>0){
   const threshold=sq(scale(goal,2))[0]-guard,work=[[[0,0,0],[1,1,1]]];let nbox=0,possible=false;
   while(work.length&&nbox<1900){const [x,h]=work.pop();nbox++;let dl=dlo,du=dhi,ps=0,ds=0,dm=0;
    for(let i=0;i<3;i++){const hi=Math.abs(x[i])+h[i],lo=Math.max(0,Math.abs(x[i])-h[i]),pw=Math.abs(x[i]+W[i])+h[i];ds+=hi*hi;dm+=lo*lo;ps+=pw*pw;}
    dl=Math.max(dl,dm-guard);du=Math.min(du,ds+guard);if(dl>du||ps+guard<threshold)continue;
    for(const z of cc){const v=z.v,pr=x[0]*v[0]+x[1]*v[1]+x[2]*v[2],hr=h[0]*Math.abs(v[0])+h[1]*Math.abs(v[1])+h[2]*Math.abs(v[2]),pmin=Math.max(0,Math.abs(pr)-hr-guard);dl=Math.max(dl,z.lo-z.r2+2*pmin-guard);du=Math.min(du,z.hi-z.r2-2*pmin+guard);if(dl>du)break;}
    if(dl>du)continue;const j=h.indexOf(Math.max(...h));if(h[j]<Math.max(.00012,.06*om[1])){possible=true;break;}
    const h1=h.slice();h1[j]/=2;const x1=x.slice(),x2=x.slice();x1[j]-=h1[j];x2[j]+=h1[j];work.push([x1,h1],[x2,h1]);
   }
   translations+=nbox;if(!possible&&!work.length){cover++;continue;}
  }
  if(box[3]>47)return {part,count,empty,cover,translations,depth,remaining:init.length+1,unresolved:box};
  const j=width.indexOf(Math.max(...width)),u=box.slice(),v=box.slice();u[j]=[box[j][0],m[j]];v[j]=[m[j],box[j][1]];u[3]=v[3]=box[3]+1;depth=Math.max(depth,u[3]);init.push(u,v);
 }
 return {part,parts,count,empty,cover,translations,depth,remaining:init.length};
}

module.exports={encloseAllMirrorRigidArms,certifyAllArmPoses};
if(require.main===module){
 const fn=process.argv[2]==='--mirror'?encloseAllMirrorRigidArms:certifyAllArmPoses;
 const part=process.argv[3];
 const sections=part===undefined?Array.from({length:8},(_,i)=>i):[Number(part)];
 const out=sections.map(i=>fn(geometry(100,0,true),previous,i,8,180000));
 if(out.some(r=>r.remaining))throw Error('incomplete angular cover');
 console.log(JSON.stringify(out,null,2));
}
