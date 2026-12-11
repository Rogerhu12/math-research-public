# R1922. The reconstructed normal curvature peaks between angular or meridional nodes

**Numerical failure.** Continue all four accepted end states of [R1910](R1910-physical-gram-errors-at-nontrivial-intermediate-waist-chords.md), on the same $b=.004$, $d=.00000294301450533$ shear and with the same chord rows. The aim is to constrain curvature after integrating the angular closure defect. A penalty on the original tensor at the sampling nodes by itself cannot certify such a bound.

## Differentiating the reconstructed data

Write $H=P_x$ for the frame radial field, $V=vT$ and $R=V+vC$, where $C$ is the accumulated closure defect divided by $v$. Evaluate the two actual partials $H,R$ at the fit nodes. Form $H_x$ by the first derivative of the Chebyshev interpolant in $2x/X-1$. For $H_q,R_q$ on $q_j=\pi(j+1/2)/n$, use the derivative of the interpolating cosine series of degrees $0,\ldots,n-1$ for even components, and the sine series of degrees $1,\ldots,n$ for odd components. The parity of $H$ is even, odd, even, that of $R$ is odd, even, odd. In particular $R_q$ includes the derivative of $vC$.

Normalize $R\times H$ to get $N$. With $U=(H,R)$, $I=U^TU$ and
$$
       II=\begin{pmatrix}N\cdot H_x&N\cdot H_q\\
                    N\cdot H_q&N\cdot R_q\end{pmatrix},
$$
let $\kappa_+\ge\kappa_-$ be the principal values computed via the trace and determinant of $I^{-1}II$, flooring the squared root separation at $10^{-20}$. Append two RMS rows of weight $.064$,
$$
       y\mapsto \tfrac1{200}\log(1+\exp(200(y-2.944))),
           \qquad y=\kappa_+,-\kappa_- .
$$
Differentiate the complete operations on both fields and all three derivatives with respect to the shoulder controls. The implementation discards derivatives of a node's penalty only if its maximum local derivative is at most $10^{-14}$. These are soft constraints, with no guarantee even at the nodes.

## Four independent physical checks

Run 48762209601 with WORD=0 and PART=waist. From the topic directory, `python scripts/r1922/source.py > coupled.py` generates the full program from [the source edit](../scripts/r1922/source.py) and [R1910](../scripts/r1910/material.py). Use the imports and dependency setup of R1910, SECTION 0 through 3 and the four R1910 archive hashes and counts embedded in the program. No parent updates are included in the new budgets. Fit grids in sections 0–2 use $40\times60$ for the shoulder and $24\times60$ for the disk, and section 3 uses $52\times76$ and $30\times76$. The independent field checks use $51\times81$ and $29\times81$, respectively $65\times97$ and $37\times97$. The check on positions instead redevelops the waist and integrates the meridian on $121\times352$ (section 3 on $137\times416$), differentiating the result in the full circle coordinate. All requested updates were accepted. Both normalized differential discrepancies at $2\cdot10^{-7}$ are below $10^{-10}$ in each section.

| Section | Phase | Regularization | Updates | Actual half chord | Mixed error | Angular error | Peak magnitude | Peak $(x,q)$ |
|---|---|---|---|---|---|---|---|---|
| 0 | 1/2 | .03 | 21 | 1.00001911 | .00111618 | .00088432 | 3.08295 | .43940, 3.14159 |
| 1 | 1/8 | .018 | 21 | 1.24901425 | .00091224 | .00046291 | 3.02084 | .43940, 4.56959 |
| 2 | 1/24 | .01 | 21 | 1.30434663 | .00047906 | .00021446 | 2.95438 | .46863, 4.71239 |
| 3 | 1/2 | .004 | 25 | 1.00001893 | .00064955 | .00049753 | 3.05779 | .25947, 4.77280 |

The two intermediate Gram maxima decrease in every section compared with the parent. Both halfway surfaces and the one-eighth surface still violate 3.014 on this independent development. In particular the section 0 curvature maximum occurs on the mirror at $\pi$, omitted by the half-shift samples. In section 3 the mixed, angular and curvature maxima are at three distinct positions, respectively near $(.82143,5.90559)$, $(1.19780,0)$ and $(.25947,4.77280)$. The independent disk equation error there reaches .18512 in magnitude. None of the four sections passes a complete metric check. These are separate intermediate returns with a representative material half chord, without a uniform time claim.

Uncommitted output archives by section with SHA256

- 16511053441  8f90aaeaf9c083508860077490af7a183ccd1d34501a03e14082ec6925b32be8
- 16511490810  6070f956eeff174fe5b2798dec84245ad93bf855ca6184aa47745624871484fc
- 16510138946  33161343e51231b2d14e049df7496ea3f5c8a125036cfe693e782f99de57c628
- 16511795575  6e08b5fc3e7d3f1096f714c7a3be5aaf4da069b455e1748df13c443126d9949b
