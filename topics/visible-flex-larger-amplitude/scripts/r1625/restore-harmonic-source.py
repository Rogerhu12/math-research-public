"""Restore the corrected native Hodge source package byte for byte."""
import hashlib,json,pathlib,sys
root=pathlib.Path(__file__).resolve().parent
data=json.loads((root/'marked-harmonic-torus-and-physical-shape.json').read_bytes())
key='quarter_screw_whole_marked_harmonic_gauge.py'
s=data['files'][key];old="j.einsum('hs,sv,jpv->hjp'";new="j.einsum('hs,sv,jpv->hpj'"
assert s.count(old)==1 and new not in s
data['files'][key]=s.replace(old,new)
b=json.dumps(data,ensure_ascii=False,separators=(',',':')).encode()
assert len(b)==10901 and hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()=='f5b2c16f7f210d90ce57e02bf0a861411691f8cc'
if __name__=='__main__':pathlib.Path(sys.argv[1]).write_bytes(b)
