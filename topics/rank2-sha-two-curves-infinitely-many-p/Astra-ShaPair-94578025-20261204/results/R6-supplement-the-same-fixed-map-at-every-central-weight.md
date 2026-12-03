# R6 supplement. The same fixed elliptic map at every positive central coefficient

Use [R6](R6-single-original-secondary-reading-with-minimum-valuation.md)'s two original numerator maps to $A=y^2=x^3-5x$, on the common chart. For each $d$, write $f_{d,m}$ for the coefficient of its based logarithm in the *common* $X=X_1$ coordinate. Thus $f_{137,m}=j_{137,m}$ and $f_{219,m}=3^{3m}j_{219,m}$ for $j$ in the original respective charts. These rational factors are units at our primes. The choice of the Gaussian endomorphism $u$ in R6 can be made so that, as well as the secondary endpoint minimum, it gives
$$
 v_p(f_{137,m}+u f_{219,m})=\min(v_p f_{137,m},v_p f_{219,m})
 \quad\text{for every }m>0,\quad(p+1)\mid m,                 \tag{1}
$$
at every sufficiently large inert $p$. Fixed common quasi-isogeny denominators cost no valuation. In particular the one fixed actual elliptic differential then sees the minimum at every contributing central power, including all the weights $(p+1)p^\nu$ and the entire finite-accuracy coefficient of R3 at $m=p+1$.

**Rationality over the CM field.** For each row and every $m$,
$$
 f_{d,m}/f_{d,4}\in I=\mathbf Q(i).                            \tag{2}
$$
Indeed the based elliptic map is obtained by the contraction of $f_1+i f_2$ in the rational modular-parametrization representation, with $[i]$ defined over $I$. It is defined over $I$ on the (possibly disconnected) common fine modular curve. A marking at the original center is a prime-to-auxiliary fixed full level structure on $E_b$, and $E_b$ and the algebraic chart $E_{b,t}:y^2=x^3-b^2x+t$ are rational. For $\sigma\in G_I$ the matrix taking this level basis to its conjugate is the action on $E_b[N]$; since the CM endomorphisms are over $I$, this is a Gaussian unit on the rank-one $\mathcal O_I/N$-module. It lifts to $\widehat{\mathcal O}_I^\times$ for the prescribed finite level $N$ enlarged as in R67. Under the chosen Gaussian marking the resulting compact torus deck operation acts on the entire based differential by its fixed finite character: this is the compact test-vector property, with reciprocal if the deck action is written on the other side. Specifically the two torsion sections over the formal $t$-disk, one Galois-transported and one obtained by the unit deck operation, agree at zero and hence agree on that disk, since the full $N$-torsion cover is finite étale in characteristic zero. Thus the action is the scalar on *every* coefficient of the differential on this disk, not just on the central CM point. Integration with zero constant and the change $X_b=tU_b/B_b$ over $\mathbf Q$ preserve this scalar. The rational $3^{3m}$ in the common chart causes no change. Consequently the nonzero fourth coefficient removes it for all $\sigma\in G_I$. This proves (2). Exact fourth contact and nonzero $f_{d,4}$ are in [R67, common fourth contact](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-fourth-contact-on-the-common-conductor-800-curve.md).

**The archimedean real line after removing a fixed split phase.** For any supported $4\mid m$ with both rows nonzero let
$$
 Z_m=\frac{f_{137,m}f_{219,4}}{f_{219,m}f_{137,4}},\quad
 h=\frac{z_{137}/\bar z_{137}}{z_{73}/\bar z_{73}},\quad
 z_\ell=\bar\psi_1(\mathfrak l).
$$
The chosen components $\mathfrak l$ are exactly those used in the two quadratic Gauss tests in [R67, common conductor 800, “Fixed tame test lines and their genuine phase”](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md). Then
$$
                 Z_m/h^{m-4}\in\mathbf Q^\times\ \cup\ i\mathbf Q^\times.
 \tag{3}
