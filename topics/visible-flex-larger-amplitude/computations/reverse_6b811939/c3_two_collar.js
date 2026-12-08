'use strict';
const F=require('./c3_frozen_arc_design'),C=require('./c3_cap_height_band');
function make(read,g,seed,prev,scut,ncut,K,knots=false){
 const [cs,bs,S]=C.input.S,lambda=C.input.lambda,dS=lambda*(S-scut),oldL=g.L+C.input.N[2]-ncut,L=oldL+dS;
 if(!(scut>0&&scut<S))throw Error('south release outside donor');
 const prevM=F.controls(oldL,13,5),d=prevM.d+2,physical=prev.filter((_,i)=>i%d<d-2),apply=prevM.apply(physical);
 function moduleOf(source,req= require){const m={exports:{}};new Function('module','require','process',source)(m,req,{argv:[]});return m.exports;}
 const northSrc=read('c3_open_north_collar'),key='const t=S+old-L*j/(K+3);';
 if(!northSrc.includes(key))throw Error('cap sampling signature');
 const north=moduleOf(northSrc.replace(key,'const t=S+old+'+dS+'-L*j/(K+3);'));
 const south=moduleOf(northSrc.replace('Cp.input.N','Cp.input.S').replace(key,'const t=cut+L*j/('+lambda+'*(K+3));'));
 const req=n=>n.endsWith('c3_open_north_collar')?north:require(n),ref=(v,t)=>[t*v[0],t*v[1],-t*v[2]];
 function prefix(rows,model,_old,_L,o){
  const q=o.Q,angles=Array.from({length:q},(_,j)=>2*Math.PI*j/q),ang=angles.map(v=>prevM.angular(v));
  for(const r of rows){
   const rr=prevM.radial(r.s);let la=0,lb=0,ap=0,bp=0,bpp=0;
   for(const [i,f,df,dd] of rr){const ix=i/prevM.d*d;la+=f*prev[ix+d-2];lb+=f*prev[ix+d-1];ap+=df*prev[ix+d-2];bp+=df*prev[ix+d-1];bpp+=dd*prev[ix+d-1];}
   for(let j=0;j<q;j++){const jets=r.e[j].base;for(const [i,f,df,dd] of rr)for(let k=0;k<prevM.d;k++){const z=physical[i+k],v=ang[j][k];for(let a=0;a<3;a++){
    jets[0][a]+=z*df*v[a];jets[1][a]+=z*f*v[a+3];jets[2][a]+=z*dd*v[a];jets[3][a]+=z*df*v[a+3];jets[4][a]+=z*f*v[a+6];}}}
   apply(r.s,oldL,angles,r.y);r.g0.A*=Math.exp(la);r.g0.B*=Math.exp(lb);r.g0.a1+=ap;r.g0.b1+=bp;r.g0.b2+=bpp;
   r.g0.K=-(.5*r.g0.b2+.25*r.g0.b1*(r.g0.b1-r.g0.a1))/r.g0.A;
   r.s+=dS;r.rad=model.radial(r.s);r.idx=r.rad.flatMap(([i])=>Array.from({length:model.d},(_,k)=>i+k));
  }
  const collar=south.capRows(1,L,scut,q,o.steps,Math.ceil(o.rad*lambda/g.L),K).reverse(),strip=[];
  let e=[0,0,0];
  for(const r of collar){const s=Math.max(0,lambda*(1+S-r.s-scut)),v=r.y.map(([x,u,a])=>{const X=ref(x,lambda);X[2]+=C.input.H;return [X,ref(u,-1),ref(a,1/lambda)];});
   if(s>=dS-1e-10){for(let i=0;i<q;i++)for(let t=0;t<3;t++)e[t]=Math.max(e[t],Math.hypot(...v[i][t].map((x,j)=>x-rows[0].y[i][t][j])));continue;}
   const rad=model.radial(s);strip.push({s,y:v,rad,idx:rad.flatMap(([i])=>Array.from({length:model.d},(_,k)=>i+k)),e:r.e.map(t=>({speed:lambda*t.speed,vs:-t.vs,dq:1,ds:0,w:1/q,base:t.base.map((x,i)=>ref(x,[-1,lambda,1/lambda,-1,lambda][i]))})),g0:{A:1,B:lambda**2*r.g0.B,a1:0,b1:-r.g0.b1/lambda,b2:r.g0.b2/lambda**2,K:r.g0.K/lambda**2}});
  }
  rows.unshift(...strip);return e;
 }
 let s=read('c3_released_gauss_shape');
 const sub=(a,b)=>{if(!s.includes(a))throw Error('expanded receiver changed: '+a);s=s.replace(a,b);};
 sub('L=old+span,model=controls(L','L=old+span+southSpan,model=controls(L');
 sub("new Function('module','require','process','append','span',s)(m,req,{argv:[]},append,span)","new Function('module','require','process','append','span','southSpan',s)(m,req,{argv:[]},append,span,southSpan)");
 sub('}return err;}','}return {north:err,south:prefix(rows,model,old,L,o)};}');
 sub("let req=require;","swap('a.s-1.092','a.s-(1.092+southSpan)');swap('b.s-1.092','b.s-(1.092+southSpan)');let req=require;");
 sub('...Array.from({length:K+4},(_,j)=>j*ls/(K+3))','...Array.from({length:17},(_,j)=>j*ls/16),...Array.from({length:K+4},(_,j)=>(j*(g.L*ls+southSpan)/(K+3)-southSpan)/g.L)');
 const m={exports:{}};new Function('module','require','process','southSpan','prefix',s)(m,req,{argv:[]},dS,prefix);
 return m.exports.make(read,g,seed,ncut,K,knots);
}module.exports={make};