# Exact minimum rank of the fifteen-direction entry box

Reproduce with [the paired action workflow](../../../.github/workflows/exact-nearby-e68-r634-additional-crossed-cap-actions.yml) at orders = 15, then run the Python block below with the JSON member as sole argument. The enlarged calculation uses all 3933 true material cells on each end. It carries the former seven-by-seven box forward verbatim and evaluates all 176 new crossed entries, including the same two physical Poisson pressures, the two volume corrections, and their ordered remainder. In matrix order the south directions are (2,3,4,5,6,7,9,8,10,12,11,14,16,17,19), and the north directions are (2,3,4,6,9,8,5,12,15,18,11,22,14,25,28). The input is `fifteen-physical-entries.json` from run 48574715560, artifact 16420644457, ZIP SHA-256 `0a747b6429a297da48bb3d583939c4f9875479be7f9079bf5e9f9ca01844f039`.

**The entrywise interval family has minimum real rank exactly six.** All its members contain the six-by-six submatrix certified in [the six-wave theorem](R634-six-physical-waves-inside-the-complete-exterior.md), so every member has rank at least six. The two integer arrays below supply one member of rank at most six. The following check reads every decimal endpoint as an exact rational and puts all 225 entries of $UV/10^{12}$ strictly inside their intervals, with a common margin greater than $137/100000$. It preserves the quoted row and column order.

```python
from fractions import Fraction as F
import json
import sys

U = [[7296,21853,25814,-61986,-300759,-609125],[-34779,42699,-4738,189802,864333,-415576],[-183102,66560,-1148,228192,170063,38136],[-700553,-48289,-338279,-602934,117249,31892],[-95620,-562474,652951,-104252,175044,286321],[-300230,-565699,9414,212677,-192569,-346380],[522915,-116986,73653,-687462,151151,-191306],[255060,-391302,-604892,109193,154548,373816],[0,0,0,0,0,0],[0,0,0,0,0,0],[191466,-433292,-295168,62492,-73132,-274767],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0]]
V = [[-206069,452403,5561096,-6168825,-8965616,2241958,9324010,2260710,11929593,3742925,8147381,0,0,0,0],[1710154,-895705,-209259,8621126,-10009822,-5966467,3471933,9487943,-2959079,-1626858,-4135821,0,0,0,0],[1661442,-851836,4048187,-4537281,7325696,-12090344,1708000,4703380,-1960343,5193118,2504041,0,0,0,0],[1212191,-5449054,8326284,-2952505,-5357371,-1566882,-4379253,-4819961,-2996757,-838495,-1927463,0,0,0,0],[2180735,-4733700,-8009674,-5245246,-2820943,-2135125,-159373,-604711,-160613,-267819,5326,0,0,0,0],[-6732851,-2649388,-216854,909894,816621,-2902795,1968373,-1787445,2005415,-3142059,-738396,0,0,0,0]]
with open(sys.argv[1]) as stream:
    data = json.load(stream, parse_float=F)
assert data["physicalOrders"] == [
    [2,3,4,5,6,7,9,8,10,12,11,14,16,17,19],
    [2,3,4,6,9,8,5,12,15,18,11,22,14,25,28],
]
for i in range(15):
    for j in range(15):
        a = F(sum(U[i][k] * V[k][j] for k in range(6)), 10**12)
        assert min(a - data["lo"][i][j], data["hi"][i][j] - a) > F(137, 100000)
```

Consequently every fixed compression to seven or more physical directions on each side has a singular member in this interval family, even when the two subspaces are chosen independently and use linear combinations of all fifteen inputs. The actual physical action shares volume and pressure data across entries. Its rank above six remains to be decided by information on those shared errors.