$$
Use the bilinear Waldspurger formula of Hsieh, Proposition 2.1, in the identical finite normalizer convention used to compute the phase in R67. Here compare the two **numerators** at one weight before taking the ratio to weight four. Their automorphic representation, weight-two archimedean vector and holomorphic raise are identical. In the common source coordinate the factor converting the normalized raise to a primitive coefficient is identical as well: the original periods on $t_3=3^3t$ come from the same elliptic lattice under real homothety by $\sqrt3$, so the marked Cayley period coordinate for the underlying complex elliptic curve is the same. Any fixed scalar depending on the choice of differential cancels at weight four. This uses the common source and target, not a real-valuedness assertion for the individual differentials. The local normalized spherical factors are one. At nonsplit exceptional places the full unitary characters and local vectors are constant in this weight progression; their local factors therefore disappear in the ratio to $4$. At 5 fix the same component and the same integral diagonalization across the two numerator rows on the common source; this is an allowed simultaneous choice in the common-800 construction. Their single conductor-one constituents then have the same moving phase. At $137$ precisely the $137$ row has two conductor-one constituents (the actual quadratic Gauss test), and at $73$ precisely the $219$ row does. The split local calculation of R67, Hsieh Lemma 3.4, therefore gives the remaining factor $h^{2(m-4)}$ in $Z_m^2$. These are the conductor exponents of the numerator rows themselves, not the one-exponent difference against *their own* references. The archimedean and finite factors common to the two rows cancel even if they vary with $m$.

The remaining central factors are the ratios to weight four of $L_{137}(m)L_{685}(m-1)$ and $L_{219}(m)L_{1095}(m-1)$. They are real numbers since the primitive induced Gaussian Hecke series have real coefficients (conjugate ideals pair) and their argument is real; meromorphic continuation preserves this property. It follows that $(Z_m/h^{m-4})^2$ is real. By (2) the number being squared is in $\mathbf Q(i)$. For $x,y\in\mathbf Q$, $(x+iy)^2$ is real precisely when $xy=0$, proving (3). Relative signs or positivity of the individual roots are not needed.

**Simultaneous residual separation.** Put $c=(f_{137,4}/f_{219,4})h^{-4}$. By (3), at all such indices,
$$
               f_{137,m}/f_{219,m}\in c h^m\big(\mathbf Q^\times\cup i\mathbf Q^\times\big). \tag{4}
$$
In R6 enlarge its finite normal field to contain $c$ and the finite set of ratios to include all transported conjugates of $c,ic$ (also the ratios already needed for R6). Exactly the same finite avoidance argument chooses an integer $n$ and $u=1+ni$ for which $c/u$ and $ic/u$, with all allowed transports, have residue outside $\mathbf F_p$ at every sufficiently large inert prime. The fixed number $h\in I$ has norm one. At all such primes its residue has $(p+1)$-th power one, so at all the indices of (1) the extra $h^m$ has residue one. When the two coefficients in (4) have equal finite $p$-valuation, the rational factor (after division by the fixed local units) is a rational $p$-unit, with residual value in $\mathbf F_p^\times$. Thus (4) excludes cancellation after adding $u f_{219,m}$. At unequal valuations or a zero component, (1) holds directly. The relative-valuation argument at a Frobenius-conjugate marking applies to the transported $\bar u$ too, by the same finite exclusion. In particular no exceptional set depending on $m$ has been removed.

This establishes the joint finite-weight comparison on the same genuine map, with the same choice of $u$ as the characteristic-zero secondary comparison. It leaves the arithmetic growth of those coefficients across the research primes undetermined.

Source for the bilinear convention: [M.-L. Hsieh, *Special values of anticyclotomic Rankin–Selberg L-functions*, Doc. Math. 19 (2014), Proposition 2.1 and Lemma 3.4](https://ftp.gwdg.de/pub/misc/EMIS/journals/DMJDMV/vol-19/24.pdf).

