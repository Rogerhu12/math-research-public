"""Check the literal R1521 module without invoking its scientific producer."""
import hashlib,pathlib,subprocess,sys
src=pathlib.Path(__file__).resolve().parent
out=pathlib.Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
name="three_moment_speed_original.js";raw=(src/name).read_bytes()
assert len(raw)==4987
p=out/name;p.write_bytes(raw)
subprocess.run(["node","--check",str(p)],check=True,capture_output=True)
subprocess.run(["node","-e","const x=require(process.argv[1]);if(typeof x.run!=='function'||typeof x.calc!=='function'||typeof x.table!=='function')process.exit(1);",str(p.resolve())],check=True,capture_output=True)
print("LITERAL_ORIGINAL",name,len(raw),hashlib.sha256(raw).hexdigest())
print("SOURCE_CLOSURE_OK",1,1,"SCIENTIFIC_EXECUTIONS",0)
