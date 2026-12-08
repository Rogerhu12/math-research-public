'use strict';
const D=require('./c3_dynamic_shoulder_case'),O=require('./c3_travel_family'),I=require('./c3_inherit_time');
function coefficients(t,z,K,J,derivative=false){const d=2+3*J,n=3+6*J,out=new Float64Array(K*n),a=t*Math.PI;
 for(let i=0;i<K;i++){const o=i*n,k=i*d,v=derivative?1.5*Math.sin(a):(1-Math.cos(a))/2;
  out[o]=v*z[k];out[o+1]=v*z[k+1];for(let j=1;j<=J;j++){const co=derivative?3*j*Math.sin(j*a):1-Math.cos(j*a),sn=derivative?3*j*Math.cos(j*a):Math.sin(j*a),h=2+3*(j-1);
  for(let m=0;m<3;m++){const w=z[k+h+m];out[o+h+m]=co*w;out[o+d+1+h-2+m]=(m===1?-sn:sn)*w;}}}return out;}
function run(get,read,grid){const m={exports:{}},src=read('c3_dynamic_whole_movie'),tag='z=coefficients(t,mid,end,A.options.k,A.options.j)',tag2="mid=get('mid-phase').z,end=get('end-phase').z";
 if(!src.includes(tag)||!src.includes(tag2))throw Error('time audit source signature');
 const code=src.replace(tag,'z=toFull(t,mid,A.options.k,A.options.j)').replace(tag2,"mid=get('travel').z").replace('vel=rate(t,mid,end,A.options.k,A.options.j)','vel=toFull(t,mid,A.options.k,A.options.j,true)');
 new Function('module','require','process','toFull',code)(m,n=>n.endsWith('c3_dynamic_material')?{data:I.compile(read).data}:n.endsWith('c3_dynamic_shoulder_case')?{controls:D.controls,options:O.o}:require(n),{argv:[]},coefficients);
 return m.exports.movie(get,read,grid);
}
module.exports={run,coefficients};if(require.main===module){const fs=require('fs'),path=require('path'),dir=process.argv[2],get=n=>JSON.parse(fs.readFileSync(path.join(dir,n+'.json'),'utf8')),read=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8');
 console.log(JSON.stringify(run(get,read,{...D.fine,cloudRings:83,times:16})));
}
