'use strict';
const {sixJets,spectralRows,evaluate,terminalCoefficients}=require('./analytic_shoulder_terminal_jets.cjs');
function maxdiff(a,b){let m=0;for(let j=0;j<a.length;j++)if(Array.isArray(a[j]))m=Math.max(m,maxdiff(a[j],b[j]));else m=Math.max(m,Math.abs(a[j]-b[j]));return m;}
function run(){
 let sphere=0,perturbed=0,fourier=0,checks=0;
 for(let j=0;j<97;j++){
  const l=-.71+1.42*j/96,u=.031+2*Math.PI*j/97,c=Math.cos(u),s=Math.sin(u),r=Math.cos(l),rp=-Math.sin(l);
  const X=[r*c,r*s,Math.sin(l)],A=[rp*c,rp*s,r],T=[-s,c,0],n=X;
  const ans=sixJets({r,rp,rpp:-r,M:0,N:-r*r,e:[0,0,0],v:[0,0,0],vu:[0,0,0],frame:[X,A,T,n]});
  const exact=[X,A,[-r*s,r*c,0],X.map(x=>-x),[-rp*s,rp*c,0],[-r*c,-r*s,0]];
  sphere=Math.max(sphere,maxdiff(ans,exact));checks++;
 }
 for(let j=0;j<129;j++){
  const u=.017+2*Math.PI*j/129,r=1.7,l=.32,n=[Math.cos(u),Math.sin(u),0],T=[-Math.sin(u),Math.cos(u),0],A=[0,0,1];
  const f=.03*Math.sin(3*u),fp=.09*Math.cos(3*u),fpp=-.27*Math.sin(3*u);
  const g=.02*Math.cos(2*u),gp=-.04*Math.sin(2*u),gpp=-.08*Math.cos(2*u);
  const h=.01*Math.sin(4*u),hp=.04*Math.cos(4*u),hpp=-.16*Math.sin(4*u);
  const mix=(a,b,c)=>A.map((_,k)=>a*A[k]+b*T[k]+c*n[k]),X=mix(l+f,h,r+g);
  const ans=sixJets({r,rp:0,rpp:0,M:0,N:-r,e:[0,0,0],v:[fp,g+hp,gp-h],vu:[fpp,gp+hpp,gpp-hp],frame:[X,A,T,n]});
  const exact=[X,A,mix(fp,r+g+hp,gp-h),[0,0,0],[0,0,0],mix(fpp,2*gp+hpp-h,gpp-r-g-2*hp)];
  perturbed=Math.max(perturbed,maxdiff(ans,exact));checks++;
 }
 const n=64,state=Float64Array.from({length:n},(_,j)=>{const u=2*Math.PI*j/n;return 1e-9*(.3+.7*Math.cos(3*u)-.2*Math.sin(7*u)+.09*Math.cos(32*u));});
 const row=spectralRows(state,n,1)[0];
 for(let j=0;j<137;j++){
  const u=.023+2*Math.PI*j/137,[a,b]=evaluate(row,u,true),x=1e-9*(.3+.7*Math.cos(3*u)-.2*Math.sin(7*u)+.09*Math.cos(32*u)),d=1e-9*(-2.1*Math.sin(3*u)-1.4*Math.cos(7*u)-2.88*Math.sin(32*u));
  fourier=Math.max(fourier,Math.abs(a-x),Math.abs(b-d));checks++;
 }
 if(sphere>2e-15||perturbed>3e-15||fourier>5e-22)throw Error('Independent analytic terminal identity or full Fourier check failed');
 const context={K:1,g:[0,1],y:[[1,2,3],[4,5,6]],fy:[[7,8,9],[10,11,12]],dense:[[[13,14,15],[16,17,18]]]};
 if(JSON.stringify(terminalCoefficients(context,1))!==JSON.stringify(context.y[1]))throw Error('Exact stored endpoint words changed');
 let rejects=0;try{terminalCoefficients(context,.7);}catch(_){rejects++;}if(rejects!==1)throw Error('Active chart was silently read as physical u');
 const report={analytic_surface_checks:226,complete_fourier_checks:137,stored_endpoint_word_checks:1,active_chart_rejected:true,sphere_max:sphere,perturbed_cylinder_max:perturbed,full_fourier_max:fourier,original_field_read:false};
 process.stdout.write(JSON.stringify(report)+'\n');return report;
}
if(require.main===module)run();
module.exports={run};
