# R36. A logarithmic dilation cost for the first nonzero linear Padé jet in the invariant coordinate

**Proved intermediate result.** Put \(\xi=z^2\) in the invariant complex uniformization of the actual \(E:y^2=x^3-x\). For the two original even functions of R33 and every positive integer \(b\ge2\) fixing their old marks, let \(H_{j,d}(\xi)=Y_{j,d}(\sqrt{\xi})\). These are single-valued meromorphic functions on the plane. For each fixed \(r\ge1\) there is a constant depending only on the two fixed rows and \(r\) such that
\[
 \operatorname{ord}_{\xi=0}\left(P_0(\xi)+
       \sum_{j=1}^r\sum_{d=137,219}P_{j,d}(\xi)H_{j,d}(\xi)\right)
       \le C_{D,r}(L+1)(1+\log b)^{r-1} .                              \tag{1}
\]
Here the complex polynomials have degree at most \(L\) and are not all zero. In particular the actual \(r=4\) linear jet map is injective through \(O_D((L+1)(1+\log b)^3)\). With the R32 block dilation \(b\le(\log X)^C\), the ratio of the required jet index to \(L+1\) is \(O_{D,C}((1+\log\log X)^3)\). This estimate uses \(\xi=z^2\), not the algebraic coordinate \(1/x\) used for the R34 linear estimate. It does not estimate the arithmetic height of a nonzero minor or show that any original quadratic coefficient is nonzero.

## The pole lattice after squaring

Let \(D=D_{137}\cup D_{219}\), and write \(\mathcal P\subset\mathbf C\) for its full inverse image under \(\mathbf C\to E(\mathbf C)\). R33 proves that the two nonempty supports are disjoint, all their poles are simple with the indicated nonzero residues after combining repetitions, none is of order two, and \(b\) fixes every member of \(D\). Fix a square period lattice \(\Lambda=\omega_0\mathbf Z[i]\) and a marking multiple \(N\), so \(\mathcal P\subset(\omega_0/N)\mathbf Z[i]\) and \(0\notin\mathcal P\). The symmetry under sign gives the set of distinct squared poles \(\mathcal S=\{t^2:t\in\mathcal P\}\). Its points are uniformly separated since they lie in \((\omega_0/N)^2\mathbf Z[i]\), and their absolute values lie in \(c_0\mathbf Z_{>0}\) for \(c_0=|\omega_0/N|^2\). Moreover
\[
    \#\{\lambda\in\mathcal S:|\lambda-a|\le v\}\le C_D(1+v)
            \qquad(a\in\mathbf C,\ v\ge0).                              \tag{2}
\]
Indeed \(|t^2-a|\le v\) places \(t\) in one of the disks of radius \(\sqrt v\) about the two square roots of \(a\), and a fixed planar lattice has \(O(1+v)\) points in each such disk. For \(j\ge h\), the simple poles of \(H_{j,d}\) are all in \(b^{2h}\mathcal S\), because the possible poles of \(f_d(z/b^k)\) have \(k\ge j\) and multiplication by \(b\) preserves the old supports.

