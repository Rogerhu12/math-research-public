# R3984. Replacing high transfer bounds outside the nine selected arcs

Take R3732 at $s=1$. On all 53 full pieces excluding $19,20,33,34,36,37,38,42,61$ the price in ppb is below $.424271$. This concerns the moving pieces. The two frozen transitions are unchanged.

Use [49275254561](https://github.com/Rogerhu12/math-research-public/actions/runs/49275254561) with R3976's whole.json. On these 53 pieces keep every pressure strip whose recorded full cost is at most $.412$. Keep the shoulder outside the pressure support by the same report, with cost below $.069$, and the disks by R3972, with cost below $.128$.

Distribute the remaining strips in groups by piece as in LOADS. Repeat R3740 **only on these strips**, verifying both old radial endpoints. Use R3692 on the affine pieces, now taking both pressure squares without dropping signs and degree 11 in time. On the cubic pieces use R3684's stencil with the same change. The R3740 arithmetic applies to both. In the affine case the two pressure weights have absolute sum one and the time degree of the retained price is at most $8+1$. In the cubic case the weights are the same as for 20 and 38. The maximum reported discarded mass is below $5.05\cdot10^{-12}$.

For a strip with R3976 background bound $\mu$, keep the R3740 sum-of-norms test if it suffices, and also test its 49 phases whenever the sum bound would give transfer above $\max(0,.405-\mu)$. For either choice take the largest transfer over all cells including all time sections and add $10^{-7}$. Add $\mu$ and divide by $1-2.2\cdot10^{-9}$. The smaller of this and the original price is valid. The UPDATED_EXTERIOR readings over these groups give bounds $.402131,.402326,.395510,.415842,.419893,.424271$ respectively. In the sixth group piece 26 strip zero uses background below $.060752$. No change of surface enters the comparison.

SHA-256

    a1d6322f80a6c9a0677f5b602a1fe9a06f895b07abeeb8ff0459d08c0976dcf4
    70f680d5a603f1dc8dbd58e871560031e6ab9913197171194d29f1963ae72745
    3886fe6c4cb2e0b4f694f8afbb4e2707aea91b543c921f3ee598b50b3de466cb
    8201c2084763d8892dbc1a180bfbd7664adbdd8231e030f0a8fedcdcfe391ac4
    91542aefe01a2ef826f946081d8d9fadb9b543ff34f2f4a2e696ab294a4105a7
    65f0db393b16eae2c550cd29d866317b6a448e3ad9a9c4a58eb0fb82164f3169
