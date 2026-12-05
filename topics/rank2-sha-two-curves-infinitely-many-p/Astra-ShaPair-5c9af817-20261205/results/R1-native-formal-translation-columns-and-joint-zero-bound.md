# R1. Native formal-translation columns with a joint zero bound for the original divided germs

**Proved intermediate result.** We replace the polynomial shifts in the invariant parameter of d6a18f42 R2 by a new family of columns, namely the genuine divided coefficients of translation in the algebraic formal group. The resulting family is simultaneously native-integral wherever the underlying original divided germs are integral, even for translation indices exceeding the residue characteristic. Its joint jet rank admits an explicit uniform characteristic-zero bound. This is not a claim about the old polynomial-shift minors.

## Statement

Keep the two actual even Robert derivatives \(f_d\), \(d=137,219\), on \(E:y^2=x^3-x=\mathbf C/\Lambda\), the fixed old marking \(N\), and the genuine disjoint reduced simple pole sets \(D_d\) of 93e06dda R33. Write \(D=D_{137}\cup D_{219}\), \(t=-x/y\), \(z=\int dt/\sqrt{1+4t^4}\), and \(\xi=z^2\). Let \(A\) be any nonempty set of distinct prime integers \(b\in[y/2,y]\), \(b\equiv1\bmod N\), \(M=|A|\), \(y\) sufficiently large. Fix \(r\ge1\). Set
\[
 Y_{j,b,d}(z)=\sum_{k\ge j}\binom{k-1}{j-1}f_d(z/b^k),\qquad 1\le j\le r.
\]
For \(0\le a\le L\), define
\[
 V_{a,j,b,d}(z)=[T^{2a}]Y_{j,b,d}(z+z(T)).
\]
Here \(T\) is the algebraic formal parameter of a translation point, not the invariant logarithm. Let \(S_D\) be the fixed normalized sigma section of 93e06dda R34.

Then:

1. At each good ordinary place where the corresponding \(Y_{j,b,d}\) is native-integral, every \(V_{a,j,b,d}\) is native-integral, without any restriction on \(L\) relative to \(p\). The same holds after multiplying every column, including the constant column, by \(S_D^{2L+1}\). Under actual usual-primary infinitude R32 supplies this for \(r=4\) at the generating bases; unconditionally it supplies \(r=2\). This does not assert that every base generates at a given \(p\).
2. For arbitrary complex constant coefficients, not all zero,
\[
 \operatorname{ord}_{z=0}\left(c_0+
       \sum_{a,j,b,d}c_{a,j,b,d}V_{a,j,b,d}\right)
 \le C_{D,r}M(L+1)(1+\log y)^r .                         \tag{1}
\]
Thus the \(1+2rM(L+1)\) genuine columns have full joint jet rank in the native even coordinate \(t^2\) through an index at most the right side of (1). Multiplication by the common section does not change the bound.
3. The cleared columns are entire in \(z\), even, and their invariant-coordinate coefficients satisfy, for \(n\ge1\),
\[
 |[\xi^n] S_D^{2L+1}V_{a,j,b,d}|
 \le \exp(C_{D,r}(n+L+1))\left(\frac{L+1}{n}\right)^n .  \tag{2}
\]
This also holds for the cleared constant column, uniformly over the finite complex embeddings of the fixed marking field. In particular the section costs \(n\log(L+1)\) in the logarithmic coefficient bound; it is not legitimate to claim the original fixed-section bound uniformly in \(L\).
4. Within each complete translation block, the column basis change to invariant divided derivatives is triangular with determinant exactly one. Hence every full-column minor on the same selected rows, in either coordinate and with the same common section, is identical to its invariant divided-derivative counterpart. There is no further determinant denominator from this column basis change. This does not compare these minors with the old polynomial-shift minors.

## Proof of native integrality and the exact change of columns

In the native parameter \(t\), translation is the genuine formal group law \(\mathcal F(t,T)\) over the good integral model. The defining series is precisely
\[
 V_{a,j,b,d}(z(t))=[T^{2a}]Y_{j,b,d}(z(\mathcal F(t,T))).
\]
The notation means the composition of the native series \(Y_{j,b,d}(z(t))\) with \(\mathcal F(t,T)\). Since \(\mathcal F\) has zero constant term as a two-variable series, the substitution is defined coefficientwise and preserves the integral ring. This proves the first assertion for every index, including indices divisible by \(p\). It avoids dividing by a factorial in the integral parameter. R34 proves \(S_D(z(t))\) is an ordinary integral unit outside a fixed finite set, so its powers preserve this assertion.