For each old row choose and fix one of its surviving poles \(P\) with residue \(u_P\ne0\) in \(z\). There are at least \(L+1\) different \(t\in P+\Lambda\) of size at most \(C_D\sqrt{L+1}\) outside \(b(P+\Lambda)\), uniformly in \(b\ge2\). In the square lattice coordinates take an \(m\)-by-\(m\) grid at a fixed lift of \(P\), with \(m\) a sufficiently large constant times \(\sqrt{L+1}\). The excluded subcoset has at most \((m/2+1)^2\) members of the grid. These \(t\)'s have distinct squares because \(P\ne-P\). At \(\rho=b^{2h}t^2\), the only contribution to a pole among all the \(H_{j,d'}\), \(j\ge h\), is from \(j=h,d'=d\) and its \(k=h\) term. As in R33 a term with \(k>h\) would force \(t\in b(P+\Lambda)\); an old pole of the other row cannot occur since multiplication by \(b\) fixes all old points. Thus the residue of \(H_{h,d}\) in \(\xi\) is exactly \(2b^{2h}t\,u_P\). This retains its true sign and is uniformly bounded away from zero after division by \(b^{2h}\).

## Disks and the cost of clearing their poles

Write \(T=L+1\). Choose \(R_0\asymp_D T\) so that \(R_0/c_0\) is a half-integer and all selected nodes \(t^2\) have modulus less than \(R_0/3\). Also choose \(s_0\in[R_0/4,R_0/3]\) with \(s_0/c_0\) a half-integer, increasing the fixed constant in \(R_0\) if needed. Put
\[
 R_h=b^{2h}R_0,\quad s_h=b^{2h}s_0,\quad
 Q_h(\xi)=\prod_{\lambda\in\mathcal S,\ |\lambda|<R_0}
                (1-\xi/(b^{2h}\lambda)).
\]
On \(|\xi|\le R_h\), \(|Q_h|\le e^{CT}\). On either circle \(|\xi|=s_h\) or \(R_h\), \(|Q_h|^{-1}\le e^{CT}\). At every selected node \(\rho\),
\[
                      |Q_h'(\rho)|^{-1}\le b^{2h}e^{CT}.               \tag{3}
\]
Here and below constants may depend on \(D,r\), and never on \(b,L\) or \(P_{j,d}\). For these estimates first divide \(\xi\) by \(b^{2h}\). The number \(m\) of factors is \(O(T)\); their ordered center moduli are at least \(c k\) for the \(k\)th factor, by (2) and the positive minimum modulus. Hence the upper product is at most \(\prod_{k\le m}(1+CT/k)\le e^{C'T}\). For the inverse bounds the distance to the first point is at least \(c_0/2\) on the two circles by their radial choice. At any selected root, omit that one factor and use the uniform separation for the first remaining distance. By (2) the \(k\)th such distance is at least \(ck\) in both cases, after reducing \(c>0\) for bounded \(k\). Each factor denominator has size at most \(CT\), and \((CT)^m/(c^m m!)\le e^{C'T}\) for all \(m=O(T)\), including small \(m\). At a root the omitted factor contributes an additional \(1/|\lambda|\) to the derivative and rescaling contributes \(b^{-2h}\), which proves (3).

On the two circles \(|\xi|=s_h,R_h\) all \(|H_{j,d}(\xi)|\le e^{CT}\) for \(h\le j\le r\), uniformly in \(b\). To see this let \(z^2=\xi\). Its distance from \(b^h\mathcal P\) is at least \(c b^h/\sqrt{T}\): if a candidate has modulus at most \(2|z|\), compare the squared moduli using the half-integer gap; the larger candidates are further away. For any \(k\ge j\), the poles of \(f_d(z/b^k)\) in \(z\) are in this set. The simple-pole and compactness bound from R34 gives \(O_D(1+b^{k-h}\sqrt{T})\) for the term before its polynomial binomial factor. Sum this bound for \(b^k\le |z|/\varepsilon_0\), where \(k\le h+O_D(1+\log T)\) and \(b^{k-h}\ll_D\sqrt T\). For later terms use \(|f_d(z/b^k)|\ll_D |z|b^{-k}\), since \(f_d(0)=0\). Summing the geometric tail with the factor \(\binom{k-1}{j-1}\) gives a fixed polynomial bound in \(1+T\). This proves the weaker exponential bound used here.

For any polynomial \(A\) of degree at most \(L\), knowing \(|A|\le B\) at the \(L+1\) selected nodes of one color at level \(h\) implies
\[
                  \max_{|\xi|\le R_h}|A(\xi)|\le e^{CT}B.              \tag{4}
\]
Apply Lagrange interpolation in the scaled coordinate \(\xi/b^{2h}\). For each interpolation denominator, the ordered distances from its node to the other nodes are at least \(ck\) by separation and (2); the numerator factors have size at most \(CT\). Thus each basis polynomial has size at most \((CT)^L/(c^L L!)\le e^{C'T}\), and their count is absorbed.

## Propagating smallness across the prescribed levels

Normalize the polynomials so that the largest of \(\|P_0\|_{R_r}\) and \(\|P_{j,d}\|_{R_j}\) is one, with \(\|\cdot\|_R\) denoting the maximum on the closed disk of radius \(R\). This uses the natural radius of each polynomial, and does not charge a power of \(b^L\) at every interpolation. Define
\[
 F_h=P_0+\sum_{j=h}^r\sum_d P_{j,d}H_{j,d},\qquad G_h=Q_h F_h,\qquad
 M_h=\|G_h\|_{R_h/2}.
\]
Then \(G_h\) is holomorphic on a neighborhood of \(|\xi|\le R_h\) and has norm at most \(e^{CT}\) there by the outer-circle bounds and the normalization. Write \(n=\operatorname{ord}_0F_1\); if the function vanished identically, the same initial estimate below would hold for arbitrarily large \(n\). Since \(Q_1(0)=1\), Schwarz's lemma on the scaled disk gives \(M_1\le e^{CT}2^{-n}\).

At a selected pole \(\rho\), evaluation of the holomorphic product gives
\[
 G_h(\rho)=Q'_h(\rho)P_{h,d}(\rho)\,2b^{2h}t\,u_P.
\]
The same identity holds if the indicated polynomial value vanishes. By (3), the lower bound on \(|t u_P|\), and (4),
\[
                 \max_d\|P_{h,d}\|_{R_h}\le e^{CT}M_h.                 \tag{5}
\]
For \(h<r\), use the circle \(|\xi|=s_h\), where \(Q_h\) is bounded from below, to get \(|F_h|\le e^{CT}M_h\). Subtract the \(j=h\) terms using (5) and the circle estimates, and multiply by \(Q_{h+1}\) (bounded above). The maximum principle therefore gives
\[
                 \|G_{h+1}\|_{s_h}\le e^{CT}M_h .
\]
The outer bound \(\|G_{h+1}\|_{R_{h+1}}\le e^{CT}\) is already known. The three-circles estimate follows by subtracting the affine function of \(\log|\xi|\) with the two boundary values from the subharmonic \(\log|G_{h+1}|\) and applying the maximum principle on the annulus. At the intermediate radius \(R_{h+1}/2\) shows that
\[
 M_{h+1}\le e^{CT} M_h^{\theta},\qquad
 \theta=\frac{\log2}{\log(R_{h+1}/s_h)}
        =\frac{\log2}{\log(b^2R_0/s_0)}\asymp (1+\log b)^{-1}.         \tag{6}
\]
The inequality remains true if a norm is zero, by analytic continuation. The constants in \(CT\) may be increased a bounded number of times since \(r\) is fixed.

Combining the initial estimate and (6) gives \(M_h\le\exp(C_rT-\theta^{h-1}n\log2)\). At the final circle \(|\xi|=s_r\), (5) and the estimates of \(F_r,H_{r,d}\) imply \(|P_0|\le e^{CT}M_r\). The degree bound on this polynomial gives \(\|P_0\|_{R_r}\le(R_r/s_r)^L\|P_0\|_{s_r}\le e^{C'T}M_r\). If \(n>C_{D,r}T(1+\log b)^{r-1}\) with a sufficiently large constant, (5) at every level and the final bound for \(P_0\) would make all the normalized norms less than one. This contradiction proves (1).


## Fixed sources and coordinate scope

The two actual centered towers and the original usual-primary implication are R32, commit 46fab499cfa58a69cb87482e519ea0d18d93b64f. Their pole sets, primitive lifts and exact inverse series are R33, commit bc8bc9360d568cf3723bc2744c6190ab383694a4. The complex simple-pole bound used here is also in R34, commit 621a72a75e63ab10b4ab18e66fd3d1fd6427b8d6. Constants can be chosen uniformly over all complex embeddings of their fixed marking field, by taking the maximum over finitely many conjugate data.

The polynomial coefficients in this result are in \(\xi=z^2\). A polynomial in this coordinate is not automatically integral in the original local parameter \(t=-x/y\), even if its scalar coefficients are algebraic integers. The theorem proves an actual characteristic-zero jet bound and preserves the original two rows, but neither changes that local parameter nor removes repeated factors \(b^{2k}-1\) in a global matrix denominator.
