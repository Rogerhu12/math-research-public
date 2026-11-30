"use strict";
// Closed-sphere normal tube for the frozen section tensor, all material points and phases.
const forms={
  "pre": "H=.0097\nT=.0406\nTtwo=T^2\nv=p^2\nu=a^2\nux=2*a*p\nuxx=2*(v+a*pp)\nvx=2*p*pp\nvxx=2*(pp^2+p*ppp)\nbe=.000177\nbu=5.705e-8\nbuu=3.847e-9\nJu=8.248e-7\nJuu=4.136e-9\nell=Ttwo*a*p\nelone=Ttwo*(v+a*pp)\neltwo=Ttwo*(3*p*pp+a*ppp)",
  "mom": "hu=2*sqrt(count*h)*Ju\nhuu=2*count*Ju^2+2*sqrt(count*h)*Juu\naveC=be^2\ncu=2*be*bu\ncuu=2*(bu^2+be*buu)\nr=2*q*be+u*q*aveC+v*h\nru=2*q*bu+q*(aveC+u*cu)+v*hu\nruu=2*q*buu+q*(2*cu+u*cuu)+v*huu\nrx=ru*ux+h*vx\nrxx=ruu*ux^2+ru*uxx+2*hu*ux*vx+h*vxx\ngx=(ux*r+u*rx)/2\ngxxz=(uxx*r+2*ux*rx+u*rxx)/2",
  "full": "R=1.001\nsxx=sgxxz+sx^2\nnxx=ngxxz+sx*nx\nmy=ell*Pone+hy\nmxy=elone*Pone+hxy\nmxxy=eltwo*Pone+hxxy\nmyy=ell*Ptwo+hyy\njx=my*mxy\njxx=mxy^2+my*mxxy\nh=hy/amin\nhone=hxy/amin+hy*p/amin^2\nhtwo=hxxy/amin+2*hxy*p/amin^2+hy*(pp/amin^2+2*p^2/amin^3)\nmzero=p*Ttwo*sqrt(ss)+sqrt(8)*h\nmone=pp*Ttwo*sqrt(ss)+sqrt(8)*hone\nmtwo=ppp*Ttwo*sqrt(ss)+sqrt(8)*htwo\nshearShift=mzero^2/(2*Ttwo)\nnormalized=p*Ttwo*Pone+h\nex=(nrx/2+nr*sx/4)/Ttwo+(mzero*mone+mzero^2*jx/4)/Ttwo\nexx=(nrxx/2+nrx*sx/2+nr*(sxx+sx^2)/4)/Ttwo+(mone^2+mzero*mtwo+mzero*mone*jx+mzero^2*(jxx+jx^2)/4)/Ttwo\nvertone=1.4*nx/(8/15)\nverttwo=(1.4*nxx+2*vertone*nx)/(8/15)\nsfone=Ttwo*ux/6\nsftwo=Ttwo*uxx/6+Ttwo^2*ux^2/60\ncap=1.4\nHcap=cap^2/(1+sqrt(1-Ttwo*cap^2))\nco=sqrt(1-u*Ttwo*cap^2)\nL=1.041\nbL=1.035\nD=1.383\nB=8.01\nqU=Ttwo*cap^4/(2*co*(1+co)^2)\nqUF=Ttwo*cap^3/(2*co^3)\nqUU=Ttwo^2*cap^6/(2*co^5)\nfonefixed=L*sfone+bL*vertone\ntauone=(ex+nx*Hcap+L*fonefixed/co+B*qU*ux)/.26545\nfoneL=fonefixed+D*tauone\nfone=1.4*sfone+vertone+2.8*tauone\nftwofixed=L*sftwo+2*sfone*(bL*vertone+D*tauone)+bL*(verttwo+4*vertone*tauone)\ntautwo=(exx+nxx*Hcap+2*sx*(L*foneL/co+B*qU*ux)+B*(qUU*ux^2+qU*uxx)+2*qUF*ux*sqrt(B)*foneL+foneL^2/co^3+L*ftwofixed/co)/.26545\nftwoL=ftwofixed+D*tautwo\nz=T*a*cap\nzone=T*(p*cap+a*fone)\nzoneL=T*(p*L+a*foneL)\nztwoL=T*(pp*L+2*p*foneL+a*ftwoL)\ncx=H*(nx+T*a*L*zoneL/co)\ncxx=H*(nxx+2*sx*T*a*L*zoneL/co+zoneL^2/co^3+T*a*L*ztwoL/co)\nYx=cx+4.01*H*jx\nYxx=cxx+4.01*H*jxx+2*jx*Yx+my*myy*Yx^2\nZx=H*(nx*z+sqrt(4.01)*zoneL)\nZxx=H*(nxx*z+2*sx*sqrt(4.01)*zoneL+sqrt(4.01)*ztwoL)\nXx=elone*Pz+hx+my*Yx\nXxx=eltwo*Pz+hxx+2*mxy*Yx+myy*Yx^2+my*Yxx\ndx=my\nalpha=zone/co\nphix=mxy+myy*Yx\nnkSq=(a*8.9995)^2+myy^2\nbKSq=R^2*(alpha^2+phix^2)\naKSq=Xxx^2+Yxx^2+Zxx^2\nFG=(1+Xx)*dx+Yx+Zx*z\nlamSq=Xx^2+Yx^2+Zx^2",
  "global": "T=.0406\ncap=1.4\nbe=.000177\nbu=5.705e-8\nqint=5.002\nv=29.1\nJint=1.667e-10\nJmax=1.544e-11\nPone=.004896\nPtwo=2.55364\nPz=.000094643\nss=.000063682\nco=sqrt(1-T^2*cap^2)\nrhoInf=(2*be+be^2+v*Jmax)/2\nrhoL=(2*qint*be+qint*be^2+v*Jint)/2\ntargetShift=(2*qint*bu+qint*be^2+v*Jint)/(2*T^2)+(2*qint*be)*rhoInf/(4*T^2)+T^2*ss*v/2+.000058\ncorrection=cap*rhoL/(8/15)\nL=1.041\nfd=1.035*correction+T^2*(L+1.035*correction)/6\ncmpL=L+fd\nres=targetShift+cap^2*rhoL/2+fd*(L+cmpL)/2+cmpL^2*(1/(1+co)-.5)\nmargin=(.26545-.03*1.909/co^3)*.03\ndf=cap*T^2/6+correction+.03*2.8\njmax=sqrt(1+(T^2*sqrt(v)*Pone+.000014)^2)\nydrift=.0388*(rhoInf+(1-co)+(jmax-1))\nmoment=.031156+.0388*(df+rhoInf*cap+df+cap*(jmax/co-1))+ydrift*cap",
  "end": "nk=sqrt(nkSq)\nbK=sqrt(bKSq)\naK=sqrt(aKSq)\nlambda=sqrt(1-dx^2)-sqrt(lamSq)\nmk=(bK+FG*R^2*nk)/lambda\nlk=(aK+2*FG*bK+FG^2*R^2*nk)/lambda^2\ndet=(9.001-nk)*(9.001-lk)-mk^2\nsy=sqrt(1+dx^2)*z/co\nSx=(Zx+sy*Yx)/(1-Xx)\nsupport=(.11394034-a*T*moment-(xu+ell*Pz+hz+.0388*dx)*Sx)/sqrt(1+Sx^2+(sy+dx*Sx)^2)\namp=.000336\nrate=.019\naccel=1.152\ndist=.00222\ndv=amp+rate*dist\nincline=amp+2*dv/(2*lambda-dv)\nsupportRot=support-amp*dist-.44*incline\nlambdaRot=lambda-dv\nFGRot=FG+dv\nbRot=bK+rate*R\naRot=aK+2*rate*sqrt(lamSq)+accel*dist+rate^2*dist\nmkRot=(bRot+FGRot*R^2*nk)/lambdaRot\nlkRot=(aRot+2*FGRot*bRot+FGRot^2*R^2*nk)/lambdaRot^2\ndetRot=(9.01-nk)*(9.01-lkRot)-mkRot^2"
};
function exactTensorBounds(par,q){
 if(par.sx!==9||par.sy!==17||par.ax!==.04||par.bx!==.86||par.controls.length!==9||
    par.controls.some(a=>a.length!==128||a.some(v=>!Number.isSafeInteger(v))))throw Error("tensor controls");
 const zero=q(0),one=q(1),ax=q(1,25),span=q(41,50),ell=q(309,1000).times(span),width=q(97,1250);
 const rawEdges=[0,40,125,250,375,460,500,540,625,750,875,960,1000].map(v=>q(v,1000));
 const knots=n=>[...Array(6).fill(zero),...Array.from({length:n-1},(_,i)=>q(i+1,n)),...Array(6).fill(one)];
 function derivative(A,kn,p,L){return A.slice(1).map((v,i)=>v.map((z,j)=>z.minus(A[i][j]).times(q(p)).over(kn[i+p+1].minus(kn[i+1]).times(L))));}
 function binary(v){if(v===0)return zero;const b=new DataView(new ArrayBuffer(8));b.setFloat64(0,v);const u=b.getBigUint64(0),exp=Number((u>>52n)&2047n),m=(1n<<52n)+(u&((1n<<52n)-1n));if(v<0||exp===0||exp>=2047)throw Error("endpoint");return exp<=1075?q(m,1n<<BigInt(1075-exp)):q(m<<BigInt(exp-1075));}
 const records=[];for(const control of par.controls){
 let X=Array.from({length:14},(_,i)=>Array.from({length:22},(_,j)=>i>=3&&i<11&&j>=3&&j<19?q(control[(i-3)*16+j-3],1n<<48n):zero)),kx=knots(9);
 for(let a=0;a<=2;a++){const deg=5-a;for(let i=0;i<X.length;i++){
 let Y=X[i].map(v=>[v]),ky=knots(17);const max=[];
 for(let b=0;b<=2;b++){let m=zero;for(const [v] of Y){const w=v.n<0n?zero.minus(v):v;if(m.less(w))m=w;}
 const up=m.n?m.number()+1e-15:0;if(binary(up).less(m))throw Error("failed upper conversion");max.push(up);
 if(b<2){Y=derivative(Y,ky,5-b,width);ky=ky.slice(1,-1);}}
 records.push({a,lo:ax.plus(span.times(kx[i])),hi:ax.plus(span.times(kx[i+deg+1])),max});}
 if(a<2){X=derivative(X,kx,deg,ell);kx=kx.slice(1,-1);}}
 }
 return ([j,k])=>{const l=rawEdges[j],h=rawEdges[j+1].minus(l).over(q(16)),lo=l.plus(h.times(q(k))),hi=lo.plus(h),out=Array.from({length:3},()=>[0,0,0]);
 for(const r of records){if(r.lo.less(hi)&&lo.less(r.hi))for(let b=0;b<=2;b++)out[r.a][b]=Math.max(out[r.a][b],r.max[b]);}return out;};
}
function fullBound(rows,forms,kernel,tensor){const {evalLines,c}=kernel,global=evalLines(forms.global,{}),edges=[0,.04,.125,.25,.375,.46,.5,.54,.625,.75,.875,.96,1];
 if(global.res[1]>=global.margin[0])throw Error("amplitude-zero comparison");
 let extraNorm=0,maxShift=0,rotDet=Infinity,rotSupport=Infinity,rotL=0,det=Infinity,mn=Infinity,worst=null,maxLK=0,maxNK=0,maxAX=0;
 for(const [j,i,...r] of rows){const z=Object.fromEntries(r.map((v,k)=>[['a','p','pp','ppp'][k],c(Math.max(-v[0],v[1]))]));
 const a=evalLines(forms.pre,z);const get=(m,n,h)=>evalLines(forms.mom,{...a,count:c(m),q:c(n),h:c(h)}),s=get(1,1,1.544e-11),n=get(8,5.002,1.667e-10);
 const par=tensor([j,i,...r]); const b=evalLines(forms.full,{...a,...par,Pone:global.Pone,Ptwo:global.Ptwo,Pz:global.Pz,ss:global.ss,nrx:n.rx,nr:n.r,nrxx:n.rxx,sgxxz:s.gxxz,ngxxz:n.gxxz,sx:s.gx,nx:n.gx});
 const end=evalLines(forms.end,{...b,moment:global.moment,xu:c(.111+.309*(edges[j]+(i+1)/16*(edges[j+1]-edges[j]))+1e-12)});
 extraNorm=Math.max(extraNorm,end.normalized[1]);maxShift=Math.max(maxShift,end.shearShift[1]);rotDet=Math.min(rotDet,end.detRot[0]);rotSupport=Math.min(rotSupport,end.supportRot[0]);rotL=Math.max(rotL,end.lkRot[1]); if(end.detRot[0]<=0||end.supportRot[0]<=.1106||end.nk[1]>=9.01||end.lkRot[1]>=9.01||end.normalized[1]>=.0009||end.shearShift[1]>=.000058)throw Error("whole rotated shape or amplitude "+[j,i,end.detRot,end.normalized,end.shearShift]); if(end.lambda[0]<.99||end.nk[1]>=9.001||end.lk[1]>=9.001||end.det[0]<=0)throw Error("curvature "+[j,i,JSON.stringify(end.det)]);
 det=Math.min(det,end.det[0]);maxLK=Math.max(maxLK,end.lk[1]);maxNK=Math.max(maxNK,end.nk[1]);maxAX=Math.max(maxAX,end.Sx[1]);
 if(end.support[0]<mn){mn=end.support[0];worst=[j,i];}
 }
 return {extraNorm,maxShift,rotDet,rotSupport,rotL,strips:rows.length,sectionalDiagonal:maxNK,longitudinalDiagonal:maxLK,determinantMargin:det,curvature:9.001,support:mn,supportStrip:worst,maxGraphX:maxAX,residualAtCentralRoot:global.res[1],minimumChange:global.margin[0],normalizedSupportMoment:global.moment[1]};}