Let \(D_z=d/dz\) and \(W_k=D_z^{2k}Y/(2k)!\). The characteristic-zero translation formula is exactly
\[
 V_a=\sum_{k=0}^a c_{a,k}W_k,\qquad
 c_{a,k}=[T^{2a}]z(T)^{2k}.                               \tag{3}
\]
The logarithm is odd and begins with \(T\), so odd derivatives do not occur and \(c_{a,a}=1\). Thus the block is invertible over \(\mathbf Q\) with determinant one. This also proves the asserted equality of full-column minors, including the separate constant column. If desired, the whole change matrix is cleared by an integer of logarithm \(O((L+1)\log(2L+2))\): the actual logarithm coefficients have the form
\[
 [T^{4s+1}]z(T)=(-1)^s\binom{2s}{s}/(4s+1).
\]
A denominator in a product contributing to \(c_{a,k}\) consists of \(2k\) positive integers of sum \(2a\). For any rational prime \(\ell\), \(v_\ell(m)\le(m-1)/(\ell-1)\), so its total valuation is at most \((2a-2k)/(\ell-1)\). The integer \(\prod_{\ell\le2L+1}\ell^{\lfloor 2L/(\ell-1)\rfloor}\) suffices; its logarithm has the stated bound by Chebyshev's prime bound and partial summation. This clearing is unnecessary in the determinant identity (3). In invariant coordinates the exact derivative entries are
\[
 [\xi^n]W_k=\binom{2n+2k}{2k}
       \frac{[\xi^{n+k}]f_d}{(b^{2(n+k)}-1)^j}.
\]
This displayed quotient is for \(n+k>0\); the entry at \(n=k=0\) is zero by the original centering \(Y(O)=0\). Here \(f_d\) in the coefficient notation denotes its even invariant germ. The old dilation denominators remain.

## Proof of the joint zero bound

It suffices by (3) to work with the \(W_k\) and the constant. Normalize the largest absolute value of their constant coefficients to one. Put \(\mathcal P=\{z\in\mathbf C:z\bmod\Lambda\in D\}\). This is a subset of the fixed separated lattice \((\omega_0/N)\mathbf Z[i]\), with \(\Lambda=\omega_0\mathbf Z[i]\), and does not contain zero. The poles of \(Y_{j,b,d}\) are contained in \(b^j\mathcal P\), since \(b\equiv1\bmod N\), and are at most simple. These are genuine poles of the original functions; no change of old weights is made.

For each \(d\), choose once a lift \(t_d^*\in\mathcal P\) of a pole in \(D_d\) having nonzero original residue \(u_d\). For sufficiently large \(y\), no prime \(c\in A\) divides the fixed nonzero Gaussian integer \(Nt_d^*/\omega_0\). For every \(h\in[1,r]\), \(b\in A\), the point \(\rho_{h,b,d}=b^h t_d^*\) is a unique pole of the \(j\ge h\) family, belonging only to \(Y_{h,b,d}\). Indeed, equality \(b^h t_d^*=c^k t'\), \(t'\in\mathcal P\), \(k\ge j\ge h\), implies divisibility of \(Nt_d^*/\omega_0\) by \(c\) if \(c\ne b\), or by \(b\) if \(c=b,k>h\). For \(c=b,k=h\) the disjoint old pole sets distinguish the row. The \(k=h\) term in the defining sum has coefficient one, so the residue there is exactly \(b^h u_d\). In particular the principal part of \(W_a\) at that point is
\[
                    b^h u_d/(z-\rho_{h,b,d})^{2a+1}.    \tag{4}
\]
Even differentiation produces no sign. Analytic terms remain analytic.

