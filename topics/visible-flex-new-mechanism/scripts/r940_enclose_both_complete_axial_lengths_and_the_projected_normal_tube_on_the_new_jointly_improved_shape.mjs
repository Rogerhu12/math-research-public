// Directed integer interval operations for the complete modified band.
function certifySupportStep(coefficients,A,Bv,xiNum,xiDen,ny=384,nu=384) {
  const Q=1000000000000n;
  const min=(...x)=>x.reduce((a,b)=>a<b?a:b);
  const max=(...x)=>x.reduce((a,b)=>a>b?a:b);
  const divfloor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b);
  const divceil=(a,b)=>-divfloor(-a,b);
  const ratio=(a,b)=>[divfloor(BigInt(a)*Q,BigInt(b)),divceil(BigInt(a)*Q,BigInt(b))];
  const x=(n)=>ratio(n,1);
  const plus=(a,b)=>[a[0]+b[0],a[1]+b[1]];
  const neg=a=>[-a[1],-a[0]];
  const sub=(a,b)=>plus(a,neg(b));
  const times=(a,b)=>{let v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [divfloor(min(...v),Q),divceil(max(...v),Q)]};
  const square=a=>[a[0]<=0n&&a[1]>=0n?0n:divfloor(min(a[0]*a[0],a[1]*a[1]),Q),divceil(max(a[0]*a[0],a[1]*a[1]),Q)];
  const root=n=>{if(n===0n)return 0n;let k=BigInt(Math.floor(Math.sqrt(Number(n))));while(k*k>n)k--;while((k+1n)*(k+1n)<=n)k++;return k};
  const hypot=(a,b)=>{let v=plus(square(a),square(b));return [root(v[0]*Q),root(v[1]*Q)+1n]};
  const scale=(a,n,d)=>[divfloor(a[0]*BigInt(n),BigInt(d)),divceil(a[1]*BigInt(n),BigInt(d))];
  const expand=a=>[max(0n,a[0]),max(0n,a[1])];
  const unit=a=>[min(Q,max(0n,a[0])),min(Q,max(0n,a[1]))];
  const mono=(f,a)=>[f([a[0],a[0]])[0],f([a[1],a[1]])[1]];
  const power=(a,k)=>{let b=x(1);for(let j=0;j<k;j++)b=times(b,a);return b};
  const poly=(a,coeffs)=>coeffs.reduce((b,c)=>plus(times(b,a),x(c)),x(0));
  const S=t=>mono(a=>{let w=unit(a);return times(power(w,3),poly(w,[6,-15,10]))},t);
  const I=t=>mono(a=>{let w=unit(a);return plus(times(power(w,4),plus(times(w,sub(w,x(3))),ratio(5,2))),expand(sub(a,x(1))))},t);
  const H=ratio(1081,1000),R=ratio(94,100),d=ratio(1,25),one=x(1),B=ratio(53,100),eta=ratio(35,100);
  const A0=sub([ratio(413763822,100000000)[0],ratio(413866099,100000000)[1]],R);
  const B0=sub([ratio(102008756,100000000)[0],ratio(102798556,100000000)[1]],R);
  const J25=I(x(25));
  function row(t,L){
    let a=sub(one,scale(I(scale(t,25,1)),2,49)),der=neg(scale(S(scale(t,25,1)),50,49));
    let y=plus(H,times(L,scale(sub(J25,I(scale(sub(one,t),25,1))),2,49)));
    let dy=times(L,scale(S(scale(sub(one,t),25,1)),50,49));
    let dist=expand(sub(y,H)),wprime=times(B,scale(I(scale(dist,25,1)),1,25));
    let v=unit(scale(dist,25,1)),tail=expand(sub(dist,d));
    let w=times(B,plus(times(square(d),times(power(v,5),plus(ratio(1,2),times(v,plus(ratio(-1,2),scale(v,1,7)))))),
                  plus(scale(tail,1,50),scale(square(tail),1,2))));
    return {a,der,y,dy,wprime,w}
  }
  const fract=(a,b)=>{if(b[0]<=0n)throw Error('zero denominator');return times(a,[divfloor(Q*Q,b[1]),divceil(Q*Q,b[0])])};
  const ivsqrt=a=>[root(max(0n,a[0])*Q),root(max(0n,a[1])*Q)+1n];
  const bin=(n,k)=>{if(k<0||k>n)return 0;let c=1;for(let i=1;i<=k;i++)c=c*(n-i+1)/i;return Math.round(c)};
  const zero=x(0),qu=[ratio(214,100)[0],ratio(216,100)[1]],band=ratio(178,100);
  const hge=ratio(16,1000),Dlim=ratio(9345,1000);
  let angle=[],glist=[];
  const gpow=[[1],[1,-2],[1,-8,8],[1,-18,48,-32]].map((c,m)=>{
    let powerPolynomial=Array(m+3).fill(0);
    c.forEach((a,k)=>{powerPolynomial[k+1]+=4*a;powerPolynomial[k+2]-=4*a});
    let n=m+2,coef=Array(n+1).fill(0).map((_,j)=>powerPolynomial.slice(0,j+1).reduce((a,v,k)=>plus(a,ratio(v*bin(j,k),bin(n,k))),zero));
    return coef
  });
  const deriv=c=>c.slice(0,-1).map((v,j)=>scale(sub(c[j+1],v),c.length-1,1));
  const val=(c,z)=>{let pow=Array.from({length:c.length},(_,j)=>power(z,j)),q=unit(sub(one,z)),
                   comp=Array.from({length:c.length},(_,j)=>power(q,j));
    return c.reduce((v,w,j)=>plus(v,scale(times(w,times(pow[j],comp[c.length-1-j])),bin(c.length-1,j),1)),zero)};
  // A second, independently rigorous range via the first derivative about the cell midpoint reduces Bernstein dependency.
  const vsmall=(c,z)=>{let h=(z[0]+z[1])/2n,delta=[z[0]-h,z[1]-h];
    let a=val(c,[h,h]);if(c.length==1)return a;
    let d=deriv(c),b=val(d,z),u=plus(a,times(delta,b)),un=val(c,z);
    return [max(u[0],un[0]),min(u[1],un[1])]
  };
  for(let j=0;j<nu;j++){
    let u=[ratio(j,nu)[0],ratio(j+1,nu)[1]],v=unit(sub(one,u)),z=ivsqrt(u),xx=ivsqrt(v);
    const ee=hypot(times(eta,xx),z),lo=[max(times(A0,xx)[0],times(B0,z)[0]),max(times(A0,xx)[1],times(B0,z)[1])],
         hi=plus(times(A0,xx),times(B0,z)),em=xx[0]<eta[1]?one:[0n,min(Q,plus(times(eta,xx),times(ratio(937,1000),z))[1])];
    angle.push({z,xx,ee,lo,hi,em});
    glist.push(gpow.map(c=>{let a=vsmall(c,u),b=vsmall(deriv(c),u),d2=vsmall(deriv(deriv(c)),u);
      return [a,plus(a,plus(scale(times(times(u,v),d2),4,1),scale(times(sub(one,scale(u,2,1)),b),2,1)))]
    }))
  }
  const ccoef=Array.from({length:4},(_,k)=>Array.from({length:14},(_,j)=>j<4||j>9?zero:
              ratio(BigInt(coefficients[j-4][k])*256n*BigInt(bin(5,j-4)),
                100000000n*BigInt(bin(13,j)))));
  const blend=ratio(xiNum,xiDen);
  const axisCoef=A.map((row,i)=>Array.from({length:14},(_,j)=>j<4||j>9?zero:times(ratio(256*bin(5,j-4),bin(13,j)),plus(ratio(row[j-4],1e8),times(blend,ratio(Bv[i][j-4]-row[j-4],1e8))))));
  let minEllipse=10n*Q,minWaist=10n*Q;
  let curvature=0n,minradius=1000n*Q,diameter=0n,where=[];
  for(let i=0;i<ny;i++){
    const y=[ratio(i,ny)[0],ratio(i+1,ny)[1]],q=plus(ratio(18,100),times(y,band)),o=sub(fract(q,qu),ratio(1,49));
    const f=sub(one,power(o,3)),f1=fract(scale(square(o),3,1),qu),aa=fract(scale(o,6,1),square(qu));
    const tail=sub(q,d),wp=times(B,sub(q,ratio(1,50))),
         w=times(B,plus(ratio(1,4375),plus(scale(tail,1,50),scale(square(tail),1,2)))),
         ee=scale(power(tail,4),1,50),ep=scale(power(tail,3),2,25),epp=scale(square(tail),6,25);
    const delta=axisCoef.map(c=>[vsmall(c,y),fract(vsmall(deriv(c),y),band),fract(vsmall(deriv(deriv(c)),y),square(band))]);
    minEllipse=min(minEllipse,plus(ee,delta[1][0])[0]);minWaist=min(minWaist,plus(f,delta[0][0])[0]);
    const ww=ccoef.map(c=>[vsmall(c,y),fract(vsmall(deriv(c),y),band),fract(vsmall(deriv(deriv(c)),y),square(band))]);
    for(let j=0;j<nu;j++){
      const t=angle[j],g=glist[j];
      const add=(d,k)=>ww.reduce((v,z,a)=>plus(v,times(z[d],g[a][k])),zero);
      const h=add(0,0),hp=add(1,0),h2=add(2,0),rho=add(0,1);
      let rr=plus(rho,plus(times(hge,plus(f,delta[0][0])),times(plus(ee,delta[1][0]),square(eta))));
      minradius=min(minradius,rr[0]);
      const hc=[t.lo[0],t.hi[1]],aa0=times(sub(delta[0][1],f1),hc),bb0=times(plus(ep,delta[1][1]),t.ee);
      const lo=plus(hp,plus(aa0,plus(times(wp,t.z),bb0)))[0];
      const hi=plus(hp,plus(aa0,plus(times(wp,t.em),bb0)))[1];
      const gap=max(0n,lo,-hi),oneq=plus(one,square([gap,gap]));
      const sec=plus(h2,plus(times(sub(delta[0][2],aa),hc),plus(times(B,t.em),times(plus(epp,delta[1][2]),t.ee))))[1];
      const cur=divceil(sec*Q,divfloor(oneq[0]*root(oneq[0]*Q),Q));
      if(cur>curvature){curvature=cur;where=[i,j]}
      const radial=plus(h,plus(times(plus(f,delta[0][0]),hc),plus(times(w,t.em),times(plus(ee,delta[1][0]),t.ee))))[1];
      const diameterUpper=scale(plus(R,hypot([max(0n,radial),max(0n,radial)],plus(q,ratio(1111,1000)))),2,1);
      diameter=max(diameter,diameterUpper[1]);
    }
  }
  const result={height_cells:ny,angle_cells:nu,regular_left_and_right: [0.18,1.96],sector_curvature_upper:Number(curvature)/Number(Q),
    sector_curvature_cell:where,angular_radius_lower:Number(minradius)/Number(Q),
    min_ellipse:Number(minEllipse)/Number(Q),min_waist:Number(minWaist)/Number(Q),new_support_diameter_upper:Number(diameter)/Number(Q)+.000008,old_complement_diameter_upper:9.315360609};
  if(minradius<=0n||minWaist<=0n||minEllipse<0n||curvature*188n>=Q*100n||diameter+8000000n>=Dlim[0])throw Error(JSON.stringify(result));
  return result;
}


