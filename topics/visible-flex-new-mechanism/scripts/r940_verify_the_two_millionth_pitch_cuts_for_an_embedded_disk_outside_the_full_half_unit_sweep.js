
'use strict';
const {localTongueFrame}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {vectorOperations}=require('./r940_enclose_the_physical_volume_swept_by_an_isometric_extension_of_the_two_pole_screw.js');

// All requested stations are beyond the anchor on the same positive latitude lift.
function stations(base,cfg,lo,hi,F,sd,indices){
 const {Q,I,zero,one,pi,add,sub,mul,div,trig,scale,sq}=base.g,dt=div(scale(pi,4),I(F*sd));
 const hl=Math.max(0,lo,-hi),hu=Math.max(Math.abs(lo),Math.abs(hi)),low=base.analytic.extrema(I(hl)),high=base.analytic.extrema(I(hu));
 const H={h:[lo,hi],h2:sq([lo,hi]),om:[low.omega[0],high.omega[1]],peak:[high.peak[0],low.peak[1]]};
 const anchorIndex=F*sd*121/192,anchor=localTongueFrame(base,cfg,H,scale(dt,anchorIndex)),A=[anchor.r,zero,zero],{minus,cross,unit}=vectorOperations(base);
 const E=unit(anchor.T),N=anchor.n,J=cross(E,N),O=minus(A,N),y=[277,4017,2780].map(v=>Q(v,1000)),probe=y.map((_,i)=>add(O[i],add(mul(E[i],y[0]),add(mul(N[i],y[1]),mul(J[i],y[2])))));
 const cells=new Map(indices.map(i=>[(i+.5)*sd,i])),end=Math.max(...cells.keys()),points=[];let U=zero,Z=zero;
 if(!Number.isInteger(anchorIndex)||sd%2||Math.min(...cells.keys())<=anchorIndex)throw Error('incorrect material trace');
 for(let k=anchorIndex;k<=end;k++){
   const a=scale(dt,k);
   if(cells.has(k)){
     const x=localTongueFrame(base,cfg,H,a),relative=add(sub(x.L,anchor.L),U),angle=mul(H.om,relative),c=trig(angle,true),n=trig(angle,false);
     const normal=[sub(mul(c,x.n[0]),mul(n,x.n[1])),add(mul(n,x.n[0]),mul(c,x.n[1])),x.n[2]];
     points.push({i:cells.get(k),p:[mul(c,x.r),mul(n,x.r),add(Z,mul(H.h,relative))],normal});
   }
   if(k<end){const b=scale(dt,k+1),x=localTongueFrame(base,cfg,H,[a[0],b[1]]);U=add(U,mul(dt,x.up));Z=add(Z,mul(dt,x.zp));}
 }
 return {H,probe,points};
}
function priceStations(base,st,sign){
 const {Q,add,sub,mul,trig}=base.g,{minus,norm}=vectorOperations(base),r=Q(sign*83,100);
 let near=99,clear=-99;
 for(let k=34;k<=145;k++){
   const s=Q(k,250),a=mul(st.H.om,s),c=trig(a,true),n=trig(a,false),y=st.probe,z=[add(mul(c,y[0]),mul(n,y[1])),sub(mul(c,y[1]),mul(n,y[0])),sub(y[2],mul(st.H.h,s))];
   for(let f of st.points){
     const D=minus(f.p,z);near=Math.min(near,norm(D)[1]);
     clear=Math.max(clear,sub(Q(83,100),norm(D.map((v,i)=>add(v,mul(r,f.normal[i])))))[0]);
   }
 }
 return {near,clear};
}
function certifyWindow(first=0,last=13){
 const {base,cfg}=certifiedBase(),{Q}=base.g,F=1536,sd=64,b=makeSharedLatitudeTable(base,F,sd),idx=[...new Set([...Array.from({length:18},(_,i)=>4*(315+i)+2),1297,1298,1306,1307])];
 const phases=[-245000,0,300000,600000,645000,900000,1100000,1250000,1332400,1350000,1420000,1470000,1510000,1557000],rows=[];
 for(let j=first;j<Math.min(last,phases.length-1);j++){
   const l=phases[j],u=phases[j+1],central=l>=645000&&u<=1332400,sign=u<=645000?1:-1,s={l,u,central,visits:0,leaves:0,maxNear:0,minClear:1,bad:0,badFirst:null};
   function visit(k,n){
     const lo=Q(l*n+(u-l)*k,1000000*n)[0],hi=Q(l*n+(u-l)*(k+1),1000000*n)[1],q=priceStations(base,stations(b,cfg,lo,hi,F,sd,idx),sign);
     s.visits++;if(central?q.near<.504:q.clear>.5001){
       s.leaves++;if(central)s.maxNear=Math.max(s.maxNear,q.near);else s.minClear=Math.min(s.minClear,q.clear);return;
     }
     if(n<65536){visit(k*2,n*2);visit(k*2+1,n*2);return;}s.bad++;if(!s.badFirst)s.badFirst=[lo,hi,q];
   }
   visit(0,1);rows.push(s);if(typeof notify==='function')notify(s);
 }
 return rows;
}
if(require.main===module){const rows=certifyWindow();console.log(JSON.stringify(rows));if(rows.some(row=>row.bad))throw Error('incomplete time cover');}
module.exports={stations,priceStations,certifyWindow};