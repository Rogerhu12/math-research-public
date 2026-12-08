"""Replace the old 47-mode strong quadratic center by all first-jet moments.

Only completed immutable artifacts are consumed. The increment is also saved
as a separate reference RHS, so already solved old source columns can be reused.
"""
import argparse,json,shutil
from pathlib import Path
import numpy as np
from r607_signed_residual_rhs import sha,one,checked,narrow,QBODY,MESH

ORIGINAL="38dd4885a46d6a8d547f4fb240cc01092b9f7625688121713451aff16b4278f4"
MANIFEST=[["4ae9700e3dd6171c1d714de80d5838fe39ac17f3f07aef0fe0662cc5e092e0d3","ec9ecb355348ccf6a0cbd411579f9fd96a2d3b77cd18ac6cf5660c5c5711790c"],["352529dd6c20ea94ef7b60c355d03ffb2b7c5b571e9f60491f6690a18aa8f7b4","74d581c3327c368f78606f4ca106c1956663b87dae600e93e62246ebe7070f97"],["163a154631067d42d5578947d9c0ee22a14229be9017fed51fb3cc96d223f97c","cf6bc2875f23a2f5d9909263ceeae17ff6ff3959f5b84d4d827710a3ef661664"],["87a88eae5a9b6a6686731df50b5f6d76bf2990cd9ec86c6e1f60d7136c221772","83f6ba5cf6c3b7662e23bec81bff435320428e62f0ad4760e348f5378c8b64cc"],["2a70b6c245c8f23440f0852c23bdf575d1015d50a2cec07bab68974bbad73cf9","b904d334a7f0caa36e2c519f6135c31f7cc6e90e508c69715e67fb2360ab4924"],["da8502e3b6abdfe7bdb76ce4393c2611d7f171d7b9c9a9b32535356380b204a7","9fb646a8b3321bd3853ea9c24caae7f5ad327bfb7400cc3725cf93970ccbb96f"],["8f6a6306fe2ab9596bb8303e42041382ddd92687314a38eef9182f52ff116ff6","001c7ad850f13fc59b1dfb89f5368a9304c0d020a05dbf5dfccc33795486c1f7"],["608d7829f93e73acc091116908743f0f77b3b85da67673727cd07814778d883a","901eec6bed12d5590f8d301edd623f8d6f056aec22488d20543b963222043902"],["e91588ce181145c6166bbf7e630f5f56bac8046060d99fa33c7aa64a7c93482a","312034c9f6e226f988a9fef987d1e13b5198fffd21dc4d0b546a46a4d67547a8"],["3079ad9dd6498bdac21ead5b675cfaa8f0788028456312995c95ac2eebed6889","71faddb2ba3c4c5188aa76a0945b8982f987cc69866ff144167b963ab5552616"],["28e13aa849bb0aec1f6da025f98771419ebd06df691813c92a1955caa1b8b858","f5296fbc5d53c1a187348a8e8126c33ea913e52f440d9d34d5d1b793ee1a59cc"],["d01c65b3490a00a1e9d3c1f6395f18356ed1feb0a6cdab3db4fa1160de5411a4","2a3a68fb53e1e3bc020e447ca8b33357fbe69aab663f9a6ba1e367ce21ab50e8"],["8a120456898c23508ab3df8b3e1ff00fd61ff66225e15887f7253e483837831f","a8d76554d74e732fe515b573f81eff4cd2d46f222f72578821888169fc32a138"],["8551f23a1207e60d5257867aaebeddcdbddbe8677aa042314ea2b0f1e3f6be5a","737f420492a30b835ab410572d6c1a4a7cbcfeb09a0f3ea1b11c4cc5b5daa1ee"],["6540b70caa48c23876ccd04bd3e72b973b6ab6f8414595e4cfc3243e02f3f56b","e1914c91c7d574065a1fc88b481f49dcdc725a11ab618c2074c813828b9df36a"],["349ea7d87ca1a7573027348eb320ee9337776ea3bcfbd6e62fb6cb479a05c5ce","19ba841f571ea1e0b1f81af616095e70c43482583a8df5dc8a2f2a87dcb59477"],["bc1418a8455551e7c98b81ef7a7f22a0a16e71fc6876a930beddf9ea4a2bbc5d","e0ef9ebde17c26b71fc201ebd4a081ed13a012ec2523ccc69033cf69c98b2665"],["d0e3a1e2a724f7cadaf44593957bfdf00ae7f632b2c4e016e289b032bfa787ac","20079d122d3f7bd2750bc6b5259389146b6e10c515ad4ec304526c5ba26834ac"],["8c8f65ba7d37ff209f2013058344bf15982b0038bcf13409bd9aa72c7cbdd39b","1dcec6b2ea217e056efd8aa2d1c00809e99ae85402cef8e2cf6fbba568f358b3"],["d660093ba550aea5a9b5e60776b80b45a3ef963c3a3241777208e8c8203bf420","e8778bbfec5a11b3aa3995bfada74b7c6f0b4b341cda901f0aab9e5827b425c2"],["2a1914a6d98d505dea3729d59088fc8fc0522aba3b5ab05bb5cd54d829052ca2","9b5902bbc06e350ca4155e6221d2fdd3df93af4c4cd4a0fa2e48241a0ac9af93"],["002eaa1b7b4d8739c07ae68004544725927b91266fe35622d21e5659b32132e1","356ebf4b989b94ce8fa7f3be7f3c035183e34d9285358709e00ae986ab43b1db"],["012a29d772e37015327607048b72d90fd756dfa96afc735d86c9ea12db89fba6","21bd6fb323179a9f806c190e82061c6882d42008607f246592715e24d4fa3e42"],["17e6d8755d495082dcb83887a219b5bb3c28b61db1cb275cf177ebcbaffef06d","f44e33127d21473cd1bc393d2bb8347d6691d329442326ae7f68fe1a9eaeb3f5"],["c1cbae8714175278aaae09932b150298f5c807dba13c97408745175d1ce92469","603c1f5d5105863da0f11f6293b6c1e84d374c28e17814f8900fe12f88720bae"],["98dec29762899faf13364438314edadaad57f89393d9f923fb2b38b4969e9a38","d28ba1b34c42b6a3354cdfcbbcb6a116210497b0ca437d5ebe6d5cd06f9c8be3"],["3d4dd12940a0230442109d2b489e1a301085e4255da67ceb3b78a009fc653e81","d4994d4038432ee26e9b8bf118a63f2c2708e58afcd628f982836728aa5ead16"],["10bf2bfb99033e2c68bd0e5460a2769f6b4f31b4983bbc8af1b78f9106311845","99f329b1845c44e5998e3af546f22bafded0cac568320510cefcde4acfeae3ec"],["e6ef5a669eca24278204b04acfbdc6c9aef76d0a0d9759c1c60fd8aa29130b22","5818ba62a996a16dd116f8a7011be16f9f6dc0e6614ccb67a37f5e7eb197f643"],["76f2f37185a5cfad8f860ce86c339c0c36a71c234e9ef445ac97da45d0078eda","8e8d90b7cc79afe5629fc2ace437ccadc5179fcca651f39454dee79d395c9a7a"],["772dae1bb2bea7caddab0baec5e45f536063b8dec0d05f3f3294b5cf0c7f133e","b54d9d8b8b24b5a4dfcadb9598f114a00e12ad5eb3e289197557374612ca4987"],["5dcda7b2eb025569de0c9cb3b9d654a6f09c2a319d0edd1fc55233612ae2a290","93f6f8733e618d2db9342ff7b570204904ee2bd794ccd31cab3bf3c48c340987"]]
TARGET=1.715474e-7
UP=1.00000001

