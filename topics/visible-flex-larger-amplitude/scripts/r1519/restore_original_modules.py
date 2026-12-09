"""Restore eight literal R1519 files and verify source closure, without science runs."""
import ast,hashlib,json,pathlib,subprocess,sys
src=pathlib.Path(__file__).resolve().parent
out=pathlib.Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
packages=("band_original.json","frame_and_cover_original.json","material_charts_original.json","complete_roof_original.json")
files={}
for name in packages:
    raw=(src/name).read_bytes()
    assert len(raw)<100000
    obj=json.loads(raw)
    for filename,content in obj["files"].items():
        assert "/" not in filename and ".." not in filename
        assert filename not in files
        files[filename]=content
        (out/filename).write_text(content,encoding="utf-8")
for filename,content in files.items():
    path=out/filename
    if filename.endswith(".py"):
        tree=ast.parse(content,filename=filename)
        compile(tree,filename,"exec")
        roots=set()
        for node in ast.walk(tree):
            if isinstance(node,ast.Import):roots.update(a.name.split(".")[0] for a in node.names)
            elif isinstance(node,ast.ImportFrom) and node.module:roots.add(node.module.split(".")[0])
        assert roots<={"numpy","scipy","math","json"}
    elif filename.endswith(".js"):
        subprocess.run(["node","--check",str(path)],check=True,capture_output=True)
        import re
        for imported in re.findall(r"require\(['\"](\.[^'\"]+)['\"]\)",content):
            target=out/imported
            if not target.suffix:target=target.with_suffix(".js")
            assert target.is_file(),(filename,imported)
        subprocess.run(["node","-e","require(process.argv[1])",str(path.resolve())],check=True,capture_output=True)
    raw=path.read_bytes()
    assert raw==content.encode("utf-8")
    print("LITERAL_SOURCE",filename,len(raw),hashlib.sha256(raw).hexdigest())
assert len(files)==8
print("SOURCE_CLOSURE_OK",len(packages),len(files),"SCIENTIFIC_EXECUTIONS",0)
