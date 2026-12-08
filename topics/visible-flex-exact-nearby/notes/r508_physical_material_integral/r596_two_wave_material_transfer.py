"""Material transfer of the two full adjoints with the measured local test energies."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def run(root, posterior):
    def is_wave(p):
        if not p.is_file() or p.stat().st_size != 8+4119*12*8:
            return False
        with p.open('rb') as f:
            return f.read(8)==b'MEREN001'
    tape=next(p for p in root.rglob('*') if is_wave(p))
    if digest(tape) != '68ea1b5d3d0b2afe0563ef2177f71d1d58f509f12a0ddc684b0fde71d3b6d868':
        raise ValueError('different full wave envelope')
    if digest(posterior) != 'fcca04d56dea6bef5cc1e339709f36c147fc336091e7616230bdd19dbf64b0ff':
        raise ValueError('different actual matched material rows')
    rows = np.array([json.loads(line) for line in posterior.read_text().splitlines()])
    rows=rows[np.argsort(rows[:,0],kind='stable')]
    data = np.frombuffer(tape.read_bytes(), '<f8', offset=8).reshape(4119,12)
    if not (np.all(data[:-1,1]==data[1:,0]) and rows.shape == (582,8)
            and np.all(rows[:,2:]>=0) and np.all(data[:,2:]>=0)
            and np.all(np.maximum.accumulate(rows[:-1,1]) >= rows[1:,0]) and np.all(rows[:,0]<rows[:,1])
            and rows[0,0] <= data[0,0] and np.max(rows[:,1]) >= data[-1,1]):
        raise ValueError('invalid complete temporal cover')
    field2=np.zeros((3,2))
    eta=np.zeros(2)
    bound=np.array([[0.,0.] for _ in range(4119)])
    uc=1+2e-10
    for k, (l,r,t1,t3,a1,a3,v1,v3,*bankr) in enumerate(data):
        idx=(rows[:,0] < r)&(rows[:,1]>l)
        d,m,g,v,flux,value = np.max(rows[idx,2:],axis=0)*uc
        T,A,V=np.array([t1,t3]),np.array([a1,a3]),np.array([v1,v3])
        total = np.stack((d*T+m*A,m*T+g*A,v*V))*uc
        # The flux price covers both possible first derivatives.
        eta += np.sqrt(r-l)*(flux*(T+A)+value*V)*uc
        field2 += total**2*uc
        bound[k] = np.sum(total**2,axis=0)*uc
    print('MERIDIAN_TRANSFER_ON_BOTH_FULL_WAVES',json.dumps(dict(
        component=(np.sqrt(field2)*uc).tolist(),
        field=(np.sqrt(field2.sum(axis=0))*uc).tolist(), eta=(eta*uc).tolist(),
        peaks=np.argmax(bound,axis=0).tolist(),material=digest(posterior),test=digest(tape))))
if __name__=='__main__':
    run(Path(sys.argv[1]),Path(sys.argv[2]))
