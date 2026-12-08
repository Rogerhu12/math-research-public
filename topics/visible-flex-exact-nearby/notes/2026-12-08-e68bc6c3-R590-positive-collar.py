"""Complete projected 47-mode acceleration and positive rates at the R590 lock."""
import hashlib
import json
from pathlib import Path
import sys

notes = Path(__file__).resolve().parent
src = notes / 'r508_physical_material_integral' / 'nonlinear_positive_collar.py'
raw = src.read_bytes()
if hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest() != '7c4d6ab17794da2e0e42dd1656203ed718a730e3':
    raise ValueError('reference collar kernel changed')
code = raw.decode()
def change(before, after, count=1):
    global code
    if code.count(before) != count:
        raise ValueError(before)
    code = code.replace(before, after)
change('qv,qp,qpp,q3=2.85e-12,3.54e-11,3.07e-9,.000141',
       'qv,qp,qpp,q3=0.,0.,0.,0.')
change('9*qv','138*qv',2)
change('9*qp','138*qp',4)
change('81*qv','19044*qv',3)
change('81*qp','19044*qp',2)
change('9*zpa','138*zpa')
change('9*(zpp+qpp)','138*(zpp+qpp)',2)
change('9*(zaa+19044*qv)','138*(zaa+19044*qv)')
change('9*(zpa+138*qp)','138*(zpa+138*qp)')
change('math.sqrt(7.)','math.sqrt(93.)')
change('2.136e-9*ext','8.699e-12*ext')
change('zs=[[1.338835e-8,1.314385e-7,2.146525e-8,4.693967e-6,7.897903e-7,1.656483e-7],\n        [1.338835e-8,9.276409e-8,1.364750e-8,1.587656e-6,3.571917e-7,8.672370e-8]]',
       'zs=[[3.672288e-10,1.216776e-8,2.150871e-9,3.833449e-6,9.742321e-7,2.127839e-7],\n        [3.673e-10,6.411e-9,1.368e-9,6.549e-7,3.269e-7,8.733e-8]]')
# The original metric covers eta up to 1.335e-10, south/north root displacements 3e-11/5e-10.
# Retain those enclosures; the full R590 negative shell is identically zero on these positive sets.
code=code.replace('for side,rows in enumerate(metric):','for side,rows in enumerate(metric):\n        if side!=int(sys.argv[5]): continue')
sys.path.insert(0,str(src.parent))
pieces = Path(sys.argv[1])
for name,expected in [('jets.bin','55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5'),('meta.json','ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b')]:
    if hashlib.sha256((pieces/name).read_bytes()).hexdigest()!=expected: raise ValueError(name)
exec(compile(code,str(src),'exec'),{'__name__':'__main__','__file__':str(src)})
print('P46_POSITIVE_COLLAR',Path(sys.argv[3]).read_text().strip().replace('\n',''))
