"""Interval tests for the whole segment from the original middle to
the fitted comparison surface. Include all labels and both limiting
principal curvatures, and a true tensor comparison to its endpoint.
"""
import ctypes,inspect
import r940_a_two_pose_obstruction_outside_eleven_regions_and_a_true_local_quartic_position_change as p
from r940_a_two_pose_obstruction_outside_eleven_regions_and_a_true_local_quartic_position_change import (
    d,m,s,g,c,q,sys,Path,A,one,zero,Counter,report,json,hashlib,np,mp,time,start,Poly,add)

# Insert after the original angular enclosure and product formulas.
part=r'''
constexpr int count=angles*33;
struct Cell { I h[count],v[count],w[count]; };
bool tests(const Cell& x,I e,I d){
    for(int i=0;i<angles;i++)for(int j=0;j<rad;j++){
        int k=i*33+j;I p[3],q[3],r[3];
        for(int n=0;n<3;n++,k+=rad){
            I E=e*x.h[k];
            p[n]=E+x.v[k];q[n]=E-x.v[k];r[n]=d*x.h[k]-x.w[k];
        }
        if(!pos(p[0],p[1],p[2])||!pos(q[0],q[1],q[2])||!pos(r[0],r[1],r[2]))return false;
    }
    return true;
}
void halved(const I *source,I *left,I *right,int axis){
    int n=axis?rad:angles;
    int h=axis?1:33;
    for(int j=0;j<(axis?angles:rad);j++)for(int k=0;k<3;k++){
        int offset=(axis?j*33:j)+k*rad;
        I a[rad];
        for(int i=0;i<n;i++)a[i]=source[offset+i*h];
        for(int i=0;i<n;i++){
            left[offset+i*h]=a[0];right[offset+(n-1-i)*h]=a[n-1-i];
            for(int t=0;t<n-i-1;t++)a[t]=(a[t]+a[t+1])*.5;
        }
    }
}
bool recurse(const Cell& x,I e,I d,int depth,long long* out){
    if(tests(x,e,d)){
        ++out[0];out[1]=std::max(out[1],(long long)depth);return true;
    }
    if(depth==10)return false;
    Cell a,b;
    int axis=1-depth%2;
    halved(x.h,a.h,b.h,axis);halved(x.v,a.v,b.v,axis);halved(x.w,a.w,b.w,axis);
    return recurse(a,e,d,depth+1,out)&&recurse(b,e,d,depth+1,out);
}
extern "C" int segment(const double* buf,const double* eps,long long *out){
    J h,y;unpack(h,buf);unpack(y,buf);
    Cell x{};
    Product weights;
    weights.add(h,h,x.h,I(1.));
    weights.add(y,y,x.w,I(1.));
    weights.add(y,y,x.v,I(1.));
    weights.add(h,y,x.v,I(-1.));
    weights.add(y,h,x.v,I(-1.));
    return recurse(x,I(eps[0],eps[1]),I(eps[2],eps[3]),0,out);
}
}
'''

def compile_segment():
    global segment
    prefix=m.cpp[:m.cpp.index('int tree(')].replace('::size','33')
    c.csrc+=g.cpp+prefix+part
    c.prepare()
    lib=ctypes.CDLL('./guard.so')
    g.certify=lib.certify
    g.certify.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p,ctypes.c_void_p]
    g.certify.restype=ctypes.c_int
    g.radius=c.native_data([A('.298672')])
    segment=lib.segment
    segment.argtypes=[ctypes.c_void_p]*3
    segment.restype=ctypes.c_int

def read_map(x,knots):
    m=40
    operators=c.operators(knots,m,False)
    for u in operators:
        assert np.max(np.diff(u.indptr))<=1 and np.all(abs(u.data)==1.)
    X,Y,Z=[(u@x[:-3]).reshape(len(knots)+2,m+3) for u in operators]
    assert np.array_equal(X,Y[:,::-1]) and np.array_equal(Z,Z[:,::-1]) and x[-1]==0.
    source=inspect.getsource(c.local_coefficients)
    source=source[:source.index('    item=')]+source[source.index('    def weights('):source.index('    layers=[]')]
    source=source.replace('def local_coefficients(cfg,scale,extra=False):','def read_radial(cfg,knots):')+'    return weights(knots)\n'
    env=dict(vars(c));exec(source,env)
    R=env['read_radial'](c.cfg,knots)
    assert R.nrows()==612 and R.ncols()==len(knots)+2
    return [R*c.Matrix([[c.exact(v)/q.scale for v in row] for row in u]) for u in (X,Y,Z)],[c.exact(v)/q.scale for v in x[-3:]]

