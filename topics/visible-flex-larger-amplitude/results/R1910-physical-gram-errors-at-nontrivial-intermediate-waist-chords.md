# R1910. Physical Gram fitting at prescribed intermediate material chords

**Numerical failure at nontrivial material advance.** In [R1906](R1906-the-inversion-compatible-free-waist-and-independent-physical-shoulders.md) the free small-phase returns are extremely close to the initial half chord. Forcing actual chord progress and computing the integrated Gram in the solve removes this apparent near solution.

For the true aligned polynomial mother let $m$ be half the distance between the fixed waist marks $q=0,\pi$. This quantity is unchanged by any Euclidean motion. The numerical endpoints at $b=.004,d=.00000294301450533$ give $m_0=1.3320126218968342$ and $m_1=.668025167858576$. Every continuous joining must visit every intermediate value. It need not do so at the prescribed times. We use $m=(1-t)m_0+t m_1$ to select representative shapes. The scalar row is a penalty of weight 1.2, not an equality enforced to machine precision.

## Implementation and the independent return

The waist primitive of R1906 gives the vector $-\tfrac12\int_0^\pi V(0,q)dq$. Its second coordinate is zero by mirror and inversion. The other two have odd sine modes. On 132 midpoint nodes $q_j$ use weights $-2\sum_{k<132,\ k\ {\rm odd}}\sin(kq_j)/(132k)$, obtained by integrating the sine interpolant. Differentiate the vector norm after integration. The independent position check instead takes the Euclidean difference of the two actual recovered marks after periodic integration on 320 or 384 nodes.

In the interior use the exact mixed and angular residual formulas at the end of R1906 with the integrated closure $Q$. At the rim normalize $T+Q$, project $H$ perpendicular to this actual angular direction and normalize that projection. Use their vertical components for the two height derivative conditions. The normal equations include the dependence on $Q$, by applying the same integration matrix to the spatial derivative of the closure with respect to all coefficients. The formal closure, curvature and disk equations remain as secondary penalties weighted by the listed regularization. The direct position checks do not use those formal directions for the angular Gram or the principal curvatures.

Run 48760465050, WORD=0, PART=waist, used [the full program](../scripts/r1910/material.py) with the same section numbers, parent archives, control orders, phases and dependency versions as R1906. Each parent was restored at its own last accepted step without another fit. Sections 0–2 used $39\times55$ shoulder and $23\times55$ disk nodes. Section 3 used $47\times69$ and $29\times69$. The independent field grids and physical grids were as in R1906. Parent positions were also developed on $83\times256$ before any new update. Both normalized differential checks at increment $2\cdot10^{-7}$ were below $1.2\cdot10^{-10}$ in each section. All 118 requested steps were accepted.

| Section | Phase | Weight | Steps | Original $m$ | Target $m$ | Returned $m$ |
|---|---|---|---|---|---|---|
| 0 | 1/2 | .08 | 30 | .96042790 | 1.00001889 | 1.00001899 |
| 1 | 1/8 | .12 | 30 | 1.33196685 | 1.24901419 | 1.24903253 |
| 2 | 1/24 | .12 | 30 | 1.33199738 | 1.30434648 | 1.30434772 |
| 3 | 1/2 | .025 | 28 | .95853906 | 1.00001889 | 1.00002128 |

| Section | Physical mixed | Physical angular | Physical maximum principal magnitude | Disk equation error |
|---|---:|---:|---:|---:|
| 0 | .00140801 | .00097928 | 3.11559 | .009143 |
| 1 | .00132835 | .00062762 | 2.63303 | .017252 |
| 2 | .00088802 | .00054175 | 2.79860 | .007682 |
| 3 | .00073904 | .00054862 | 3.09962 | .013591 |

In section 3 the sampled **formal** principal bound would appear satisfactory (both magnitudes below 2.976 on the independent grid), while the actual differentiated shoulder has magnitude above 3.099. Even a correct radial derivative with vanishing longitudinal error does not transfer a formal curvature constraint to the reconstructed field. The two half-time returns exceed the working ceiling 3.014. The two earlier sections pass no disk or whole-surface test. These data support moving curvature control to the derivatives of the reconstructed positions. They are not a lower bound on all exact solutions for this metric.

Uncommitted output archives by section, with SHA256

- 16510901521  e9894492a6e7f35d38f63b13595d533e5b7a3e135e53c73ac9eea80d2ee34975
- 16510702387  ed1f42a50a51c713567760c3958cb077c74472f4f8a632ed193c6fa8c9d5a413
- 16509821835  c72269e81b4998e85c4a74c652c32f033a75c1f540824034460a875e70a4a5df
- 16509747001  74ba46d446d4cdc6661387fbbc7c3ac049001b90a4336b67d85e176187e721ec
