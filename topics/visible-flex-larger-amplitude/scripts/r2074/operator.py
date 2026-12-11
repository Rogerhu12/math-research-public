"""Write the complete continuation to stdout. Run from the checked-out tree."""
from pathlib import Path
import sys, runpy, io, contextlib
base=Path(__file__).resolve().parent.parent/"r2046/gram.py"
if base.name=="gram.py":
    src=base.read_text()
else:
    out=io.StringIO()
    with contextlib.redirect_stdout(out):runpy.run_path(str(base))
    src=out.getvalue()
a=src.split("\n")
edit=[
    [0,25],
    "    req=urllib.request.Request(\"https://api.github.com/repos/Rogerhu12/math-research-public/actions/runs/48791218851/artifacts\",headers={\"Authorization\":\"Bearer \"+os.environ[\"GH_TOKEN\"]})\n    with urllib.request.urlopen(req,timeout=120) as resp:\n        obj=json.load(resp)\n    item,=[u for u in obj[\"artifacts\"] if u[\"name\"]==\"coupled-complete-cap-twelve-0\"]\n    a=item[\"id\"];s=item[\"digest\"].split(\":\")[-1]\n    print(\"UNIQUE_INPUT\",a,s,flush=True)\n    z=get_file(a,s).read(\"coupled-state.npz\")\n    print(\"INNER\",hashlib.sha256(z).hexdigest(),flush=True)",
    [28,33],
    "        return sum(sum(exact(row[m,k])*j[(a*m-int(k==1))%4] for m in range(20))**2 for k in range(3))\n    assert sq(U[0,0,0],0)>Q(13699,10000)**2\n    assert sq(U[-1,0,0],0)<Q(7050,10000)**2\n    i,dist=max(((i,sq(U[-1,i,0],1)) for i in range(len(U[0])-1)),key=lambda p:p[1])\n    assert dist>Q(17600,10000)**2",
    [38,54],
    "    ids=np.outer(np.arange(n//4+1),np.arange(20))%n",
    [55,73],
    "    coeff=np.empty((13,deg+1,6,3,20))\n    rx,rxx=map(exact,seam)\n    for t in range(13):\n        for m in range(20):",
    [77,116],
    "double eps=.000013;",
    [117,124],
    "    for(int i=0;i<=24;i++){",
    [125,129],
    "    if(lev==6){st.miss++;return;}\n    M x[25],y[25],v[25];double a[25],b[25],u[25];\n    copy_n(z,25,v);copy_n(w,25,u);\n    for(int i=0;i<=24;i++){\n        x[i]=v[0];y[24-i]=v[24-i];a[i]=u[0];b[24-i]=u[24-i];\n        for(int j=0;j<24-i;j++){",
    [135,140],
    "    check(x,a,ref,gap,lev+1,st);if(st.miss==0)check(y,b,ref,gap,lev+1,st);",
    [141,144],
    "    double t[13],r[8],u[25]={},v[15]={};\n    for(int i=0;i<13;i++)t[i]=choose(12,i)*wt[i];\n    for(int i=0;i<n;i++)r[i]=choose(n-1,i)*wr[i];\n    for(int i=0;i<13;i++)for(int j=0;j<13;j++)u[i+j]+=t[i]*t[j];\n    for(int i=0;i<n;i++)for(int j=0;j<n;j++)v[i+j]+=r[i]*r[j];\n    double wc[25];\n    for(int i=0;i<25;i++)wc[i]=u[i]/choose(24,i);\n    auto H=new M[nq][15][25]();\n    Stats st;int units=52;eps=.25e-6*units;\n    for(int k=0;k<nq;k++){\n        for(int i=0;i<13;i++)for(int j=0;j<13;j++){\n            double wt0=t[i]*t[j]/u[i+j];\n            for(int a=0;a<n;a++)for(int b=0;b<n;b++){\n                const double *x=data+((k*13+i)*n+a)*6,*y=data+((k*13+j)*n+b)*6;",
    [158,168],
    "        double gap=50.e-6*(top+1.e-6)*.00043+6.e-9;\n        st.gap=min(st.gap,gap);\n        for(int k=0;k<nq;k++){\n            for(;;){\n                st.miss=0;\n                check(H[k][h],wc,H[k][h][0],gap,0,st);\n                if(!st.miss)break;\n                if(units>=200){st.flip=1;break;}\n                units++;eps=.25e-6*units;\n            }\n            if(st.flip)break;",
    [173,177],
    "    out[0]=st.miss;out[1]=st.nodes;out[2]=st.depth;out[3]=st.rad;out[4]=st.gap;out[5]=st.flip;out[6]=units;",
    [178,192],
    "    f,g=trigs(4096)\n    results=[];count=0\n    for side,(r,pos) in enumerate(((x,U),(y,V))):\n        for j in range(0,len(r)-1):\n            u,w=radial(r,pos,j,side,V,seam)\n            A=np.empty((len(f),13,len(w),2,3))",
    [198,203],
    "                    A[:,:,:,i,k]=(h@u[:,:,1+i,k].reshape(-1,20).T).reshape(len(f),13,len(w))\n            assert np.max(abs(A))<12\n            a=np.empty(7);fn(A,len(f),len(w),wt,w,a)",
    [206,218]
]
sys.stdout.write("\n".join(x if isinstance(x,str) else "\n".join(a[x[0]:x[1]]) for x in edit))
