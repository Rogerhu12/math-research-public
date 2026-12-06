import {solveMatrix} from './2026-12-06-e68bc6c3-R487-physical-elliptic-collar-impedance.mjs';

function product(a,b,d){
 const c=new Float64Array(d*d);
 for(let i=0;i<d;i++)for(let k=0;k<d;k++)for(let j=0;j<d;j++)c[i*d+j]+=a[i*d+k]*b[k*d+j];
 return c;
}
function mass(row,j,k) {
 const r=Math.abs(j-k);
 if(r>=row[0].length)return 0;
 return 9*j*k*row[1][r]+row[2][r]+3*r*row[3][r];
}
function energyColumn(row,j,k) {
 const r=Math.abs(j-k);
 return r<row[0].length?row[0][r]:0;
}
function gradedElements(collar,stride){
 const elements=[];
 for(let i=0;i<collar.cells.length;i+=stride){
  const stop=Math.min(collar.cells.length,i+stride),h=collar.faces[stop]-collar.faces[i];
  let row=collar.cells[i];
  if(stop>i+1){
   row=row.map(co=>new Float64Array(co.length));
   for(let t=i;t<stop;t++){
    const wt=(collar.faces[t+1]-collar.faces[t])/h;
    for(let k=0;k<row.length;k++)for(let z=0;z<row[k].length;z++)row[k][z]+=wt*collar.cells[t][k][z];
   }
  }
  const minA=Math.min(...collar.radialCoefficientRanges.slice(i,stop).map(a=>a[0]));
  elements.push({row,h,minA,l:collar.faces[i],r:collar.faces[stop]});
 }
 return elements;
}

/** Fixed-band finite-element trial columns. No claims on the omitted coefficients are made by this floating observer. */
export function priceGradedPolarColumns(collar,carrier,width,options={}){
 const stride=options.stride??1,d=2*width+1,elements=gradedElements(collar,stride),
  first=carrier-width,full=options.full??false,trace=options.columns??[width];
 let boundary=null;
 for(let i=elements.length-1;i>=0;i--){
  const t=elements[i],Y=new Float64Array(d*d),Z=new Float64Array(d*d);
  for(let m=0;m<d;m++)for(let k=0;k<d;k++){
   const a=energyColumn(t.row,first+m,first+k)/t.h,
    b=t.h*mass(t.row,first+m,first+k);
   Y[m*d+k]=a+b/3;Z[m*d+k]=-a+b/6;
  }
  if(!boundary){boundary=Y;t.next=new Float64Array(d*d);continue;}
  t.next=solveMatrix(Y.map((v,k)=>v+boundary[k]),Z.map(v=>-v),d);
  const c=product(Z,t.next,d);boundary=Y.map((v,k)=>v+c[k]);
 }
 if(!full)return {boundary,columns:[]};
 const edge=elements[0].row[0].length-1,output=[];
 for(const col of trace){
  let y=new Float64Array(d);y[col]=1;
  for(const t of elements){t.left=y;const z=new Float64Array(d);
   for(let m=0;m<d;m++)for(let k=0;k<d;k++)z[m]+=t.next[m*d+k]*y[k];y=z;
  }
  const modes=d+2*edge,suffix=new Float64Array(modes),report={};
  let energy=0,outside=0,edgeModes=0,farTail=0,coefficientRatio=1,amin=Infinity,amax=0;
  for(const b of collar.radialCoefficientRanges){amin=Math.min(amin,b[0]);amax=Math.max(amax,b[1]);}
  coefficientRatio=amax/amin;
  const nodes=[(1-Math.sqrt(3/5))/2,.5,(1+Math.sqrt(3/5))/2],weights=[5/18,4/9,5/18];
  for(let i=elements.length-1;i>=0;i--){
   const t=elements[i],l=t.left,r=i+1===elements.length?new Float64Array(d):elements[i+1].left;
   for(let m0=0;m0<modes;m0++){
    const m=first-edge+m0;let slope=0,b0=0,b1=0;
    for(let k=0;k<d;k++){const a=energyColumn(t.row,m,first+k),b=mass(t.row,m,first+k);
     slope+=a*(r[k]-l[k])/t.h;b0+=b*l[k];b1+=b*r[k];}
    // The primitive of the linear interpolant is quadratic, so three Gauss points integrate its square exactly for the cellwise fitted coefficients.
    let s=0;
    for(let q=0;q<3;q++){
     const x=nodes[q],f=slope+suffix[m0]+t.h*(1-x)*(b0*(1-x)/2+b1*(1+x)/2);
     s+=weights[q]*f*f;
    }
    const price=s*t.h/t.minA;
    energy+=price;if(m<first||m>=first+d)outside+=price;
    if(Math.min(m0,modes-1-m0)<=7)edgeModes+=price;
    if(t.l>=.08)farTail+=price;
    suffix[m0]+=t.h*(b0+b1)/2;
   }
  }
  const imp=boundary[col*d+col];
  output.push({incident:first+col,impedance:imp,primitivePrice:energy,relativeToTrial:energy/imp,
   outsideTrialBandPrice:outside,lastEightOutputBandsPrice:edgeModes,outerActiveStripPrice:farTail,
   sampledMaxOverMinRadialCoefficient:coefficientRatio,fieldSymbolHalfBandwidth:edge,outputModes:modes});
 }
 return {boundary,columns:output};
}
