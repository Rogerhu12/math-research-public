# The intermediate locked orders and the first row normalization

Use the physical $b$ from R515 through its entire enclosing interval $[.69717177049,.70254181488]$ and $\alpha=(-1114+3\sqrt3)/1693$. The entry after both exterior halfweights for the scalar reference diagonal is $d_j=j|1+e^{2\pi i(j\alpha+b/j)}|$. For each threshold the table counts a finite set outside which $d_j$ is strictly larger than that threshold for every allowed $b$. The first seven modes already have the separate R517 angular treatment.

| Orders $8$ through | $d_j\le2$ | $d_j\le8$ | $d_j\le32$ | $d_j\le128$ | $d_j\le512$ |
|---:|---:|---:|---:|---:|---:|
| 11700 | 3 | 17 | 76 | 274 | 891 |
| 65536 | 4 | 24 | 93 | 343 | 1170 |
| 131072 | 4 | 26 | 101 | 373 | 1282 |
| 262144 | 4 | 27 | 107 | 401 | 1400 |
| 1048576 | 5 | 30 | 121 | 457 | 1624 |

The five possible orders in the last row's first column are $10,355,10356,48740,959955$. The receipt lists the thirty orders for threshold 8. Above 262144 the listed candidates for threshold 32 are at least 7387 orders apart up to the stated ceiling.

Take $D=2^{192}$ and compute the two dyadic integer endpoints for $\alpha$ by the integer square root of $3D^2$ and outward division by 1693. For a fixed $j$, enclose $j^2\alpha+b-j/2$ and compute its distance to $j\mathbb Z$, rounded down. If $a$ is this lower distance, then $d_j\ge4a$. A second lower bound is $2\pi a-\pi^3a^3/(3j^2)$ from the cubic lower estimate to sine at $a/j$ and the increase of sine to half a turn. The code uses $\pi\in[3.141592,3.141593]$ with the appropriate direction in the two terms. It retains an order unless one of the strict lower tests succeeds. All interval endpoints, residues and trigonometric lower bounds in this calculation are integers or rationals. [Integer screen](2026-12-07-e68bc6c3-amplitude-intermediate-locked-orders.py) · [Counts and orders](2026-12-07-e68bc6c3-amplitude-intermediate-locked-orders-receipt.json)

For example, if the still-to-be-priced complete weighted error restricted to the complement of the threshold-32 set has norm $\delta<32$, its complementary inverse has norm at most $(32-\delta)^{-1}$. Eliminating it contributes at most $\|K_{ec}\|\|K_{ce}\|/(32-\delta)$ to the exceptional block. This is a finite Schur implication at the stated cutoff. The arithmetic does not give the two coupling norms or exclude kernels of the resulting finite matrix.

## The unshifted first interaction

There is also a direct price for the row normalization preceding the R535 gauge. Compress to $j\ge J$, write $A_p=D^{-1/2}P M_p P D^{-1/2}$, now with $D_j=j$, and let $R$ be the locked translation. In the R518 orientation, put $\ell=U_-/6=-q/3$ and $h=-(U_+\circ R)/6$ with composition understood as the angular shift in $R M_{U_+} R^{-1}$. Then $h-\ell=a$. Each of $\ell,h$ has supremum less than $2.8$. Indeed, the prescribed $q_3$ has mean $3\pi b$ and the magnitude of its $j$th positive coefficient is at most $3|d_j^{\rm gauge}|+|\Re z_j^0|+|\Im z_j^0|$ in the R524 middle-circle observer. Summing these three explicit upper bounds with both signs and adding the true $.102483$ supremum error gives $\|q\|_\infty<8.4$. Reflection gives the same bound for the other leg. [Exact three-mode coefficients](2026-12-07-e68bc6c3-amplitude-locked-midpoint-phase.py)

The raw same-direction row is $I+iA_\ell+(I+iA_h)R$. Multiply on the left by $e^{-iA_\ell}$. In $\|B\|_\#=\|D^{1/2}BD^{1/2}\|$, its difference from $I+(I+iA_{a})R$ is bounded by $2(2.8)^2e^{2.8/J}/J$. For the first unshifted summand, integrate $tA_\ell^2 e^{-itA_\ell}$ from 0 to 1. For the shifted summand expand $e^{-iA_\ell}-I+iA_\ell$ to second order and $(e^{-iA_\ell}-I)iA_h$ to first. The estimates use $\|A_p A_q\|_\#\le\|p\|_\infty\|q\|_\infty/J$ and the half-order exponential bound. After the R535 angular gauge this additional cost is multiplied by at most $e^{2\mu}$ with $\mu<.005732$ at $J=262144$. Its total is below $.000061$ there. Add the R535 full gauge price $.003840$ to obtain $.003901$ for the raw same-direction row. This comparison acts as the identity on the complement when extending row and trace changes to the whole problem. [Actual cohomological change](2026-12-07-e68bc6c3-amplitude-whole-phase-cohomology.md)
