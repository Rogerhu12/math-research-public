"""Restore complete R1520 literal modules; do not invoke scientific budgets."""
import hashlib,json,pathlib,re,subprocess,sys
src=pathlib.Path(__file__).resolve().parent
out=pathlib.Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
names=("frame_original.json","independent_volume_original.json","area_preliminary_original.json","area_corrected_original.json")
objects=[json.loads((src/n).read_bytes()) for n in names]
assert objects[2]["files"]==objects[3]["files"]
files={}
for obj in objects:
    for name,content in obj["files"].items():
        assert "/" not in name and ".." not in name
        if name in files:assert files[name]==content
        else:files[name]=content
for name,content in files.items():(out/name).write_text(content,encoding="utf-8")
for name,content in files.items():
    path=out/name
    subprocess.run(["node","--check",str(path)],check=True,capture_output=True)
    for imported in re.findall(r"require\(['\"](\.[^'\"]+)['\"]\)",content):
        target=out/imported
        if not target.suffix:target=target.with_suffix(".js")
        assert target.is_file(),(name,imported)
    subprocess.run(["node","-e","require(process.argv[1])",str(path.resolve())],check=True,capture_output=True)
    raw=path.read_bytes();assert raw==content.encode("utf-8")
    print("LITERAL_SOURCE",name,len(raw),hashlib.sha256(raw).hexdigest())
assert len(files)==4
print("SOURCE_CLOSURE_OK",len(objects),len(files),"SCIENTIFIC_EXECUTIONS",0)
