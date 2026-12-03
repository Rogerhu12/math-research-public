#!/usr/bin/env node
import {writeFileSync} from 'node:fs';

function auditFormula() {
  const xyz=[.58,-1.41,2.50,.81,1.88,-.84,-1.78,.63,2.32,.17];
  const add=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]),scale=(a,b)=>a.map(v=>v*b);
  const dot=(a,b)=>a.reduce((x,v,i)=>x+v*b[i],0),norm=a=>Math.sqrt(dot(a,a));
  const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
  // Hyper-duals carry value, first direction, second direction and mixed derivative.
  const hc=v=>[v,0,0,0],ha=(a,b)=>a.map((v,i)=>v+b[i]),hs=(a,b)=>a.map((v,i)=>v-b[i]);
  const hm=(a,b)=>[a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],
    a[3]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[3]];
  const power=(a,e)=>{const u=a[0]**e,d=e*a[0]**(e-1),dd=e*(e-1)*a[0]**(e-2);
    return [u,d*a[1],d*a[2],d*a[3]+dd*a[1]*a[2]];};
  const hcross=(a,b)=>[0,1,2].map(i=>hs(hm(a[(i+1)%3],b[(i+2)%3]),hm(a[(i+2)%3],b[(i+1)%3])));
  const hnorm=a=>power(a.map(v=>hm(v,v)).reduce(ha,hc(0)),.5);
  const result=[];
  for(const [sign,theta,finger] of [[-1,.37,0],[1,-.81,1]]) {
    const x=xyz.slice();x[9]=finger?.13:.17;
    const cs=Math.cos(theta),sn=Math.sin(theta),axis=scale([sn,cs,0],finger?-1:1);
    // Exact same world-y finger movement transformed into body coordinates.
    const center=[2.19*cs+2.13*sn,-2.19*sn+2.13*cs,-2.04];
    const kw=8*.078,t=sign*.3;
    function energy(first,second) {
      const v=x.map((a,i)=>[a,+(i===first),+(i===second),0]),p=v.slice(3,6),q=v.slice(6,9);
      const m=hcross(p,q),inv=power(hnorm(m),-1);
      const rel=v.slice(0,3).map((a,i)=>hs(ha(a,hm(hc(t),hm(m[i],inv))),ha(hc(center[i]),hm(hc(axis[i]),v[9]))));
      const gap=hs(hc(10),hnorm(rel));
      if(gap[0]<=0) throw Error('Expected an active element');
      return hm(hc(.5*kw),hm(gap,gap));
    }
    const pos=x.slice(0,3),p=x.slice(3,6),q=x.slice(6,9),m=cross(p,q),l=norm(m),n=scale(m,1/l);
    const rel=sub(sub(add(pos,scale(n,t)),center),scale(axis,x[9])),rho=norm(rel),s=scale(rel,1/rho),gap=10-rho;
    const f=scale(s,-kw*gap),nf=dot(n,f),c=scale(sub(f,scale(n,nf)),t/l);
    const G=[...f,...cross(q,c),...cross(c,p),-dot(f,axis)];
    let firstError=0,secondError=0,scaleH=0,skew=0;const H=[];
    for(let i=0;i<10;i++) {
      const unit=Array.from({length:10},(_,j)=>+(i===j)),dp=unit.slice(3,6),dq=unit.slice(6,9);
      const dm=add(cross(dp,q),cross(p,dq)),dl=dot(n,dm),dn=scale(sub(dm,scale(n,dl)),1/l);
      const dy=sub(add(unit.slice(0,3),scale(dn,t)),scale(axis,unit[9]));
      const df=scale(sub(scale(s,(1+gap/rho)*dot(s,dy)),scale(dy,gap/rho)),kw);
      const dc=sub(scale(sub(sub(df,scale(n,dot(dn,f)+dot(n,df))),scale(dn,nf)),t/l),scale(c,dl/l));
      const col=[...df,...add(cross(dq,c),cross(q,dc)),...add(cross(dc,p),cross(c,dp)),-dot(df,axis)];
      H.push(col);
      for(let j=0;j<10;j++) {
        const e=energy(i,j);
        firstError=Math.max(firstError,Math.abs(e[1]-G[i]));
        secondError=Math.max(secondError,Math.abs(e[3]-col[j]));
        scaleH=Math.max(scaleH,Math.abs(e[3]));
      }
    }
    for(let i=0;i<10;i++)for(let j=0;j<10;j++)skew=Math.max(skew,Math.abs(H[i][j]-H[j][i]));
    if(firstError>1e-12 || secondError>1e-12) throw Error('Local formula differs from the scalar energy derivative');
    result.push({exterior_sign:sign,angle_rad:theta,finger,max_abs_gradient_difference:firstError,
      max_abs_H_entry_difference:secondError,max_abs_H_entry:scaleH,max_abs_skew_entry:skew});
  }
  return {schema:'q151-synthetic-loaded-contact-formula-v1',method:'Full scalar hyper-dual energy derivatives against differentiated local forces',
    synthetic_elements:result,original_saved_shell_fields_evaluated:0,python_kernel_executed:false,
    significance:'Checks the algebra independently. Applying the Python kernel to an actual field still requires its producer-gradient and step-halving replay.'};
}
const output=process.argv[2];
if(!output) throw Error('Expected output JSON path');
writeFileSync(output,JSON.stringify(auditFormula(),null,2)+'\n');