function run(cold=true){
 const fs=require("fs"),path=require("path"),crypto=require("crypto"),read=(f,h)=>{const t=fs.readFileSync(path.join(__dirname,f),"utf8");if(crypto.createHash("sha256").update(t).digest("hex")!==h)throw Error("identity "+f);return t;};
 const raw=read("3f95_r262_unequal_grip_preserved_strip.cjs","8308e824f65ebc3bf832f5955208636a70de37f2440aa239c47965c46524e8b5"),q=Function("module",raw+"\nreturn q;")({});
 const param=read("3f95_r262_spatial_tensor_section.cjs","4cab5298da1e9baeffddae056c3c389557412d00c88c1911d32fb214eee84bb8"),par=Function("module","require",param+"\nreturn parameters;")({},undefined);
 const rot=read("3f95_r262_spatial_wing_ring_rotations.cjs","f74c55502c1c553529b789e3ebfa274c00739e93a5b809b6e5806624845e40da"),rForm=read("3f95_r262_spatial_wing_ring_geometry.cjs","9d9c54f8fbc94b6f10b755a8af13f891c2e84d810be98a068c231d1d97814d81");
 const rotNorm=Function("module","require",rForm+"\nreturn exactNorms;")({},undefined)(Function("module","require",rot+"\nreturn controls;")({},undefined),q);
 read("3f95_r262_spatial_wing_complete_geometry.cjs","bf4cecbf4ca0164c0a6d634d7273c0428082d057ec26f5bc588b4bc727830fd4");
 const g=require("./3f95_r262_spatial_wing_complete_geometry.cjs");
 if(cold){const r=g.run();if(r.controls!=="19948cf4d772ba5d71c2d745ef6d6ea7168c5093f6d2a398aac465f5c5ec5d42"||r.root<=.26545)throw Error("R416 amplitude input");}
 const ss=read("3f95_r262_spatial_radial_controls.cjs","fccd65724e033fe42f51d72b9b59c838880df3513bfd8ff3c59f7d985282d7bb"),
 rows=Function("module",ss+"\nreturn taperProof;")({})(q),vals=exactTensorBounds(par,q),kernel=g.enclosureKernel(),c=kernel.c;
 function tensor(row){const v=vals(row),am=v.flat().every(w=>!w)?1:row[2][0];if(am<=0||v[0][1]>.000014)throw Error("active support "+[row[0],row[1],am,v[0][1]]);const V=[v[0][0],v[1][0],v[2][0],v[0][1],v[1][1],v[2][1],v[0][2]];return Object.fromEntries([...['hz','hx','hxx','hy','hxy','hxxy','hyy'].map((k,i)=>[k,c(V[i])]),['amin',[am,am]]]);}
 const result=fullBound(rows,forms,kernel,tensor);
 if(result.strips!==192||result.rotDet<=0||result.rotSupport<=.1106||9.01*.1106>=1||.1106<=.1*1.105771121681389)throw Error("complete tube");
 return {result,rotation:rotNorm,reach:.1106,diameterUpper:1.105771121681389};
}
if(typeof module!=="undefined")module.exports={exactTensorBounds,forms,fullBound,run};
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run()));