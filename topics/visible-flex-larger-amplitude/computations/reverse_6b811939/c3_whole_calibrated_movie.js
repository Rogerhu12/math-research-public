'use strict';
const K=require('./c3_modulus_physical_modes'),B=require('./c3_bending_latitudes'),Per=require('./c3_protected_perimeter'),Clock=require('./c3_integral_clock'),T=require('./c3_coherent_transport_movie'),F=require('./c3_marked_cartesian_collocation'),M=require('./c3_full_material_rechart'),Sharp=require('./c3_transport_geometry'),Cap=require('./c3_cap_height_band');
const P=2*Math.PI/3,eq=n=>Array.from({length:n+1},(_,i)=>i/n),dot=(a,b)=>a.reduce((s,z,i)=>s+z*b[i],0),add=(a,b,c=1)=>a.map((v,i)=>v+c*b[i]),mul=(a,c)=>a.map(x=>x*c);
function interpolate(words,t){const n=words.length-1,h=(1-Math.cos(Math.PI*t))/2,weights=words.map((x,j)=>{const u=(1-Math.cos(Math.PI*j/n))/2;return Math.abs(h-u)<1e-14?null:((j===n||!j)?.5:1)*(j%2?-1:1)/(h-u);}),idx=weights.indexOf(null);if(idx>=0)return words[idx];const sum=weights.reduce((a,b)=>a+b,0);return words[0].map((_,k)=>weights.reduce((s,w,j)=>s+w*words[j][k],0)/sum);}
function sample(a,w,words,o){
 const b=a.b,ms=o.modes||K.modes(b.mark),vary=o.variation||K.variation,phases=o.phases,Ctor=o.constructorMap||M.layout,def=Ctor(o.K,o.J,o.M),states=phases.map(t=>({t,C:b.capC,g:0,support:Math.min(...a.capSupport),minDet:Infinity,area:0,seven:0,pairs:[]})),coeff=phases.map(t=>interpolate(words,t)),rows=[],st=[...new Set([...eq(o.N).map(v=>v*b.L),b.mark,...(o.sites||[])])].sort((a,b)=>a-b);
 for(const [i,s] of st.entries()){const ds=(st[Math.min(i+1,st.length-1)]-st[Math.max(0,i-1)])/2,cache=new Map(),raw=(u,p)=>{if(u!==s)return a.body.geom(u,p);if(!cache.has(p))cache.set(p,a.body.geom(s,p));return cache.get(p);},src=Clock.clock(raw,s,o.arc);
 for(const [it,t] of phases.entries()){const h=t*Math.PI/3,weight=(1-Math.cos(Math.PI*t))/8,wave=B.ringGeom({b,g:raw},s,w.x.map(v=>v*weight),w.ms),base=Per.normalize(wave,s,src,o.arc,true),clock=Clock.clock(base.at,s,o.arc),z=states[it],word=coeff[it];
 for(let j=0;j<o.Q;j++){const p=P*j/o.Q,original=src.at(p),target=clock.lift(p,h,0,0,src),q=target.p,now=clock.at(q),rx=base.at(s,q),Y=[6,9,12,17,20,23].map(id=>rx.slice(id,id+3)),W=Y.map(v=>v.slice());
 for(let k=0;k<word.length;k++)if(word[k]){const c=vary(Y,s,q,ms[k]);if(c)for(let i=0;i<6;i++)for(let d=0;d<3;d++)W[i][d]+=c[i][d]*word[k];}
 const ps=(original.as-now.as)/now.ap,pq=original.ap/now.ap,pss=(original.ass-now.ass-2*now.asp*ps-now.app*ps*ps)/now.ap,psq=(original.asp-now.asp*pq-now.app*ps*pq)/now.ap,pqq=(original.app-now.app*pq*pq)/now.ap;
 const chain=([X,U,V,A,B,C])=>[X,add(U,V,ps),mul(V,pq),add(add(add(A,B,2*ps),C,ps*ps),V,pss),add(mul(add(B,C,ps),pq),V,psq),add(mul(C,pq*pq),V,pqq)],H=chain(W),X=H[0],actual=F.obs(H,original.v.g),g=T.form(H);
 if(o.observe)o.observe({s,p,t,H,target:original.v.g,cc:ms.map((m,j)=>[j,vary(Y,s,q,m)]).filter(r=>r[1]).map(([j,D])=>[j,chain(D)])});
 if(actual.C>z.C){z.C=actual.C;z.cAt=[s,p];}if(actual.gram>z.g){z.g=actual.gram;z.gAt=[s,p];}z.minDet=Math.min(z.minDet,actual.det);z.support=Math.min(z.support,dot(actual.N,[X[0],X[1],X[2]-2.4]));z.area+=3*ds*P/o.Q*Math.sqrt(actual.det);
 if(s===b.mark&&(j===0||2*j===o.Q))z.pairs.push([original.v.X,T.rot(X,q)]);rows.push({time:t,x:s/b.L,y:j/o.Q,g:[g[0]*b.L*b.L,g[1]*b.L*P,g[2]*P*P]});}}
 }
 for(const st of states){st.CD0=st.C*a.actual.D0;st.relativeArea=st.area/states[0].area-1;st.seven=Math.max(Sharp.seven(st.pairs,0),Sharp.seven(st.pairs,Cap.input.H))/a.actual.D0;delete st.pairs;}
 return {b,F:a.body,def,o,rows,states};
}
module.exports={sample,interpolate};