Choose a fixed sufficiently large \(R_*\), with all these chosen points of level \(h\) in \(|z|\le R_* y^h/8\). For each \(h\) choose \(R_h\in[R_* y^h,2R_* y^h]\) and \(s_h\in[R_h/4,R_h/3]\), both at radial distance \(\ge\delta y^h/M\) from every point of the possible pole sets \(b^h\mathcal P\). For each base only \(O_{D,r}(1)\) pole moduli meet the intervals enlarged by this width, since \(b^h\asymp_r y^h\) and the unscaled lattice is fixed. Removing intervals of width \(2\delta y^h/M\) therefore removes total length \(O_{D,r}(\delta y^h)\); a sufficiently small fixed \(\delta>0\) proves the choices exist. In particular \(R_{h+1}/s_h\asymp_{D,r}y\).

Use the pole clearing polynomials
\[
 Q_h(z)=\prod_{b\in A}\ \prod_{\lambda\in b^h\mathcal P,\ |\lambda|<R_h}
                      (1-z/\lambda).
\]
Repetitions across bases are harmless; the degree is \(O_{D,r}(M)\). Since each \(|\lambda|\gg_{D,r} y^h\), the upper bound on either chosen circle is \(\exp(O_{D,r}(M))\). By the radial gap each factor has absolute value \(\gg_{D,r}1/M\) on either circle. Thus
\[
 \max_{|z|=R_h\ {\rm or}\ s_h} |Q_h(z)|^{-1}
                 \le \exp(O_{D,r}(M(1+\log y))).         \tag{5}
\]
All possible poles of these families belong to the fixed separated lattice. Choose a fixed radius \(0<\delta_0<1\) less than one third of its separation. On the circle of radius \(\delta_0\) about a selected \(\rho_{h,b,d}\), every factor of \(Q_h\) has numerator distance at least \(\delta_0\) and denominator \(O_{D,r}(y^h)\). Consequently the reciprocal bound on every such circle is also \(\exp(O_{D,r}(M(1+\log y)))\). This pays even near collisions from different bases.

On both chosen circles the distance to the possible poles is \(\gg_{D,r}y^h/M\gg_{D,r}1\), because \(M\le y\). On disks of a sufficiently small fixed radius about points of either circle, the same lower bound holds with a smaller constant. There \(|Y_{j,b,d}|\ll_{D,r} M+1\) for \(j\ge h\): the term \(k=h\), if present, has argument in a fixed compact region at distance \(\gg 1/M\) from old poles, and all \(k>h\) have argument \(O_{D,r}(y^{-1})\) or smaller, giving a bounded geometric tail with the binomial factors. Cauchy estimates on the fixed disks now bound all divided derivatives \(W_a\) on the circles by \(\exp(O_{D,r}(L+1+\log y))\). This estimate does not replace a derivative by a polynomial shift.

Write \(F_h\) for the original normalized combination retaining the constant and only levels \(j\ge h\), \(G_h=Q_h^{2L+1}F_h\), and \(M_h=\|G_h\|_{R_h/2}\), where the norm is the maximum on the closed disk. The \(G_h\) are holomorphic on a neighborhood of their closed \(R_h\)-disks, since derivative poles have order at most \(2L+1\). Put \(B=M(L+1)(1+\log y)\). The bounds above give \(\|G_h\|_{R_h}\le e^{CB}\) for a constant depending only on \(D,r\). If \(n=\operatorname{ord}_0 F_1\), then \(M_1\le e^{CB}2^{-n}\) since \(Q_1(0)=1\); the identical zero case gives this for every \(n\).

