export function aggregate(leaves,projection,root){
 if(leaves.length!==1832||projection.length!==leaves.length||root.cells!==396||root.M!==16||leaves[0].l!==root.y1||leaves.at(-1).r!==.5)throw Error("coverage");
 let epsilon=.65e-6,linear=0,T=0,V=0,inv=0,Emax=0,minA=100,center=0,radius=0,model=0,angular=0,radial=0,broad=0;
 for(let j=0;j<leaves.length;j++){
 const a=leaves[j],q=projection[j],h=a.r-a.l;if(!(a.r>a.l&&a.r===q.r&&a.l===q.l&&a.j===q.j&&(!j||a.l===leaves[j-1].r)))throw Error("gap in coverage");
 const d=h*(1+1e-12)+1e-16;epsilon=(epsilon+d*a.grow)*(1+7e-16)+1e-20;linear+=d*epsilon*a.g;T+=d*epsilon*epsilon*a.q;V+=d*epsilon*a.eta2*a.E;
 if(a.r>.08){if(a.l<.08||!(a.minA>0&&a.inv>0))throw Error("bad band");minA=Math.min(minA,a.minA);broad++;}
 inv=Math.max(inv,a.inv);Emax=Math.max(Emax,a.E);center+=q.center;radius+=q.error;model+=q.model;angular+=q.angle;radial+=q.radial;}
 const norm=1.14981193481480,normHi=1.14981193481483,sup=(v)=>v*(1+4e-12)+1e-18,L=sup(linear)/norm,EE=((Math.sqrt(sup(T))+Math.sqrt(sup(T)+4*sup(V)))/2)**2,pay=2*inv/.42*EE/norm,upperRoot=(Number(root.J[1])+Number(root.J0[1]))/1e30+2e-15;
 const approx=(center+radius+1e-12+upperRoot)/normHi,rootError=.040008*4/1.14**2*1.5e-6/norm,rimError=.493207*.10920409e-6/3.14159265/norm+1e-12,real=approx+L+pay+rootError+rimError+1e-12,matched=real+.04726647973123653;
 if(!(L+pay<4.164e-6&&rootError<.161e-6&&rimError<.015e-6&&matched< -5.57e-6&&broad>0))throw Error("true sign "+matched);
 return {cells:leaves.length,bandCells:broad,root,epsilonMax:epsilon,linearRaw:linear,T,V,inv,Emax,minA,linearNormalized:L,nonlinearNormalized:pay,totalInterior:L+pay,annularProjection:{center,radius,model,angular,radial},proxyUpper:approx,rootError,rimError,positiveMomentUpper:real,d1Upper:matched};}
