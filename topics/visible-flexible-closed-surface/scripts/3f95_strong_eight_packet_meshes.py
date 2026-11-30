"""Three literal STL frames of the shaped eight-packet sphere and an optional field chain."""
import argparse,json,subprocess,tempfile,hashlib,importlib.util
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('eight',HERE/'3f95_strong_eight_curved_envelope.py');Eight=importlib.util.module_from_spec(sp);sp.loader.exec_module(Eight)
JS=r"""
const fs=require('fs'),crypto=require('crypto'),path=require('path');
const[mode,mesh,seed,folder]=process.argv.slice(2),hash=v=>crypto.createHash('sha256').update(v).digest('hex');
let text=fs.readFileSync(mesh,'utf8'),packet=fs.readFileSync(seed,'utf8');
if(hash(text)!=='77c0b542814c791f0c14621177556ffa56bcc5f8345c80b2296c38d9fd4744df'||hash(packet)!=='823c8d2b4bf693cb6bdcd0fa099f9dcc8aef16d692abe6d3f379baf1f7051dd1')throw Error('mesh identity');
function once(a,b){if(text.split(a).length!==2)throw Error(a);text=text.replace(a,b);}
once('for(let j=0;j<3;j++)for(const z','for(let j=0;j<4;j++)for(const z');
once('y>=-3*width-1e-14&&y<=3*width+1e-14','y>=-4*width-1e-14&&y<=4*width+1e-14');
once('y<-3*width-1e-14||y>3*width+1e-14','y<-4*width-1e-14||y>4*width+1e-14');
once('3f95 six true cylindrical packets C2 sphere ','3f95 shaped eight packets C2 sphere ');
if(mode==='grid'){once('const partial=[];','return {xn,yn,yt};const partial=[];');}
else {
 const start=text.indexOf('function trace(x,t){'),end=text.indexOf('const grid=(ix,iy)=>');
 if(start<0||end<start)throw Error('trace hook');
 text=text.slice(0,start)+'function trace(x,t){return sample(x,t,xn,yt);}\n '+text.slice(end);
}
const bytes=mode==='grid'?null:fs.readFileSync(path.join(folder,'packet-values.bin'));
function sample(x,t,xs,ys){
 const j=xs.indexOf(x),i=Math.round(2*t/Math.PI);if(j<0)throw Error('missing real trace');
 return ys.map((y,k)=>[0,1,2].map(l=>bytes.readDoubleLE(8*(((i*xs.length+j)*ys.length+k)*3+l))));
}
const geom=Function('module','require','sample',text+'\nreturn geometry;')({},undefined,sample);
const result=geom(packet,(i,b)=>{fs.writeFileSync(path.join(folder,['initial','middle','terminal'][i]+'.stl'),b,{flag:'wx'});return hash(b);});
console.log(JSON.stringify(result));
"""
def main():
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);p.add_argument('--groups',nargs='*',default=[],type=Path)
    o=p.parse_args();o.out.mkdir(parents=True,exist_ok=False)
    with tempfile.TemporaryDirectory() as td:
        run=Path(td)/'render.cjs';run.write_text(JS)
        cmd=lambda op:['node',str(run),op,str(HERE/'3f95_strong_six_packet_meshes.cjs'),str(HERE/'3f95_strong_packet_strip.cjs'),str(o.out)]
        grid=json.loads(subprocess.check_output(cmd('grid'),text=True));x=np.array(grid['xn']);y=np.array(grid['yt'])
        if len(grid['yn'])!=len(y):raise ValueError('inactive rows unexpected')
        s=Eight.build();t=np.pi*np.arange(3)/2;val=s.evaluate(x,y,t,16)[0];chain=[]
        sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
        for path in o.groups:
            with np.load(path,allow_pickle=False) as z:
                if str(z['seed'])!=sha(HERE/'3f95_strong_eight_curved_envelope.py') or list(map(str,z['background']))!=chain:raise ValueError('wrong material field')
                chain.append(sha(path))
                c=z['C'];m=int(z['modes'])
                def B(k,u):
                    b=BSpline(k,np.eye(len(k)-6),5,extrapolate=False)
                    return np.nan_to_num(b(u)[:,3:-3])
                T=np.stack([np.ones_like(t)]+[f(i*t) for i in range(1,m+1) for f in (np.cos,np.sin)],axis=1)
                corr=np.einsum('xi,yj,tk,ijkc->txyc',B(z['tx'],abs(x)),B(z['ty'],y),T,c,optimize=True)
                corr[:,x<0,:,0]*=-1;val+=corr
        f=o.out/'packet-values.bin'
        with f.open('xb') as v:np.asarray(val,dtype='<f8').tofile(v)
        try:report=json.loads(subprocess.check_output(cmd('write'),text=True))
        finally:f.unlink()
        print(json.dumps(dict(family='eight-shaped',fields=chain,**report)))
if __name__=='__main__':main()

