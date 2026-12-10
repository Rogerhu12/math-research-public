"""Use the whole separated transfer, keeping the original common first insertion."""
from fractions import Fraction as Q
from hashlib import sha256
from bisect import bisect_right
import sys
import r634_three_wave_first_return as prior

cuts=prior.qs('3698.237 2307.9112 1726.84297 1519.57977 880.20133 1028.30903 671.85373 503.26027 219.57794 53.20484 18.37138')
u=[18722149,23760579,25420411,24398367,36496909,16188596,20627198,79287126,132839007,166884920,148923600,5045186336]
v=[173995861,215035670,229476599,219888242,328244859,145969627,185886582,688263731,1044359804,1262484155,831837603,18148992317]
def run(arm,roster):
    original=prior.cuts
    assert all(a<=b for a,b in zip(cuts,original))
    try:
        prior.cuts=cuts
        A=prior.form(arm,sep=True)
    finally:
        prior.cuts=original
    h=prior.h
    for i,row in enumerate(A):
        assert all(j==i or a<=0 for j,a in enumerate(row))
        assert sum(a*b for a,b in zip(row,u))-Q('.0205')*u[i]>997000
        assert sum(a*b for a,b in zip(row,v))-10**11*h[i]>94700
    assert sum(x*x for x in v)<(Q('.183')*10**11)**2
    assert sum(x*y for x,y in zip(v,h))<Q('.001776')*10**11
    data=prior.checked(roster,'31e47b09dff888a82ebbb6baa753fc43dec3aa1120e0a750335bab4564cf0c4f')
    l,r=[(3*x-1114)/1693 for x in prior.roots(3)]
    kept=[];added=[];all_removed=[]
    for j in map(int,data.split()):
        if j<24576:
            kept.append(j)
            continue
        i=bisect_right(prior.bands,j)-1
        k=(j*l)//1
        assert (j*r)//1==k
        d=max(0,j*(j*l-k-Q(1,2))+Q('.69447969872'),-j*(j*r-k-Q(1,2))-Q('.70523388664'))
        if d>cuts[i]:
            all_removed.append(j)
            if d<=original[i]:added.append(j)
        else:kept.append(j)
    for t,expect,digest in [
        (kept,33299,'602651933c4f67444e1b918a23851f52f7abde4b1365a000f7eb48e93f65f8e9'),
        (all_removed,4081,'aaf90a275ac04d846372c35a3b76075ead9b00e03e5f4490618d389312e58e42'),
        (added,1361,'48b4dc11d61289e133cdc6a8f9d4a032e93ff9a41dfdbd77a0e3861612ac69b1'),
    ]:
        assert len(t)==expect and sha256(''.join(f'{j}\n' for j in t).encode()).hexdigest()==digest
    print('whole transfer; remaining, new:',len(kept),len(added))

if __name__=='__main__':
    run(*sys.argv[1:])
