import {readFile,writeFile,mkdir} from 'node:fs/promises';
import {join} from 'node:path';
import {pathToFileURL} from 'node:url';
import {buildR487Bidirectional} from './2026-12-06-e68bc6c3-amplitude-R487-threefold-sixjet-provider.mjs';
import {scalarPolarPort} from './2026-12-06-e68bc6c3-amplitude-full-threefold-scalar-polar-boundary.mjs';
import {unpackSeed} from './2026-12-06-e68bc6c3-amplitude-smooth-turning-pair-replay.mjs';
import {decodeScalarNodes} from './2026-12-06-e68bc6c3-R487-46-scalar-nodes.mjs';
const prefix='2026-12-06-e68bc6c3-R487-46-scalar',modes=128,na=170,ns=3,scales=[1e14,1e13,1e12],quantities=['v','vt','vtt'];
function collector(){
  const values=[[],[],[]],times=[],ends=[],groups=[0,161,594,769,847];
  const cw=Array.from({length:modes+1},(_,m)=>Float64Array.from({length:na+1},(_,j)=>
    (m===0?1:2)*(j===0||j===na?.5:1)*Math.cos(Math.PI*m*j/na)/na));
  const radii=[],endpoint=[],differences=Array(6).fill(0);
  const cb=(k,r,time,jets)=>{
    if(k%ns)return;
    const ring=k/ns,cols=[[],[],[]],idx=[0,1,3],cs=[[],[],[]];
    times[ring]=time;radii[ring]=r.w;
    for(let q=0;q<3;q++){
      const bg=jets[idx[q]];
      for(let m=0;m<=modes;m++){
        let s=0;
        for(let j=0;j<=na;j++)s+=cw[m][j]*(jets[6*j+idx[q]]-bg);
        if(m===0)s+=bg;
        cs[q][m]=s; cols[q][m]=Math.round(scales[q]*s);
      }
      values[q][ring]=cols[q];
    }
    if(ring===0||ring===847)endpoint.push({ring,w:r.w,coefficients:cs});
    for(let j=0;j<=na;j++){
      const a=[0,0,0,0,0,0],theta=Math.PI*j/na; 
      for(let m=0;m<=modes;m++){
        const C=Math.cos(m*theta),S=Math.sin(m*theta),wm=3*m,
          x=cols[0][m]/scales[0],y=cols[1][m]/scales[1],z=cols[2][m]/scales[2];
        a[0]+=C*x;a[1]+=C*y;a[2]-=wm*S*x;
        a[3]+=C*z;a[4]-=wm*S*y;a[5]-=wm*wm*C*x;
      }
      for(let l=0;l<6;l++)differences[l]=Math.max(differences[l],Math.abs(a[l]-jets[6*j+l]));
    }
  };
  return {cb,values,times,radii,endpoint,differences,groups};
}
function pack(column,start,stop,name,scale) {
  const bytes=[];
  function encode(n){
    do{const low=n%128;n=Math.floor(n/128);bytes.push(n?low+128:low);}while(n);
  }
  for(let j=0;j<=modes;j++){
    let last=0,step=0,zeros=0;
    const flush=()=>{if(zeros){encode(0);encode(zeros-1);zeros=0;}};
    for(let i=start;i<stop;i++){
      const v=column[i][j],next=v-last,d=next-step;
      if(d===0)zeros++;else{flush();encode(d<0?-(2*d+1):2*d);}
      last=v;step=next;
    }
    flush();
  }
  return {quantity:name,first:start,rows:stop-start,harmonics:modes,scale,
    encoding:'harmonic-major second differences; zero run; unsigned LEB128 then base64',
    payload:Buffer.from(bytes).toString('base64')};
}


