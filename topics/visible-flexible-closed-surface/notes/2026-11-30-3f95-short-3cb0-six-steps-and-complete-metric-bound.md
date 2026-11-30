# Six physical updates from 9085 and the complete 3cb0 metric enclosure

Actions run 46341709794, job 141594667036, used trigger `c168bc5acc066c0b18f2962975a71a6850662b02` and scientific source `0bbb386e1531a504fc3a3d0c4a7b2da61d02c514`. It reproduced the complete fixed target `37adc59c61a222d9572860cd533021652ee3b4351ba036b1138be3ea77ef969b`, exact 181-angle reference `335e5471fc85ec131577f65f160d9dc1cde6163606515ba6fd4b7cc83e9b61d1`, and parent `9085d7e73c3d4498965d35737fc2024789a40c23f217941d4a276a2a867598f5` with coefficient `cefb5e8ae0b7fbda67df131f05f658e6148228a3219f59cfc054ca8611caf56a`. The actual parent point in this job gave $0.0006958546931745083$. The same parent also has a previously certified lower bound $0.00069687220447$.

The six subsequent accepted physical archives used final factor one. The six original independent grid maxima, taking the worst grid for each archived field, went from $0.0007001982729798624$ at 9085 to $0.0006942045568$, $0.0006919303366$, $0.0006901895128$, $0.0006893201589$, $0.0006874829937$, and $0.000686688341113052$. The search used an additional staggered grid. On the final archive the six independent geometry checks gave maximum curvature $8.559023912$ and minimum support greater than $0.14896652$.

The final field is `3cb0f7ee942db69e29468c0e483865adbc06f182f877ca94915b572260e9f982`, with coefficient `4899a44d59a3cb833601a2462c60220d2f2ab1f2a911acc62c0c2d98f61917c4`. Its complete physical interval packet has SHA-256 `e7ba78ba270dd485c687666c37b337a311241662a856ac19650b40bf9f2325a4`. The entire six-step physical chain hashes to `a40b247cecc3996edc45004fa891e8974aab1a96a0e730e8c7eb40d17067fdaa`. The direct parent comparison threshold was $g_*=0.0006958538181343053$.

| Radial and angular cells | Candidate radial rows | Rows passing both tests | Remaining joint test | Remaining geometry |
| --- | ---: | ---: | ---: | ---: |
| $320\times512$ | 320 | 0 | 320 | 162 |
| $640\times1024$ | 640 | 3 | 637 | 223 |
| $1280\times2048$ | 1,274 | 284 | 990 | 236 |
| $2560\times4096$ | 1,980 | 867 | 1,113 | 245 |
| $5120\times8192$ | 2,226 | 677 | 1,549 | 124 |
| $10240\times16384$ | 3,098 | 993 | 2,105 | 133 |

On every earlier accepted row the same directed consumer checked the full true metric error below $g_*$. Each unresolved parent produced its two children without gaps. The last complete level enclosed every angular cell in all 3,098 remaining rows, including those failing other tests. Its maximum metric upper endpoint was $0.0007293147397544208$. Taking the larger of this bound and $g_*$ therefore gives a whole-bridge relative Gram bound strictly below $0.000729314740$. The complementary patches of the original closed parametrization retain their previously proved smaller metric bounds, including R358. The finite computations also prove immersion from the positive metric lower bound. Six completed levels evaluated 80,531,456 angular cells, counting parents as well as children.

The job's 350-minute limit cancelled the seventh-level process at 08:24:42 UTC. The last completed partition still had 133 geometry rows to certify. The full-domain metric upper endpoint exceeds the direct parent point lower bound, so this computation did not certify strict decrease from 9085 or a complete normal tube for 3cb0. The independent bbf9 calculation on the same 37adc target has its own field, parent and geometric calculation.