def material(j,field):
    table,tail=field
    ix=j//6
    W=c.basis3(Poly([A(2*j+1)/480,one/480]),[A(i)/40 for i in range(-3,44)],ix)
    H=c.Matrix([[W[ix+r][k] for k in range(4)] for r in range(4)])
    data=[]
    for R in table:
        B=c.Matrix([[R[k,a] for a in range(ix,ix+4)] for k in range(612)])
        data.append([Poly(v) for v in (B*H).tolist()])
    # The symmetric middle has no anisotropic polar coefficient.
    for k in range(102):
        for r in range(6):
            data[2][6*k+r]+=tail[0]*s.polar[0][k][r]+tail[1]*s.polar[1][k][r]
    return data

def check(k,Y,T,epsilon,dev):
    data=m.derivs(Y,k,False)+m.derivs(T,k,False)
    eps=c.native_data([A(str(epsilon))/1000000,A(str(dev))/1000000])
    count=np.zeros(2,dtype=np.int64)
    def test(center,width,depth):
        buf=c.native_data(g.affine_angle(g.transform(data,center,width)))
        assert len(buf)==720
        if segment(buf.ctypes.data,eps.ctypes.data,count.ctypes.data):return True
        if depth==4:return False
        h=width/2
        return test(center-h,h,depth+1) and test(center+h,h,depth+1)
    return test(zero,one,0),count.tolist()

def worker(j):
    ids=c.cfg['ids'][1:]+[18]
    raw=c.full_panel(ids.index(18),j)
    B=material(j,baseline);D=material(j,change)
    def cell(k,X):return [v[6*k:6*k+6] for v in X]
    result=[]
    for k in range(102):
        X=[[Poly(v) for v in raw[18*k+6*i:18*k+6*(i+1)]] for i in range(3)]
        a,t=cell(k,B),cell(k,D)
        y=add(X,a);z=add(y,t)
        stats=Counter();bad=[]
        move=d.geometry((X,[y,z],[],[a,add(a,t)]),k,stats,bad)
        value=dev=0
        for e,q0 in [(50,7),(53,8),(60,10),(70,15),(90,30)]:
            ok,count=check(k,z,t,e,q0)
            if ok:value=e;dev=q0;break
        if not value:bad.append(('metric',j,k))
        result.append([j,k,value,dev,count,stats,move,bad])
    return result

def main():
    global baseline,change
    p.initialize(sys.argv[4])
    compile_segment()
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    ids=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
    old=[c.cfg['fine'][i] for i in ids]
    knots=[c.cfg['fine'][i] for i in sorted(set(ids+list(range(0,17))+list(range(69,81))))]
    y=np.load(sys.argv[4],allow_pickle=False)['x'][284]
    with np.load('target-surface.npz',allow_pickle=False) as z:
        x=z['y']
        assert z['angular']==40 and np.array_equal(knots,z['knots'])
        assert hashlib.sha256(x.astype('<f8').tobytes()).hexdigest()=='b6c9a8a0668f06c97b0c0ddd53d9c81f383aef1b45c20c374608850a6d3cb933'
    baseline=read_map(y,old)
    change=read_map(x,knots)
    report("READY",phase="controls",elapsed=time.monotonic()-start)
    rows=[]
    with mp.get_context('fork').Pool(4) as pool:
        for block in pool.imap_unordered(worker,range(240)):
            rows.extend(block)
            if not len(rows)%4080:report("PART",count=len(rows),elapsed=time.monotonic()-start)
    assert sorted((j,k) for j,k,*_ in rows)==[(j,k) for j in range(240) for k in range(102)]
    bad=[v for v in rows if v[-1]]
    data=json.dumps(sorted(rows),sort_keys=True,separators=(',',':')).encode()
    Path('whole-segment.json').write_bytes(data)
    report("RESULT",cells=len(rows),prices=Counter(v[2] for v in rows),dev=Counter(v[3] for v in rows),
           movement=max(v[6] for v in rows),bad=len(bad),first=bad[:2],
           metric=sum(v[4][0] for v in rows),tube=sum(v[5]['leaves'] for v in rows),
           elapsed=time.monotonic()-start,sha=hashlib.sha256(data).hexdigest())
    assert not bad
if __name__=='__main__':main()