Each selected circle about \(\rho_{h,b,d}\) lies inside \(|z|<R_h/2\). The bound on the inverse clearing factor there gives \(\|F_h\|_{\mathrm{circle}}\le e^{CB}M_h\). Integrating \(F_h(z)(z-\rho_{h,b,d})^{2a}\) around that circle and using (4) recovers precisely the corresponding constant coefficient times \(b^h u_d\), with no contribution from other derivative orders or from analytic terms. Hence all level \(h\) coefficients satisfy
\[
                      |c_{a,h,b,d}|\le e^{CB}M_h.        \tag{6}
\]
The factor \(\delta_0^{2a+1}/|b^hu_d|\) is bounded uniformly, so has been absorbed. On \(|z|=s_h\), (5), (6) and the divided-derivative boundary bounds give, after subtracting level \(h\),
\(\|G_{h+1}\|_{s_h}\le e^{CB}M_h\) when \(h<r\). Here the upper bound for \(Q_{h+1}\) on \(|z|=s_h\) follows from its degree and lower bound on its root moduli, exactly as on \(R_{h+1}\). The three-circles theorem between \(s_h\) and \(R_{h+1}\) gives
\[
 M_{h+1}\le e^{CB}M_h^{\theta_h},\qquad
 \theta_h=\frac{\log 2}{\log(R_{h+1}/s_h)}
                \asymp_{D,r}(1+\log y)^{-1}.
\]
Thus \(M_h\le \exp(C_r B-c_r n(1+\log y)^{-(h-1)})\). At \(h=r\) the same subtraction bounds the remaining constant by \(e^{CB}M_r\). If \(n>C_{D,r}M(L+1)(1+\log y)^r\), every coefficient is strictly smaller than one, contradicting normalization. This proves (1) and also excludes an identically zero nontrivial combination. The coordinate \(t=z+O(z^5)\) preserves orders, the functions are even, and \(S_D(0)=1\), proving the asserted rank in the native even coordinate.

## Entire clearing and the invariant coefficient estimate

The actual \(S_D\) of R34 has a simple zero at each old pole lift, and all derivative poles lie among them with order at most \(2L+1\). Hence the cleared functions are entire. For \(R\ge2\) and \(z\) outside the fixed small disjoint disks about \(\mathcal P\), choose a fixed sufficiently small radius \(\epsilon>0\) in the translation parameter \(T\) so that \(|z(T)|\) is smaller than half the disk radius. The normal-sum estimate of R34 applied at \(z+z(T)\) bounds \(Y(z+z(T))\) by \(O_{D,r}((1+R)(1+\log R)^r)\) when \(|z|\le R\). Cauchy's estimate in \(T\) bounds \(V_a\) by this quantity times \(\epsilon^{-2a}\). R34's fixed section bound \(\max_{|z|\le R}|S_D(z)|\le\exp(C_D(R+1)^2)\) and the maximum principle across deleted disks (enlarge \(R\) by a fixed amount) give
\[
 \max_{|z|\le R}|S_D(z)^{2L+1}V_a(z)|
                    \le\exp(C_{D,r}(L+1)(R+1)^2).
\]
The constant column obeys the same bound. For \(n\ge4(L+1)\), Cauchy's estimate at \(R=\sqrt{n/(L+1)}\) yields (2); for smaller \(n\) use \(R=2\) and enlarge the constant. There are finitely many embeddings of the fixed marking field; take a common maximum for the corresponding fixed pole data and sections.

## Arithmetic consequence and limits

On the sparse actual pool from d6a18f42 R1, \(M=O(\log X/\log\log X)\), \(y=(\log X)^C\), (1) for \(r=4\) is \(O_{D,C}((L+1)\log X(1+\log\log X)^3)\). For each counted ordinary \(p\), its eligible bases give entire blocks of genuinely integral native columns without the previous need to assume that powers of the invariant coordinate are integral. The dimension of the eligible block span is \(2r(L+1)\) times their number (plus the constant); the same zero estimate proves independence for those subfamilies. The original functions are kept, and the local hypotheses used are exactly R32.

This is a different test matrix, with derivative instead of polynomial shifts. Its pole-clearing power, higher coefficient indices and derivative-specific determinant costs are explicit. The rank assertion does not identify a global minor whose extra bad-prime valuation dominates its denominator and height, or combine local eligible columns into a global saturated lattice. In particular it gives no new nonzero original Mellin digit, no new success study prime, and no proof of either Sha goal.

Sources (registered public results): 93e06dda R32 46fab499cfa58a69cb87482e519ea0d18d93b64f, R33 bc8bc9360d568cf3723bc2744c6190ab383694a4, R34 621a72a75e63ab10b4ab18e66fd3d1fd6427b8d6; d6a18f42 R1 5fdaf3ff3465d2296e2ec99d3dbff3d24a197ea3 and R2 72045702e0e2d993ab0d7fb0d170a794f06940f6. The pole recovery is by Laurent coefficients rather than the polynomial interpolation in R2. No new unproved external result is invoked.