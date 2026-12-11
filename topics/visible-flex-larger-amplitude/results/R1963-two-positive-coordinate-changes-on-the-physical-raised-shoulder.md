# Two positive coordinate changes on the physical raised shoulder

**Status.** Proved for the continuum registration and the exact belt and disk collars. On the R1951 raised input the radial clock can always be synchronized at both ends before taking the true angular arclength of its new latitudes. This removes the need for an interpolated end-angle correction. Two simultaneous shape and material trials from the original transverse controls still fail the full metric and thickness tests.

In the transverse chart of R1959 write $g=A^2du^2+R^2dQ^2$, with $A,R>0$. The outer labels are the actual belt labels. In an actual open collar at either mouth, $A$ is independent of $Q$ and the transverse trajectories follow the true meridians. The arriving true disk angle $\sigma(Q)$ is strictly increasing, with $R=r_{\rm disk}(u)\sigma'(Q)$ in that collar. Choose a smooth nonnegative transfer window $0\le\chi(u)\le1$ supported outside these two collars and positive on an interval. Let $p(u,Q)$ be any smooth periodic field, and choose a constant $\ell$ greater than $\max_Q\int_0^1 A(1-\chi)\,du$. Put
$$
 \lambda(Q)=\frac{\ell-\int_0^1 A(1-\chi)\,du}
                  {\int_0^1 A\chi e^p\,du},\qquad
 b=1-\chi+\lambda(Q)\chi e^p,\qquad
 S(u,Q)=\int_0^u A b\,du .
$$
Both $\lambda$ and $S_u$ are strictly positive. The endpoints are exactly $0$ and $\ell$ at all angles. On the open outer collar $S_Q=0$ by its initial value and $b=1$ there. On the open inner collar integrate backwards from the constant terminal value to get the same conclusion. The common endpoint $\ell$ represents a coordinate extent; the individual physical path lengths are $\int A\,du$, which can differ.

At the inverse $u(S,Q)$ put $h=1/b$ and write $S_Q$ for the derivative at fixed preliminary $u$, evaluated at that inverse. The physical metric in $(S,Q)$ is
$$
 h^2(dS-S_QdQ)^2+R^2dQ^2.
$$
Its constant-$S$ longitude speed is $v_*=(R^2+h^2 S_Q^2)^{1/2}$. With $r=\langle v_*\rangle_Q$, use the new material angle $\Theta=r^{-1}\int_0^Q v_*\,dq$. This is a periodic diffeomorphism. It equals the original belt label on the outer collar and $\sigma(Q)-\sigma(0)$ on the entire inner collar. The remaining constant origin choice commutes with the material sliding circle. Both coordinate changes are true diffeomorphisms and retain the physical collar jets. With derivatives of $\Theta$ now taken at fixed $Q$ and physical $S$, put
$$
 m=-h^2S_Q/v_*-r\Theta_S,\qquad a^2=h^2R^2/v_*^2 .
$$
The three entries in $(S,\Theta)$ are $a^2+m^2$, $rm$, $r^2$. Thus the two quantities to make angularly constant are $a^2$ and $m$. When comparing approximate solutions one may use $\bar m=\langle m\rangle_\Theta$, $\bar a^2=\langle a^2+(m-\bar m)^2\rangle_\Theta$ and the three Cholesky-whitened defects as in R1951. The continuum third row is exactly angle-independent. The application requires a spatially sufficiently smooth trial for the derivatives used in this representation and an independent Cartesian check after both inverse maps.

## The two coupled physical continuations

[The tracked executable](../../../.github/workflows/larger-6b811939-folded-disk-double-retiming.yml) restores the complete physical geometry and its predecessor's 9603-byte transverse-clock source. Its new 7680-byte program reads the two different 949-byte and 1359-byte predecessor coefficient archives from run 48775442193, verifying their SHA-256 checksums. Run 48777071463 changed the physical shape, a scalar common arrival coordinate and 28 radial/angular redistribution controls. The positive radial speed is linearly interpolated per cell and its cumulative trapezoid is inverted quadratically. Longitude integration is repeated on the retimed latitude. The independent evaluation inverts both coordinates, evaluates the underlying original physical formula at the returned arguments, then differentiates those positions. Finite-grid errors in that calculation appear in all three rows.

| Word and job | Actual iterations at the two weights | Final two formal fine defects | Final Cartesian fine three-row defects | Final sampled curvature; ordered ratio at $.985$ |
| --- | --- | --- | --- | --- |
| balanced, 149955581174 | 33 and 45 | $.61254,\ .59477$ | $.64191,\ .56841,\ .56974$ | $12.851,\ 12.946$ |
| curvature, 149955581734 | 55 and 30 | $.90848,\ .80447$ | $1.35620,\ 3.23113,\ 6.50560$ | $13.571,\ 9.782$ |

Relative objective convergence stopped the first balanced and second curvature stages; their companion stages reached their respective budgets. The first-stage maximum Cartesian defects were $.89747$ and $4.63255$. Final arrival-coordinate variations were below $1.78\cdot10^{-15}$ on the audit grids. Final coordinate extents were $4.71291$ and $4.26291$, with multipliers in $[.80246,1.29923]$ and $[.71736,1.72366]$. These genuine coordinate changes reduce the first word's earlier meridional error, while its final sampled curvature and ordered ratio are both far beyond the geometric target. Neither word supplies a closed solution.

| Job | Output | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| 149955581174 | retimed.json | 2685 | 8465e8c9993ca99c4a4088561cb7e5cd26bae57e70e591d9c3acabf6bbf232d3 |
| 149955581174 | retimed.npz | 1175 | fa796e33259fd7c58b63dfa86080bb35a56aaeeca52191cf5acf4d0f3511a529 |
| 149955581734 | retimed.json | 2689 | 1443903193c0f23154226705062830b129d1f1406a180df2c193a1c148e7912a |
| 149955581734 | retimed.npz | 1572 | d2aef9c808066340d49029fe9b87254ff81f4a7882b97ccda883d38b4eb8bc5d |