function encloseLengthBracket(A,Bv,xiNum,xiDen,Lnum,Lden,ny=4096) {
  const Q=1000000000000n;
  const min=(...x)=>x.reduce((a,b)=>a<b?a:b);
  const max=(...x)=>x.reduce((a,b)=>a>b?a:b);
  const divfloor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b);
  const divceil=(a,b)=>-divfloor(-a,b);
  const ratio=(a,b)=>[divfloor(BigInt(a)*Q,BigInt(b)),divceil(BigInt(a)*Q,BigInt(b))];
  const x=(n)=>ratio(n,1);
  const plus=(a,b)=>[a[0]+b[0],a[1]+b[1]];
  const neg=a=>[-a[1],-a[0]];
  const sub=(a,b)=>plus(a,neg(b));
  const times=(a,b)=>{let v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [divfloor(min(...v),Q),divceil(max(...v),Q)]};
  const square=a=>[a[0]<=0n&&a[1]>=0n?0n:divfloor(min(a[0]*a[0],a[1]*a[1]),Q),divceil(max(a[0]*a[0],a[1]*a[1]),Q)];
  const root=n=>{if(n===0n)return 0n;let k=BigInt(Math.floor(Math.sqrt(Number(n))));while(k*k>n)k--;while((k+1n)*(k+1n)<=n)k++;return k};
  const hypot=(a,b)=>{let v=plus(square(a),square(b));return [root(v[0]*Q),root(v[1]*Q)+1n]};
  const scale=(a,n,d)=>[divfloor(a[0]*BigInt(n),BigInt(d)),divceil(a[1]*BigInt(n),BigInt(d))];
  const expand=a=>[max(0n,a[0]),max(0n,a[1])];
  const unit=a=>[min(Q,max(0n,a[0])),min(Q,max(0n,a[1]))];
  const mono=(f,a)=>[f([a[0],a[0]])[0],f([a[1],a[1]])[1]];
  const power=(a,k)=>{let b=x(1);for(let j=0;j<k;j++)b=times(b,a);return b};
  const poly=(a,coeffs)=>coeffs.reduce((b,c)=>plus(times(b,a),x(c)),x(0));
  const S=t=>mono(a=>{let w=unit(a);return times(power(w,3),poly(w,[6,-15,10]))},t);
  const I=t=>mono(a=>{let w=unit(a);return plus(times(power(w,4),plus(times(w,sub(w,x(3))),ratio(5,2))),expand(sub(a,x(1))))},t);
  const H=ratio(1081,1000),R=ratio(94,100),d=ratio(1,25),one=x(1),B=ratio(53,100),eta=ratio(35,100);
  const A0=sub([ratio(413763822,100000000)[0],ratio(413866099,100000000)[1]],R);
  const B0=sub([ratio(102008756,100000000)[0],ratio(102798556,100000000)[1]],R);
  const J25=I(x(25));
  function row(t,L){
    let a=sub(one,scale(I(scale(t,25,1)),2,49)),der=neg(scale(S(scale(t,25,1)),50,49));
    let y=plus(H,times(L,scale(sub(J25,I(scale(sub(one,t),25,1))),2,49)));
    let dy=times(L,scale(S(scale(sub(one,t),25,1)),50,49));
    let dist=expand(sub(y,H)),wprime=times(B,scale(I(scale(dist,25,1)),1,25));
    let v=unit(scale(dist,25,1)),tail=expand(sub(dist,d));
    let w=times(B,plus(times(square(d),times(power(v,5),plus(ratio(1,2),times(v,plus(ratio(-1,2),scale(v,1,7)))))),
                  plus(scale(tail,1,50),scale(square(tail),1,2))));
    return {a,der,y,dy,wprime,w}
  }
  const fract=(a,b)=>{if(b[0]<=0n)throw Error('zero denominator');return times(a,[divfloor(Q*Q,b[1]),divceil(Q*Q,b[0])])};
  const ivsqrt=a=>[root(max(0n,a[0])*Q),root(max(0n,a[1])*Q)+1n];
  const bin=(n,k)=>{if(k<0||k>n)return 0;let c=1;for(let i=1;i<=k;i++)c=c*(n-i+1)/i;return Math.round(c)};
  const zero=x(0),qu=ratio(Lnum,Lden),band=ratio(178,100);
  const hge=ratio(16,1000),Dlim=ratio(9345,1000);
  const blend=ratio(xiNum,xiDen);
  const cs=A.map((row,i)=>Array.from({length:14},(_,j)=>j<4||j>9?zero:
          times(ratio(256*bin(5,j-4),bin(13,j)),plus(ratio(row[j-4],1e8),times(blend,ratio(Bv[i][j-4]-row[j-4],1e8))))));
  const deriv=c=>c.slice(0,-1).map((v,j)=>scale(sub(c[j+1],v),c.length-1,1));
  const val=(c,z)=>{let pp=Array.from({length:c.length},(_,j)=>power(z,j)),q=unit(sub(one,z)),
                         dd=Array.from({length:c.length},(_,j)=>power(q,j));
    return c.reduce((v,w,j)=>plus(v,scale(times(w,times(pp[j],dd[c.length-1-j])),bin(c.length-1,j),1)),zero)};
  const midv=(c,z)=>{let h=(z[0]+z[1])/2n;return plus(val(c,[h,h]),times([z[0]-h,z[1]-h],val(deriv(c),z)))};
  let sum=x(0),C=cs.map(deriv);
  for(let i=0;i<ny;i++){
    const t=[ratio(i,ny)[0],ratio(i+1,ny)[1]],q=plus(ratio(18,100),times(t,band)),o=sub(fract(q,qu),ratio(1,49));
    const base=neg(fract(scale(square(o),3,1),qu)),grow=plus(times(ratio(53,100),sub(q,ratio(2,100))),scale(power(sub(q,ratio(4,100)),3),2,25));
    const [g,v]=C.map(c=>fract(midv(c,t),band));
    const diff=(axis,nu)=>{
      const p=plus(times(axis,base),times(nu,grow)),d=plus(times(axis,g),times(nu,v));
      return fract(times(d,plus(scale(p,2,1),d)),plus(hypot(one,plus(p,d)),hypot(one,p)))
    };
    sum=plus(sum,sub(diff(A0,eta),diff(B0,one)));
  }
  return times(scale(sum,1,ny),band).map(v=>Number(v)/Number(Q))
}


const C = [[-26976000,10308102,4499367,1344970],[37817340,-18246835,-5344647,-2359570],[-45995594,23264845,5233237,3281116],[47113202,-23691246,-3824831,-3665644],[-42481840,19132964,1685050,3176054],[38479611,-12780954,824683,-2233135]];
const A = [[-5666205,1794664,-1199266,14084001,-35407999,58627310],[3670993,-8045069,13113047,-23065721,34219868,-48899058]], B = [[19320052,-25091224,20757926,-15963056,3551935,35829110],[-611488,-1132137,3251834,-9517480,14232069,-39217998]];
const num=8223501061021729, den=9007199254740992;
console.log('DIRECTED_FULL_SUPPORT_SECTOR',certifySupportStep(C,A,B,num,den,768,768));
for (const L of [214,216]) console.log('DIRECTED_ENTIRE_MIRROR_LENGTH_CHANGE',L,encloseLengthBracket(A,B,num,den,L,100,1024));
