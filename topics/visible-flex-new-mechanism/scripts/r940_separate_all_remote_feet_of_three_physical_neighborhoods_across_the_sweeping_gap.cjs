"use strict";
const fs=require("node:fs"),opt=JSON.parse(fs.readFileSync(process.argv[2],"utf8"));
const loader=fs.readFileSync(opt.deps[4],"utf8").split("function marker(")[0];
if(loader.length>20000||!loader.includes("function steep("))throw Error("parent version");
const {steep,patches,scalar,minus,times,divided,trig,plateScore,axisRef}=
    new Function("require",loader+"\nreturn {steep,patches,scalar,minus,times,divided,trig,plateScore,axisRef}")(require);
const {stats,rad,S}=JSON.parse(fs.readFileSync(opt.sources[0].input,"utf8"));
if(stats.fail||S.length!==1673||rad!==.000003)throw Error("closure");
function enclose(i){
    let p=S.find(a=>a.idx===i),N=steep(p,p,rad),t=scalar(p.t),L=divided(scalar(4.11),trig(times(t,t)));
    let U=minus(scalar(opt.u,opt.du),L),P=patches(N),Y=[],remote=[];
    let lo=100,plate=100,wall=100,opposite=100;
    function distance(v,w){
        let d=v.x.reduce((s,x,j)=>s+(x-w.x[j])**2,0),z=Math.sqrt(d);
        if(!(z<60&&z>=0&&Math.abs(z*z-d)<1.e-11))throw Error('distance');
        return z-v.r-w.r-.00001;
    }
    function dive(a){
        if(a.label<=3&&a.label>=1){
            if(a.depth<8){for(let b of a.split())dive(b);return}
            let A=a.v[1],B=a.v[3];
            if(Math.min(A.s-A.sr,B.s-B.sr)>U[0]+U[1]+1.e-8||Math.max(A.s+A.sr,B.s+B.sr)<U[0]-U[1]-1.e-8)return;
            let E={...A,r:A.r+a.xerr},F={...B,r:B.r+a.xerr};
            Y.push({...E,r:E.r+distance({...E,r:0},{...F,r:0})+.00003+F.r});
        }else{
            if(a.depth<5){for(let b of a.split())dive(b);return}
            remote.push(a);
        }
    }
    for(let a of P)dive(a);
    if(!Y.length)throw Error("missing foot");
    for(let v of Y){
        for(let a of remote){
            let d=0;
            for(let j=0;j<3;j++){
                let x=Math.min(...a.v.map(b=>b.x[j]-b.r))-v.x[j];
                let y=v.x[j]-Math.max(...a.v.map(b=>b.x[j]+b.r));
                d+=Math.max(x,y,0)**2;
            }
            let z=Math.sqrt(d);
            if(!(z<60&&z>=0&&Math.abs(z*z-d)<1.e-11))throw Error('lower');
            lo=Math.min(lo,z-v.r-a.xerr-.00001);
        }
        for(let x of [v.x,[-v.x[0],-v.x[1],v.x[2]]]){
            plate=Math.min(plate,plateScore({v:[{...v,x}],xerr:0,nerr:0},0,0,0)-.00001);
        }
        wall=Math.min(wall,v.x[2]-v.r+2.35-.00001);
        for(let w of Y)opposite=Math.min(opposite,distance(v,{...w,x:[-w.x[0],-w.x[1],w.x[2]]}));
    }
    if(!Number.isFinite(lo+plate+wall+opposite))throw Error("bad");
    return {i,n:Y.length,lo,plate,wall,opposite};
}
let rows=opt.ids.map(enclose),data=JSON.stringify(rows),out=process.argv[3];
fs.mkdirSync(out,{recursive:true});fs.writeFileSync(out+"/remote.json",data);
console.log("ALL_REMOTE "+JSON.stringify({rows,sha:require("node:crypto").createHash("sha256").update(data).digest("hex")}));
