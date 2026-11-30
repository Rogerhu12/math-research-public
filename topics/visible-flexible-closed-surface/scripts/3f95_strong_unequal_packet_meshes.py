"""Release three watertight STL frames for the unequal-pair thick sphere or a literal descendant."""
import inspect,importlib.util,hashlib
from pathlib import Path
HERE=Path(__file__).resolve().parent
def load(n):
    s=importlib.util.spec_from_file_location(n,HERE/(n+'.py'));v=importlib.util.module_from_spec(s);s.loader.exec_module(v);return v
W=load('3f95_strong_eight_packet_meshes');E=load('3f95_strong_unequal_packet_seed')
def run():
    if hashlib.sha256(Path(W.__file__).read_bytes()).hexdigest()!='04f7d648c7b339ee19a16e8fa8d567382735a271f87e8d4ba3910a184f8ccf43':raise ValueError('mesh topology source')
    cursor="once('for(let j=0;j<3;j++)for(const z'"
    lines=[
      ('[[-.38,-.04],[.38,-.04],[.38,.04],[0,.67],[-.38,.04]]','[[-.425,-.04],[.425,-.04],[.425,.04],[0,.699],[-.425,.04]]'),
      ('width=.01,theta=.0415,plate=.108,end=.374,center=.005','width=.0097,theta=.0406,plate=.111,end=.420,center=.00485'),
      ('-.38,.38,-plate,plate','-.425,.425,-plate,plate'),
      ('[-.04,.04,-.036,.036,-center,center]','[-4*width,4*width,-.035,.035,-center,center]'),
      ('0,.47*.04,.47*.96,.47,.5,.53,1-.47*.96,1-.47*.04,1','0,.476*.015,.476*.985,.476,.5,.524,1-.476*.985,1-.476*.015,1'),
      ('Math.abs(x)<=plate&&y>=.47*width-1e-15&&y<=.53*width+1e-15','Math.abs(x)<=plate&&y>=.476*width-1e-15&&y<=.524*width+1e-15')]
    sql="".join("once("+repr(a)+","+repr(b)+");\n" for a,b in lines)
    if W.JS.count(cursor)!=1:raise ValueError('true inlay hook')
    js=W.JS.replace(cursor,sql+cursor).replace('3f95 shaped eight packets C2 sphere ','3f95 unequal eight packets C2 sphere ')
    body=inspect.getsource(W.main).replace('3f95_strong_eight_curved_envelope.py','3f95_strong_unequal_packet_seed.py').replace("family='eight-shaped'","family='unequal-eight'")
    ns=dict(vars(W),JS=js,Eight=E);exec(compile(body,str(__file__),'exec'),ns);ns['main']()
if __name__=='__main__':run()