def mapped(root):
    result={}
    for p in root.rglob("summary.json"):
        info=json.loads(p.read_text())
        if "part" not in info or info.get("gaussOrder")!=31:continue
        part=int(info["part"])
        if part in result:raise ValueError("repeated new Cartan block")
        result[part]=(p.parent,info)
    if sorted(result)!=list(range(32)):raise ValueError("incomplete new Cartan partition")
    return result

def load(d,name,want):
    p=checked(d,name,want)
    return np.load(p,mmap_mode="r",allow_pickle=False)

def run(root,out):
    old=one(root/"old","summary.json").parent
    rec=json.loads((old/"summary.json").read_text())
    if rec["restrictedSpanHex"]!=float(TARGET).hex() or rec["bernsteinDegree"]!=4:
        raise ValueError("different original parameter interval")
    if rec["files"]["body.npy"]!=ORIGINAL or rec["files"]["nodes.npy"]!=MESH:
        raise ValueError("different original residual")
    oldbody=load(old,"body.npy",ORIGINAL)
    oldfee=load(old,"coefficient-radius.npy",rec["files"]["coefficient-radius.npy"])
    nodes=load(old,"nodes.npy",MESH)
    qold=load(root/"oldq","signed-low-quadratic-body.npy",QBODY)
    qr=json.loads(one(root/"oldq","full-wave-source.json").read_text())
    if qr["bodySha"]!=QBODY or qold.shape!=(4119,7,47,5):
        raise ValueError("different old quadratic center")
    if oldbody.shape!=(4119,7,355,5) or oldfee.shape!=oldbody.shape:
        raise ValueError("incomplete original source")
    full=out/"full";inc=out/"increment"
    full.mkdir(parents=True,exist_ok=True);inc.mkdir(parents=True,exist_ok=True)
    shape=oldbody.shape
    body=np.lib.format.open_memmap(full/"body.npy","w+","<f8",shape)
    delta=np.lib.format.open_memmap(inc/"body.npy","w+","<f8",shape)
    fee=np.lib.format.open_memmap(full/"coefficient-radius.npy","w+","<f8",shape)
    dfee=np.lib.format.open_memmap(inc/"coefficient-radius.npy","w+","<f8",shape)
    model=np.zeros((4119,3,5));high=np.zeros_like(model)
    cut=np.zeros((2,355,5));cutfee=np.zeros_like(cut);cutHigh=np.zeros((2,5))
    peak=np.zeros(5);dpeak=np.zeros(5);diagnostic=np.zeros(5);ddiag=np.zeros(5)
    j=np.arange(355);mass=np.where(j,.5,1.);omega=1+9*j*j;h=np.diff(nodes)
    refs=[];polar=None
    for part,(d,r) in sorted(mapped(root/"weak").items()):
        a,b=4119*part//32,4119*(part+1)//32
        if (r["first"],r["end"])!=(a,b) or r["spanHex"]!=float(TARGET).hex():
            raise ValueError("different exact radial or parameter domain")
        if r["polynomialDegrees"]!=[45,48,54] or r["angularGrid"]!=1024:
            raise ValueError("different certified moment calculation")
        bh,zh=MANIFEST[part]
        if r["files"]["body.npy"]!=bh or r["files"]["bounds.npz"]!=zh:
            raise ValueError("different immutable Cartan block")
        for name,want in r["files"].items():
            if sha(d/name)!=want:raise ValueError(("changed Cartan data",part,name))
        q=np.load(d/"body.npy",mmap_mode="r")
        e=np.load(d/"rounding.npy",mmap_mode="r")
        if q.shape!=(b-a,7,355,5) or e.shape!=q.shape or np.min(e)<0:
            raise ValueError("changed moment axes")
        with np.load(d/"bounds.npz") as z:
            if not np.array_equal(z["nodes"],nodes[a:b+1]):raise ValueError("different physical clock")
            model[a:b]=z["model2"];high[a:b]=z["high2"];cutHigh+=z["highCutL2"]*UP
            if polar is not None and not np.array_equal(polar,z["oldCompletePolarRemainder"]):
                raise ValueError("different original complete polar remainder")
            polar=z["oldCompletePolarRemainder"].copy()
        qc=np.load(d/"cut.npy");ce=np.load(d/"cut-radius.npy")
        if qc.shape!=cut.shape or ce.shape!=cut.shape or np.min(ce)<0:
            raise ValueError("changed genuine-cut axes")
        if part not in (0,31) and (np.any(qc) or np.any(ce)):
            raise ValueError("artificial internal boundary")
        cut+=qc
        cutfee+=ce+1e-12*abs(qc)+1e-140
        for l in range(a,b,32):
            k=min(l+32,b);reg=slice(l,k);loc=slice(l-a,k-a)
            oldq=narrow(qold[reg])
            dd=np.array(q[loc],copy=True);dd[:,:,:47]-=oldq
            er=np.array(e[loc],copy=True)
            er[:,:,:47]+=1e-12*narrow(abs(qold[reg]))
            er+=1e-12*(abs(q[loc])+abs(dd))+1e-140
            z=np.asarray(oldbody[reg])+dd
            zr=np.asarray(oldfee[reg])+er+1e-12*(abs(oldbody[reg])+abs(dd)+abs(z))+1e-140
            delta[reg]=dd;body[reg]=z;dfee[reg]=er*UP;fee[reg]=zr*UP
            wt=np.stack([mass*omega*h[l:k,None]/56]*2+
               [4*mass/(h[l:k,None]*(2*n-1)) for n in range(2,7)],axis=1)
            diagnostic+=np.sum((zr*UP)**2/wt[:,:,:,None],axis=(0,1,2))
            ddiag+=np.sum((er*UP)**2/wt[:,:,:,None],axis=(0,1,2))
            peak=np.maximum(peak,np.max(abs(z),axis=(0,1,2)))
            dpeak=np.maximum(dpeak,np.max(abs(dd),axis=(0,1,2)))
        refs.append(dict(part=part,first=a,end=b,files=r["files"]))
    for a in (body,delta,fee,dfee):
        a.flush()
        if not np.isfinite(a).all():raise ArithmeticError("nonfinite assembly")
    if not np.isfinite(model).all() or not np.isfinite(high).all() or np.min(model)<0 or np.min(high)<0:
        raise ArithmeticError("invalid complete quadratic errors")
    for folder in (full,inc):
        np.save(folder/"cut.npy",cut,allow_pickle=False)
        np.save(folder/"cut-radius.npy",cutfee*UP,allow_pickle=False)
        shutil.copyfile(old/"nodes.npy",folder/"nodes.npy")
    shutil.copyfile(old/"ports.npy",full/"ports.npy")
    shutil.copyfile(old/"port-radius.npy",full/"port-radius.npy")
    np.save(inc/"ports.npy",np.zeros((2,5)),allow_pickle=False)
    np.save(inc/"port-radius.npy",np.zeros((2,5)),allow_pickle=False)
    np.savez_compressed(full/"quadratic-bounds.npz",nodes=nodes,model2=model*UP,
        high2=high*UP,highCutL2=cutHigh*UP,oldCompletePolarRemainder=polar)
    base=dict(direction=["normal"]*5,scale=float(2.**-60),bernsteinDegree=4,
        restrictedSpanHex=float(TARGET).hex(),mesh=MESH,
        sign="positive reference inverse; subtract the eventual response",
        equation="A_reference u+B_reference parameter = center; Cg^T u = ports",
        polarConvention="new weak P_ann cut bracket; old reference cap covector remains included only once",
        quadraticModelSlots=np.sqrt(model.sum(axis=0)*UP).tolist(),
        quadraticHighAngularSlots=np.sqrt(high.sum(axis=0)*UP).tolist(),
        quadraticHighCut=cutHigh.tolist(),completePolarUpper=polar.tolist(),
        continuousQuadraticDerivativeDual=float(qr["zeroMeridional"]*UP),
        cubicOnOldSelectedCellsL2=rec["cubicL2"],inputs=refs,
        unresolved=["actual-reference change on the old response","linear force model and continuous radial load",
          "cubic and higher terms outside the old determinant selection",
          "quadratic mixed terms with the old response","C2 sleeve and exact polar-lift restoration",
          "full nonlinear, high-frequency and uniform iteration obligations"])
    names=("body.npy","coefficient-radius.npy","cut.npy","cut-radius.npy","ports.npy","port-radius.npy","nodes.npy")
    for folder,kind,sz,diag in ((full,"updated full signed residual",peak,diagnostic),
                               (inc,"only new weak-minus-old-strong quadratic center",dpeak,ddiag)):
        info=dict(base,status=kind,largestBodyCoefficient=sz.tolist(),
            coefficientRadiusDiagnostic=(np.sqrt(diag)*UP).tolist(),
            files={n:sha(folder/n) for n in names})
        if folder==full:info["files"]["quadratic-bounds.npz"]=sha(folder/"quadratic-bounds.npz")
        (folder/"summary.json").write_text(json.dumps(info,separators=(",",":"))+"\n")
        print("SIGNED_FIRST_JET_ASSEMBLY",json.dumps(info,separators=(",",":")),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("root",type=Path);p.add_argument("out",type=Path)
    a=p.parse_args();run(a.root,a.out)
