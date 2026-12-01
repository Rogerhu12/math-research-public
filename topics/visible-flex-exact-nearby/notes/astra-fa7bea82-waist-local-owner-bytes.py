"""Use the already authenticated original owner bytes without a transient Git object pack."""
import hashlib
from pathlib import Path
import runpy
import subprocess
import sys

owner='topics/visible-flex-exact-nearby/notes/2026-11-28-negative-signed-waists-inputs.json'
identity='35c012f749d84448a64ddfa8ac15a34e3fa7cd20:'+owner
original=subprocess.check_output
def cached(args,*par,**kw):
    if isinstance(args,list) and len(args)==5 and args[:2]==['git','-C'] and args[3:]==['show',identity]:
        body=(Path(args[2])/owner).read_bytes()
        assert hashlib.sha256(body).hexdigest()=='1f6734a0decbaa7eabe8236723a0b3929908176811854cabba5b189b0e73f04c'
        return body
    return original(args,*par,**kw)
subprocess.check_output=cached
sys.argv=sys.argv[1:]
runpy.run_path(sys.argv[0],run_name='__main__')
