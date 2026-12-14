# R3504. A variable physical splice at knot 32

Start with R3456. Before scaling add $u^2vA$ on interval 31 and $(1-u)A$ on 32. Here $u$ is the local parameter. Use the seven-row vector $A$ of [49193008160](https://github.com/Rogerhu12/math-research-public/actions/runs/49193008160), already attenuated. Through $x_9$ the R3220 bounds on layer $-1$ are $3.024260,.300,82$ in R3420's order. They suffice together with the R3396 corner bounds. The old addition on 31 uses total corner weight $1-u$ since all its position corrections vanish at 32, and $0\le u^2v\le u$. Thus reach and endpoint witnesses persist.

Write $q$ for the squared-scale increment and use numerators over $2^{55}$. Outside 9–31 take `full.qnum` of [49196144394](https://github.com/Rogerhu12/math-research-public/actions/runs/49196144394), except at 32. On 32 use the first run's signed bounds $(.995146,1.011233)$ through $x_9$, keeping crossing strips for unchanged portions. The second run repeats R3456 at 212 conflicts. Its bound is $1.015885177$ ppb before replacing the knot-32 numerator.

On 31 use $u_j=(1-\cos(j\pi/64))/2$. In `splice.json` of [49198166844](https://github.com/Rogerhu12/math-research-public/actions/runs/49198166844) take the second and third entries of each node as $64v_j$ and the numerator. Interpolate $v,q$ affinely in $u$. This gives $v_0=0,v_{64}=1$. The file combines the R3456 prices at $v=0$ with the first run at $v=1$ on 43 strips. Recheck 58 active strips at zero and on the support also at $1/4$, using R3456's 32-cell comparison. On each refined brick separate the two halves of the time samples, including the midpoint in both, with the same derivative allowance. For mixing at fraction $z$ add $.00000673z(1-z)$ to contraction by $82^2/10^9$. Each node is charged against both incident cells.

Before the final node the largest charge is below $1.01743726$. Across knot 32 the magnitudes by sign are bounded by $(1.013678758,1.021199655)$. Set its common numerator to $-135500$, giving less than $1.017441$. Interpolating the node choices within a cell costs below $.000002$ by the same variance rule and R3368's scale cross term. Keep R3456 on 9–30 with the new first numerator on 31. Its ramp proof still works with $1.017444$ since the margin after $.970001+.0125$ exceeds $.034$.

Thus $E<1.01745$ ppb on the whole motion. R3456 itself has $E>1.0186861$ by the last run at strip 140, $j=40$, radial node 23, sector 13, angular node 7. Apply the R3456 node test before scaling with expansion threshold $(1.019-10^9q)/(1+q)$ using the old numerator $-260264$. The extra reference error allowance is $.04\,\mathrm{errG}$. Interpolating from R3456 as there costs less than $.000007s(1-s)$ beyond the chord by the differential bound 82. Hence the actual maximum falls by more than $.00122s$ for every $0<s\le1$.

SHA-256 in order for the vector, geometry, right and left tables, exterior and splice

* `3602335a5300058cc0731a6f0d9373864a94fde3ce1892d19a3b6b721b8abcfb`
* `a71831a610200831a0bedac7eb63aa9de9338b06946bc90d0ed4915fd7fd3fd8`
* `877038e791a107ba3394d5a46e074137c05dda634ff7a84d5e369912fe6406a9`
* `c0c836c1a52301a204746bce78d5ce693fe0ccf3dadc4c877d724a0cbf9c9dcb`
* `f39dcd72f3d272a279c96e05472fae9b09109d7be659a41d486a61223cd4ce3c`
* `690b227321f65193404e3e05203b1edde7ea87b2520b7b7775a05204be788275`