function writeParts(vals){
 const files={};
 for(let q=0;q<3;q++){
   const get=(start,stop)=>pack(vals[q],start,stop,quantities[q],scales[q]);
   let start=0;while(start<848){
     let stop=848;if(get(start,stop).payload.length>=94000){
       let low=start+1,high=848;
       while(low<high){const mid=Math.ceil((low+high)/2);if(get(start,mid).payload.length<92000)low=mid;else high=mid-1;}
       stop=low;
     }
     const name=prefix+'-'+quantities[q]+'-'+String(start).padStart(3,'0')+'.json';
     files[name]=JSON.stringify(get(start,stop))+'\n';start=stop;
   }
 }
 return files;
}
const load=async name=>JSON.parse(await readFile(new URL('./2026-12-06-e68bc6c3-'+name,import.meta.url),'utf8'));
export async function regenerate(outputDirectory){
 const [metric,...raw]=await Promise.all([load('amplitude-frozen-conformal-metric-data.json'),
   ...[1,2,3,4,5,6].map(i=>load('amplitude-R487-threefold-46-part'+i+'.json'))]);
 const pieces=raw.map(unpackSeed),seed={...pieces[0],Z:pieces[0].Z.map((_,i)=>pieces.flatMap(p=>p.Z[i]))};
 const c=collector(),result=buildR487Bidirectional(metric,raw[0].c,seed,{onRing:c.cb,retain:false});
 delete result.jets;delete result.perRing;
 const files=writeParts(c.values),nodes=decodeScalarNodes(Object.values(files).map(s=>JSON.parse(s)),848);
 for(let i=0;i<848;i++)for(let j=0;j<=modes;j++)for(let q=0;q<3;q++){
   if(nodes[i][j][q]!==c.values[q][i][j]/scales[q])throw Error('Scalar integer round trip failed');
 }
 const times={description:'Rounded physical conformal time actually used by the R487 provider at each node, starting at the southern cutoff. R487 constructs the exact continuum parameters from its frozen metric. groupBoundaries are node indices.',groupBoundaries:c.groups,tau:c.times,eta:0,lambda:0,mode:3,nodes:848};
 files[prefix+'-material-time.json']=JSON.stringify(times)+'\n';
 const cap=[];
 for(const end of c.endpoint)for(const n of [24,48,96,128]){
   const [v,p]=end.coefficients,f=scalarPolarPort(v.slice(0,n+1),{w:end.w,north:end.ring===847,volterraSteps:110,volterraTime:14,volterraIterations:5,pad:4});
   let max=0,l1=0,kmax=0;
   for(let j=0;j<=n;j++){const er=Math.abs(f.p[j]-p[j]);if(max<er){max=er;kmax=j;}l1+=er;}
   cap.push({ring:end.ring,n,pErrorL1:l1,pErrorMax:max,maxHarmonic:kmax,meanSigned:f.p[0]-p[0],normalizedDefect:f.normalizedDefect,d0:f.d0,volterraChange:f.volterraChange,maxA:Math.max(...f.A.map(Math.abs))});
 }
 const receipt={classification:'Floating observation on the R487 annulus with unrounded traces in the independent cap test',options:{na,ns,ma:319,lo:4.70,hi:5.18,O:2.1031944,zNorth:4.20644613,angularOrder:4,radialOrder:6,eta:0,lambda:0},panels:847,materialNodes:848,rings:2542,cosineModes:129,coefficientCount:848*129*3,radialDevelopment:result,maximumNodalReconstructionDifference:c.differences,orderedJetComponents:['v','v_tau','v_theta','v_tautau','v_tautheta','v_thetatheta'],polarCapComparisons:cap};
 files[prefix+'-receipt.json']=JSON.stringify(receipt,null,2)+'\n';
 await mkdir(outputDirectory,{recursive:true});
 await Promise.all(Object.entries(files).map(([n,s])=>writeFile(join(outputDirectory,n),s)));
 return receipt;
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
 if(!process.argv[2])throw Error('Supply an output directory.');
 console.log(JSON.stringify(await regenerate(process.argv[2])));
}

export {collector as scalarNodeCollector,writeParts as encodeIntegerScalarColumns};
