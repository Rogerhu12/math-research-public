import ast
import gzip
import hashlib
import io
from pathlib import Path
import struct
import sys
import zipfile


def verify_native(path):
    compressed = Path(path).read_bytes()
    digest = '5dae124eef0b3004bfea08334c2f2546ade3edc5cb926c665591e42b842babc4'
    assert len(compressed) == 2738500
    assert hashlib.sha256(compressed).hexdigest() == digest
    with zipfile.ZipFile(io.BytesIO(gzip.decompress(compressed))) as archive:
        data = archive.read('piece_coefficients.npy')
    assert data[:6] == b'\x93NUMPY'
    major = data[6]
    assert major in (1, 2, 3)
    width = 2 if major == 1 else 4
    count = int.from_bytes(data[8:8+width], 'little')
    start = 8+width
    header = ast.literal_eval(data[start:start+count].decode('utf-8'))
    shape, indices = header['shape'], (3, 0, 33)
    assert len(shape) == len(indices) == 3
    assert all(0 <= i < size for i, size in zip(indices, shape))
    if header['fortran_order']:
        offset, stride = 0, 1
        for i, size in zip(indices, shape):
            offset += i*stride
            stride *= size
    else:
        offset = 0
        for i, size in zip(indices, shape):
            offset = offset*size+i
    descr = header['descr']
    assert descr in ('<f8', '>f8', '=f8')
    value = struct.unpack_from(descr[0]+'d', data, start+count+8*offset)[0]
    assert value.as_integer_ratio() == (2864496691872449, 2251799813685248)
    print('verified_compressed_source', digest, 'bytes', len(compressed))


if len(sys.argv) == 2:
    verify_native(sys.argv[1])
elif len(sys.argv) != 1:
    raise SystemExit('Usage: R384-first-physical-moment.py [original.npz.gz]')


from fractions import Fraction as F
from math import factorial


def q(text):
    return F(str(text))


def sin_lo(x):
    return x - x**3/6 + x**5/120 - x**7/5040


def exp_hi(x):
    return sum(x**i / factorial(i) for i in range(5)) + (x**5/factorial(5))/(1-x/6)


pilo, pihi = F(333,106), F(355,113)
k, A, B = q('.22'), q('2.01'), q('2.242')
mlo, mhi = q('.99'), q('1.011')
assert k*q('.0899')/q('1.107') > q('.0175')
assert q('2.05414')/q('1.06868') + q('.0175')/k < A
alpha=F(6890507429876859,9007199254740992)
first=alpha*F(2864496691872449,2251799813685248)
assert (first-q('.067'))/(q('1.107')*mhi) > q('.804')
assert (first+q('.067'))/(q('1.06868')*mlo) < q('1.01')
assert 4*q('.0176')/(pilo*k*mlo) < q('.104')
assert B**2*(1-k**2*A**2)>A**2
G=k*k*B*B/2
assert mhi*exp_hi(G)<q('1.143')
assert pihi/16*G < q('.024')
assert mlo*pilo/2 > q('1.54')
assert sin_lo((pilo/4)/q('1.143')) > q('.633')
assert (k*B)**2 < q('.25') and 1+(k*B)**2 < q('1.116')**2
assert pihi*q('.116')/16 < q('.023')
y=F(1,4)
assert y/6+y*y/30+y**3/10<q('.046')
delta=2*pihi-4*q('1.54')
assert 1-delta*delta/2 > q('.992') and delta<q('.124')
W=q('.804')*q('.992')-q('.104')*q('.124')-8*q('.024')
S=q('.104')+q('1.01')*q('.124')+8*q('.024')
assert W>q('.592') and S<q('.422')
weighted=W-8*q('.023')-2*q('.046')
assert weighted>q('.316')
dominant=4*k*q('.633')*mlo*weighted/q('1.116')
error=k*(S+8*q('.023'))
assert dominant>q('.156') and error<q('.134')
print('root amplitude',float(first),'density upper',float(B))
print('density coefficient lower',float(W),'sine upper',float(S))
print('signed contribution > 0.156, other < 0.134, two endpoint signs have margin > 0.022')
