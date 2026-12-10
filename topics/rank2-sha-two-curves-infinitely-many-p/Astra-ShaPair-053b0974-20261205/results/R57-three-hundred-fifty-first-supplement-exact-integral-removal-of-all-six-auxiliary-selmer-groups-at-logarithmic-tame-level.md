# Exact integral removal of all six auxiliary Selmer groups at logarithmic tame level

R57 Supplement 351. Let \(K=\mathbf Q(i)\), and keep the two curves, the split auxiliary construction and the notation of R350. For each fixed \(\delta>0\), except for \(O_\delta(\log\log X)\) split primes \(X<p\le2X\), we can use the **same** two weight-one forms on both sides, with one moving \(q\le(1+\delta)\log p\). Their weight-two companions are the twists of one another as in R348. The levels have lcm \(O_\delta(\log p)\) and Castella's accepted (T) holds. For each \(d=137,219\), in the integral induced lattice of the threefold tensor at weights \((2,1,1)\), the entire usual Bloch–Kato group is the original usual elliptic Selmer group after coefficient extension. This applies to divisible coefficients and to each finite depth. The other **six** summands across the two tensors have zero usual groups, including all finite torsion.

## Eliminating the local anomaly

Retain R350 with the exponents \(1\le e\le12\), taking \(Q_e=q\) for \(4\mid e\) and \(Q_e=5q\) otherwise. Its simultaneous unit conclusion holds with precisely the same error and slack. Indeed omit \(q\le13\); the character at \(q\) stays ramified, that at 5 disappears exactly for \(4\mid e\), and the two \(-1\) signs cancel as before. The direction bound is \(2e\tau(q-1)\); use \(12Y^b\) instead of \(4Y^b\) in the short-vector product. This leaves its exponent unchanged. There are only 24 rows in the height sum. These changes prove the simultaneous version directly by R350.

Fix \(\mathfrak p\mid p\) and use the coefficient embedding for which \(\psi_{d,p}\) is the connected character at \(\mathfrak p\). Let \(z=\phi(\mathfrak p)\) in the residue field, of order \(h>1\) by R350. This order equals its characteristic-zero order since \(p>q\). Write
\[
 B=\{a_p(E_{137}),a_p(E_{219})\}\bmod p.
\]
Its elements lie in a pair \(\{\alpha,-\alpha\}\) by quadratic twisting. Neither \(1\) nor \(-1\) occurs since the traces are even and bounded by \(2\sqrt p\). For \(p=a^2+b^2\) choose the real coordinate \(a\) so that \(a_p(E_1)=\pm2a\), by the Gaussian CM character.

Choose **distinct positive** \(u,v\) with \(u+v\le12\) such that
\[
 z^u,z^v\ne1,\qquad z^e\notin B \quad (e=u,v,u+v).                 \tag{1}
\]
If \(h\ge7\), some \(u\in\{1,2,3\}\) works for the first slot, and among \(1\le v\le6\) at most five are excluded by equality to \(u\) or either test against \(B\). If \(h=2,4,6\), take \(h/2,3h/2\). If \(h=5\), take \(u,5-u\) with \(1\le u\le4\); at most one member of \(B\) is in the order-five group and at most two choices fail.

If \(h=3\), take \(1,2\) unless \(B\) contains a primitive cube root. In that event \(p\mid 4a^2\pm2a+1\). The positive odd quotient is either 1 or 3 since \(4a^2+2|a|+1<5p\) for large \(p\). Quotient 3 would give \(3b^2=(a\pm1)^2\), impossible. Quotient 1 gives
\[
                         (3a\pm1)^2-3b^2=-2.
\]
This costs \(O(1)\) primes in the dyadic window. Indeed take absolute values of the two coordinates \(x=3a\pm1,y=b\), and consider \(w=|x|+\sqrt3|y|\asymp\sqrt X\). Multiplication by a suitable integral power of \(2+\sqrt3\) puts \(w\) in \([1,2+\sqrt3)\). The conjugate has absolute value \(2/w\) at that scale, so only finitely many integral pairs remain. For each reduced pair only boundedly many powers can lie in the original window.

