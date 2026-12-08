'use strict';
const {support,invariants}=require('./local_cartesian_rows'),{make}=require('./coherent_d2_strip');
function audit(base,g,x,{nr,na,finish,Q=256,split=3}={}){const strip=base.strip??make(base),ts=base.gs.map(w=>w.s);let G=base.base.world.Gpre,C=base.base.world.Cpre,D=base.base.hardD,S=base.base.hardS,pk=[0],pc=[],pg=[],conn=[0],wgt=0,g2=0,k2=0,count=0,diag=Infinity;const qdiag=[.73291,1.86392,.40317];
 for(let j=0;j<ts.length;j++){const last=j+1===ts.length,h=last?(ts[j]-ts[j-1])/split:(ts[j+1]-ts[j])/split;for(let k=0;k<(last?1:split);k++){const t=ts[j]+k*h,o=g.at(t),r=o.r,get=strip.prepare(t);count++;
 for(let i=0;i<=Q/4;i++){const q=2*Math.PI*i/Q,c=Math.cos(q),s=Math.sin(q),a=[0,1,0,2,1,0].map((l,b)=>{const d=[0,0,1,0,1,2][b],p=get(q,l,d),w=r**-d;return [(c*p[0]+s*p[1])*w,(-s*p[0]+c*p[1])*w,p[2]*w];});for(const u of support(t,q,base.release,finish,nr,na,r)){const v=x[u.id];for(let z=0;z<6;z++)for(let d=0;d<3;d++)a[z][d]+=v*u.jets[z][d];}
 const v=invariants(a,o),de=Math.abs(v.K-o.K),dt=h*r*(i===0||i===Q/4?.5:1),p=a[0],wx=[c*p[0]-s*p[1],s*p[0]+c*p[1],p[2]],nn=[-c*v.N[0]+s*v.N[1],-s*v.N[0]-c*v.N[1],-v.N[2]];
 D=Math.max(D,2*Math.hypot(...p));S=Math.min(S,wx.reduce((s,x,i)=>s+x*nn[i],0));diag=Math.min(diag,wx.reduce((s,x,i)=>s+qdiag[i]*nn[i]*(x-.28*nn[i]),0));
 if(v.gram>G){G=v.gram;pg=[t,q];}if(v.C>C){C=v.C;pc=[t,q];}if(de>pk[0])pk=[de,t,q,v.K,o.K];for(let z=5;z<11;z++)if(Math.abs(v.rows[z])>conn[0])conn=[Math.abs(v.rows[z]),t,q,z-5];
 wgt+=dt;g2+=dt*v.gram*v.gram;k2+=dt*de*de;}}}
 return {count,Q,G,C,sampleDbar:D,sampleCD:C*D,materialOverDbar:base.base.world.waistMark*base.base.world.D/D,minimumOffsetSupportShoulder:diag,tau:.28,sampledSupport:S,rmsGram:Math.sqrt(g2/wgt),rmsGauss:Math.sqrt(k2/wgt),peakGauss:pk,peakC:pc,peakGram:pg,connection:conn};}
module.exports={audit};