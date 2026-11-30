"""Exact matrix certificates, archive record hashes and typed arrays."""
import base64
import gzip
import hashlib
import json
import math
import re
from fractions import Fraction as F

import numpy as np

def canonical(data):
    return (json.dumps(data, sort_keys=True, separators=(",", ":"), allow_nan=False)+"\n").encode()

def sha(data):
    return hashlib.sha256(data).hexdigest()

def check(condition, message):
    if not condition:
        raise ValueError(message)

def packet(record):
    comp=base64.b64decode(record["base64"],validate=True)
    check(sha(comp)==record["gzip_sha256"],"compressed packet digest")
    raw=gzip.decompress(comp)
    check(sha(raw)==record["sha256"] and len(raw)==record["bytes"],"whole raw packet")
    return raw

def records(path,prefix,expected):
    digest=hashlib.sha256()
    pattern=re.compile(rb"^(?:\xef\xbb\xbf)?[0-9T:.\-]+Z (R150_"+prefix+rb"_[A-Z_]+) (.+?)\r?\n?$")
    with path.open("rb") as stream:
        for line in stream:
            digest.update(line)
            match=pattern.match(line)
            if match:
                yield match[1].decode(),match[2]
    check(digest.hexdigest()==expected,"entire original log")

class Rat:
    """An integer array with one common positive denominator."""
    def __init__(self,arr,d=1):
        self.a=np.asarray(arr,dtype=object)
        self.d=int(d)
    @classmethod
    def from_array(cls,values):
        values=np.asarray(values)
        fs=[F(x) for x in values.flat]
        d=math.lcm(*(x.denominator for x in fs))
        return cls(np.array([x.numerator*(d//x.denominator) for x in fs],dtype=object).reshape(values.shape),d)
    def __getitem__(self,key):
        return Rat(self.a[key],self.d)
    def __matmul__(self,B):
        return Rat(self.a@B.a,self.d*B.d)
    def __sub__(self,B):
        d=math.lcm(self.d,B.d)
        return Rat(self.a*(d//self.d)-B.a*(d//B.d),d)
    @property
    def T(self):
        return Rat(self.a.T,self.d)
    def numeric(self):
        return np.array([float(F(x,self.d)) for x in self.a.flat]).reshape(self.a.shape)
    def frob2(self):
        return F(sum(x*x for x in self.a.flat),self.d**2)
    def frobenius_upper(self,b):
        check(self.frob2()<F(b)**2,"Frobenius upper "+str(b))

def identity(value,n):
    f=F(value)
    return Rat(np.eye(n,dtype=int).astype(object)*f.numerator,f.denominator)

def positive(A):
    B=A.numeric()
    U=Rat.from_array(np.linalg.inv(np.linalg.cholesky((B+B.T)/2)))
    G=(U@A@U.T).a
    check(np.array_equal(G,G.T),"exact symmetric congruence")
    for i,row in enumerate(G):
        check(row[i]>sum(abs(x) for j,x in enumerate(row) if i!=j),"strict positive diagonal dominance")

def lower(A,s):
    positive(A.T@A-identity(F(s)**2,A.a.shape[1]))

def upper(A,s):
    positive(identity(F(s)**2,A.a.shape[1])-A.T@A)