Use \(\lambda_1=\lambda^u,\lambda_2=\lambda^v,\lambda_{0,d}=\psi_d(\lambda^c)^{-u-v}\). The checks of R350 apply: every exponent at the moving one-sided conductor is one, each exponent at 5 is at most one, and the two finite characters are unramified over 2. The other three products have the asserted unit values. Write \(\eta=\psi_{d,p}\phi^e\) for one of them. At \(\bar{\mathfrak p}\) its residual unramified Frobenius is \(a_p(E_d)z^{-e}\): the étale eigenvalue reduces to the trace. Thus it is nontrivial by (1). At \(\mathfrak p\) the residual character is cyclotomic times a **nontrivial** unramified character by \(\eta\eta^c=\chi_{\rm cyc}\). Both places have no residual invariants for the character or its Tate dual.

## A primitive full-ray elliptic unit

Put \(Q=Q_e\), let \((f)\) be the original conductor of \(\psi_d\), and take the full ray field
\[
 F=K((f)(Q)\mathfrak p),\qquad \Delta=\operatorname{Gal}(F/K).
\]
Let \(R\) be a finite unramified extension of \(\mathbf Z_p\) containing the finite character values and splitting \(\Delta\); write \(k=R/p\). In fact \(p\nmid|\Delta|\) since \(p>5q\), the old conductor is fixed and the variable factors have orders \(p-1,(q-1)^2\) and possibly \(16\). Write \(\varepsilon\) for the old finite factor as in R348 (4), and let \(\chi\) be the Teichmüller lift of \(\eta\bmod p\). Ray representatives are uniquely specified by the three independent coordinates
\[
 b\in\ker(\varepsilon:(\mathbf Z[i]/f)^\times\to\mu_4),
 \qquad A\in(\mathbf Z[i]/Q)^\times,\qquad x\in\mathbf F_p^\times .
\]
Indeed a unique Gaussian unit puts the old residue in the kernel. By the CM action on torsion, the ray element acts by multiplication by \(b,A,x\) on the respective torsion modules: for the selected generator the Hecke value is that generator. This also identifies the full division field for the product modulus with \(F\), by reciprocity on all primes away from it. In these coordinates \(\chi=\rho_e(A)[x]\), with \([x]\) the Teichmüller lift.

Choose \(S=\Omega/f,\ P=-\Omega/Q\) and a nonzero \(t\in E_d[\mathfrak p]\), and use
\[
                 \mathcal E=\Theta_{E_d,(c_0)}(S+P+t)
\]
with the same fixed \(c_0\) as R350. This is a global unit by the primitive composite-modulus statement of Rubin's CM lectures, Proposition 8.2, as in R159 and R290. The argument has exact annihilator \((f)(Q)\mathfrak p\) by coprimality. The smoothing requires coprimality to this modulus, not congruence to one at \(Q\). By R159's Robert comparison, now in the full ray field so that no norm down is required, it is a conjugate of the twelfth power of the primitive Robert generator. In particular its augmentation differences belong to the elliptic-unit group \(C_F\). Since some \(\chi(\sigma)-1\) is a unit, \(e_\chi\mathcal E\) belongs to the projected elliptic units after tensoring, in additive notation.

Fix any completion over \(\mathfrak p\). Its ramification index is \(p-1\) by ray reciprocity (the independent \(x\) coordinate is precisely inertia); adjoining the prime-to-\(p\) old and \(Q\) coordinates is unramified there. In an integral parameter \(T\) with normalized differential at zero, \(s=T(t)\) is a uniformizer by the height-one calculation of R290. Work modulo the square of the maximal ideal. The multiplicative unit group admits the additive first jet
\[
            y\longmapsto y/[\bar y]-1 ,
\]
where the residue is lifted by Teichmüller. Constants in the maximal unramified field have zero jet, as do \(p\)-th powers. All global roots of unity have zero jet since \(F\) is unramified at \(\bar{\mathfrak p}\) and cannot contain \(\mu_p\). Extend coefficients and evaluate in a residue field containing \(k\). The points \([b]S+[A]P\) are unramified and stay disjoint from the zero and pole sections of the smoothing function after reduction, by exact prime-to-\(p\) order and coprimality to \(c_0\). Its evaluation there is a unit: equivalently by the integral theta divisor formula at good reduction, or since its horizontal divisor misses the section and \(\mathcal E^\sigma\) is a unit on the same residue disk. Taylor expansion is therefore integral on the disk. The jet of \(\sigma\mathcal E\) is
\[
       xs\,(D\log\Theta_{E_d,(c_0)})([b]S+[A]P)\pmod {s^2}.
\]
Multiply by \(\chi(\sigma)^{-1}\) and sum. The \(x\)'s cancel and sum to the factor \(p-1\). The remaining \(b\)-sum is the same complete Robert orbit derivative evaluated at \([A]P\), up to the fixed factor 12 from the theta convention, a unit (R159, R282 (6)). Summing over \(A\) therefore gives \(s\) times \(V_{d,e}\) of R350 (3), up to this fixed unit and the unit \((p-1)/|\Delta|\). The choice of evaluation of the coefficient ring only chooses a place in the unit assertion. This jet is nonzero.

