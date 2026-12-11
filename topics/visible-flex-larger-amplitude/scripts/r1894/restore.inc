    import urllib.request, zipfile,io
    which,sha=[(16506136311,'7b005aae05b31a8c52f493497ac0f56745ddf0d36e6bae2d7d7d9382e1dd22ce'),(16507200336,'1da6922d2908f596c01141fec93c0de14b90a748c0b2b4e5f9dfe67633f1dd01')][index]
    req=urllib.request.Request("https://api.github.com/repos/Rogerhu12/math-research-public/actions/artifacts/%d/zip"%which,headers={"Authorization":"Bearer "+os.environ["GH_TOKEN"]})
    class RemoveAuth(urllib.request.HTTPRedirectHandler):
        def redirect_request(self,*a,**k):
            r=super().redirect_request(*a,**k)
            if r:r.remove_header("Authorization")
            return r
    with urllib.request.build_opener(RemoveAuth()).open(req,timeout=60) as resp: data=resp.read()
    assert hashlib.sha256(data).hexdigest()==sha
    ar=zipfile.ZipFile(io.BytesIO(data))
    for name in ('coupled-state.npz','coupled-progress.json'):
        assert ar.getinfo(name).file_size<200000
        Path(name).write_bytes(ar.read(name))
    history=json.loads(Path('coupled-progress.json').read_text())['history']
    with np.load('coupled-state.npz',allow_pickle=False) as rec:
        z=rec['controls']
        assert len(history)==rec['paid']==[14,22][index] and np.array_equal(cfg,rec['config']) and d==rec['d']
    before=checks='see paid run 48755610242'
    print('RESTORED',len(history),history[-1],flush=True)