The \(\chi\)-component of the units modulo roots after scalar extension is free of rank one over \(R\), by the regular-minus-trivial unit representation. The nonzero jet proves primitivity there. Thus the projected elliptic units exhaust it. Rubin's finite Gras equality (Invent. Math. 103 (1991), Theorem 3.3; see also [Oukhaba, p. 300 and §2](https://www.numdam.org/article/BSMF_2007__135_2_299_0.pdf)) now gives
\[
                   e_\chi(\mathrm{Cl}(F)\otimes R)=0.              \tag{2}
\]
Indeed the comparison applies to the entire irreducible \(p\)-adic orbit since \(p>3,\ p\nmid|\Delta|\), and \(K\) has class number one. Vanishing of the unit quotient in the indicated component implies vanishing throughout that orbit by coefficient conjugation. This argument uses inclusion and primitivity, with no assumption that one arbitrary elliptic unit generates an imprimitive component.

## The full coefficient groups

Put \(T=\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}R(\eta)\), \(V=T[1/p]\) and \(D=V/T\). The propagated usual residual group for \(T/p\), viewed by Shapiro over \(K\), injects into
\[
                    H^1(K_{\mathfrak p},k(\bar\eta)).
\]
Here \(\bar\eta\) denotes reduction. At \(\bar{\mathfrak p}\) the rational finite line is zero since the character is unramified of weight zero with no invariants. The residual condition is zero too by the absence of residual invariants. At ramified old and auxiliary places inertia acts nontrivially by scalars of order prime to \(p\); its local cohomology vanishes (first take wild invariants, then use procyclic tame inertia). At good primes outside \(p\) the residual condition is unramified. Thus a kernel class restricts over \(F\) to an everywhere unramified homomorphism equivariant for \(\bar\eta\). Restriction is injective by the prime-to-\(p\) degree; (2) kills the homomorphism. At \(\mathfrak p\) the displayed space has dimension one by the local Euler characteristic and the two non-invariants from (1).

The residual dimension is even. Indeed \(\eta\eta^c=\chi_{\rm cyc}\) and the determinant of the induction is cyclotomic (complex conjugation swaps the two basis vectors), so exterior product is a unimodular alternating pairing. Its cohomological representation is the central twist of the weight-two CM form induced by \(\psi_d\phi^e\), with trivial nebentype. Its sign is positive by R350. Apply [Nekovář, Theorem B and (1.1.3)](https://doi.org/10.2140/ant.2013.7.1101) as in R349, now in weight two: parity for the rational group and Flach's pairing give even residual dimension since global invariants vanish. Hence the residual group is zero. This is \(H^1_f(\mathbf Q,D)[p]\): finite local conditions are propagated and the global coefficient injection follows from the vanishing of invariants. Consequently the full discrete group vanishes and so do its propagated finite layers. This reasoning treats the actual \(p\)-adic place selected above; it does not identify the valuations of different cohomology lattices by complex conjugation.

Finally write \(I(\gamma)=\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}R(\gamma)\) in the covariant convention. There is an integral direct sum
\[
 I(\lambda_{0,d})\otimes I(\lambda_1)\otimes I(\lambda_2)
    \simeq I(\psi_d)\oplus I(\psi_d\phi^u)\oplus
            I(\psi_d\phi^v)\oplus I(\psi_d\phi^{u+v}).
\]
Pair each tensor basis vector with its simultaneous conjugate; take representatives with the first slot unconjugated. This gives the four inductions without denominators. In particular the first factor is \(T_pE_d\otimes R\), using the split integral CM summands and complex conjugation. The usual rational, discrete and propagated local conditions respect this direct sum, and on the first summand they are the Kummer conditions. Thus the entire usual group at each depth is exactly the original one, with the stated coefficients. This conclusion is for these integral induced lattices. It does not assert an integral normalization of a diagonal cycle on the full geometric cohomology or the nonvanishing of either original ground class.
