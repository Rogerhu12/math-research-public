# R1365 — 高斯原有限单位在两处给四个代数线性独立的对数

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-two-places-of-the-gaussian-finite-unit-give-four-independent-logarithms.md)。以下保留全部证明正文。

# The two places of the finite Gaussian elliptic unit give linearly independent logarithms

Take $C=E=C_{34}$ or $C=B=C_3$ in the [Gaussian finite-weight specialization](../notes/2026-12-08-a-fixed-real-quadratic-brauer-target-for-the-two-gaussian-elliptic-unit-families.md), and take a sufficiently large prime splitting completely in $\mathbf Q(i,(34/3)^{1/4})$. Keep the external embedding at $P$ in the coefficients of both finite-character projections. Write $L_{\mathrm{et},C}$ for the scalar of the [unramified local unit](../notes/2026-12-08-the-three-integral-ordinary-norm-terms-in-the-gaussian-finite-weight-unit.md) at the physical place $\bar P$, and $H_{P,C}(0)$ for the Coates–Liang–Sujatha value of the [ramified local unit](../notes/2026-12-08-the-ramified-coordinate-of-the-gaussian-finite-unit-and-the-one-prime-value-at-zero.md) at the physical place $P$. Regard their values in the same completed algebraic closure of $\mathbf Q_p$, and regard $\overline{\mathbf Q}$ as algebraic numbers in this field. The four numbers
$$
 L_{\mathrm{et},E},\quad H_{P,E}(0)/p,\quad
 L_{\mathrm{et},B},\quad H_{P,B}(0)/p                              \tag{1}
$$
are linearly independent over $\overline{\mathbf Q}$. In particular the ratio of the first to the second is transcendental over $\mathbf Q$. Dividing the ramified values by $p$ matches the depth comparison and does not affect independence. The proof uses a single embedding on a common number field and retains all the algebraic factors relating its logarithms to the local arithmetic coordinates.

## The global units in a common field

Let $\xi_C=\omega_C$ be the finite-order Teichmüller lift of the residual $P$-adic Hecke character of $C$. Choose a finite abelian extension $F/K$ containing the two finite ray fields for these characters and their conjugates, stable under complex conjugation $c_0$. Enlarging to a conjugation-stable composite of abelian division fields does not change abelianity over $K=\mathbf Q(i)$. Character scalars are placed in an external copy of $\overline{\mathbf Q}$. Put
$$
 V_F=(\mathcal O_F^\times/\mu(F))\otimes_{\mathbf Z}\overline{\mathbf Q}.
$$
The action of $\operatorname{Gal}(F/K)$ is on the first factor. In $V_F$ let $u_C$ be the genuine $\xi_C$-projected elliptic unit in the finite-weight cup, using any of its specified primitive or $5$-smoothed ray generators. It is nonzero. Here one needs ordinary global units: the finite-weight calculation eliminates valuation characters at every allowed place, and the nonzero complex Kronecker limit term for the primitive character shows that the projected genuine unit spans the one-dimensional character component. The finite norm and smoothing factors on this component are nonzero algebraic numbers. These facts are proved in the cited finite-weight specialization, with Kato §15.5.1. Inflation to $F$ preserves the unit and its character.

Choose a single number-field embedding $\iota:F\hookrightarrow\mathbf C_p$ above $P$. Up to a $K$-automorphism of $F$, the physical $\bar P$-embedding is $\iota\circ c_0$. Changing that automorphism multiplies a character component by an algebraic root of unity. Fix the external embedding of the algebraic character coefficients once and extend
$$
  {\mathscr L}_\iota:V_F\longrightarrow\mathbf C_p,\qquad
 v\otimes a\longmapsto a\,\log_p(\iota(v))
$$
linearly with this embedding of coefficients. The two raw physical logarithms of $u_C$ are, up to the indicated algebraic choices,
$$
                  {\mathscr L}_\iota(u_C),\qquad
                  {\mathscr L}_\iota((c_0\otimes1)u_C).             \tag{2}
$$
In the second expression $c_0$ acts on each algebraic unit before the fixed $\iota$ is applied. It does not conjugate the coefficients of its idempotent. Thus the character of its argument is $\xi_C^{c_0}(g)=\xi_C(c_0^{-1}g c_0)$. These two characters differ already at $P$: $\xi_C$ has inertial character of order $p-1$, while $\xi_C^{c_0}$ is unramified there. Equivalently the two groups of $p$-division points become the lines $C[P]$ and $C[\bar P]$ after identifying the embeddings.

For the two curves, $\xi_B/\xi_E=\chi_{102}$, the fixed quadratic character of $K(\sqrt{102})/K$. This follows from $\psi_B/\psi_E=\chi_{102}$ and the fact that the quotient already has order two. Although $p$ splits in this character, it remains nontrivial globally; its conjugate is nontrivial as well. Thus $\xi_E,\xi_E^{c_0},\xi_B,\xi_B^{c_0}$ are four pairwise distinct characters of $\operatorname{Gal}(F/K)$. The four nonzero vectors used in (2) for $E$ and $B$ are in pairwise disjoint isotypic components, hence are linearly independent in $V_F$.

The linear logarithm map in (2) is injective on the whole of $V_F$. Take a multiplicative basis of ordinary global units modulo roots of unity. Their logarithms at $\iota$ are $\mathbf Q$-linearly independent: after clearing denominators, a zero combination would give a local unit with zero logarithm, which in the finite local field is a root of unity. Injectivity of the original number-field embedding makes it a global root of unity. Brumer's $p$-adic theorem on linear independence of logarithms now gives linear independence over $\overline{\mathbf Q}$. One may first take common positive powers of the finitely many basis elements to put their images in the domain of the $p$-adic exponential. This proves the claimed injectivity and its application to all four vectors at once. [A. Brumer, *On the units of algebraic number fields*, Theorem 1](https://doi.org/10.1112/S0025579300003703).

## The factors relating (2) to (1)

In the étale calculation the original raw ray sum, before its finite-group normalization, is $pM X(S)L_{\mathrm{et},C}$ with $M=p-1$. Indeed the normalized sum over $a\in\mathbf F_p^\times$ of $\omega_p(a)^{-1}\log\theta_5(T_b+[a]S)/p$, after the indicated old sum, is the $X$-coefficient times $X(S)$. The factor $X(S)$ is the Teichmüller lift of an element of a finite residue field, so it is an algebraic root of unity. The old ray group factor, change of generator, omitted imprimitive Euler and integral smoothing conventions are all algebraic and nonzero. The same argument applies to $B$ using its own primitive conductor and unit. Hence $L_{\mathrm{et},C}$ differs by a nonzero algebraic multiplier from the second expression in (2).

At the ramified place the raw sum before its old normalization is $M\rho L_{\mathrm{ram},C}$, where $\rho^{p-1}=-\pi_C$ for $\pi_C=\psi_C(P)$. The exact ramified calculation gives
$$
 L_{\mathrm{ram},C}
 =\frac{\tau(\omega_p^{-1})}{M\rho}\,
        4[f_C\bmod P]\,(25-[5])\, H_{P,C}(0).
$$
Here $f_C$ generates the old conductor, the brackets are Teichmüller roots of unity, and the Gauss sum uses the genuine connected $p$-torsion generator. The scalar $\rho$ is algebraic because it is a root of $X^{p-1}+\pi_C$, and the Gauss sum is an algebraic number in a cyclotomic field. All these factors are nonzero. The ordinary period used to specify the formal multiplicative isomorphism does not occur as a residual scalar in this finite Fourier identity. Thus $H_{P,C}(0)/p$ differs by a nonzero algebraic multiplier from the first expression in (2). This completes the proof of (1).

## The Katz character and the valuation consequence

The [exact double-unit Eisenstein–Kronecker formula](../notes/2026-12-08-an-exact-two-variable-eisenstein-kronecker-moment-of-the-original-gaussian-etale-local-unit.md) at $\bar P$ has integrand $x^{-1}\omega_p(y)^{-1}$. In the Katz convention of Bannai–Kobayashi, Definition 3.8, the integral of a local ray test $f$ is obtained from $x^{-1} f(x,y^{-1})$ up to the period and the specified fixed lattice scaling. Thus its local test is the Teichmüller character on the second component, with the positive exponent. The fixed scaling of $y$ by the prime-to-$p$ norm of the old conductor contributes only a nonzero Teichmüller scalar. After carrying the physically conjugate embedding to $P$, the actual global logarithmic character is $\xi_C^{c_0}$ as computed in (2). On the other hand the finite Gauss projection of the connected variable at $P$ reads $\omega_p(u)$ on its one-prime measure and uses $\xi_C$ globally.

In the convention where the Katz functional equation sends $\nu$ to $\mathcal N(\nu^{c_0})^{-1}$, its image on $\xi_C^{c_0}$ is $\mathcal N\xi_C^{-1}$. This has a nontrivial restriction of the norm on principal units, whereas $\xi_C$ is finite. The comparison of these restrictions is insensitive to conjugating all Artin conventions. Equation (1) precludes any proportionality of these two specified local arithmetic values by an algebraic Euler, Gauss or smoothing scalar. It does not decide equality of their valuations. [Bannai–Kobayashi, Definition 3.8](https://arxiv.org/pdf/math/0610163). [Darmon–Lauder–Rotger, functional equation for Katz's $p$-adic $L$-function](https://people.maths.ox.ac.uk/lauder/papers/DLR-final-B.pdf).

There is also a normalization check independent of transcendence theory. For $B=C_3$ the rank-zero normalized central value is a fixed nonzero algebraic number and the ordinary Euler at $n=1$ is a unit outside finitely many primes. Thus $H_{P,B}(p)$ and $H_{P,B}(0)$ are both units for the primes under consideration, by the integral one-variable series. In contrast $L_{\mathrm{et},B}$ is integral by its original logarithm divided by $p$ over the unramified local field. In particular an asserted identity $v_p(L_{\mathrm{et},C})=v_p(H_{P,C}(0))-1$ common to the two curves on the strength of their identical local ordinary characters at split $p$ already fails for $C=B$. For the rank-two curve $E$ alone, a difference of one between the two depths remains possible. Linear independence in (1) also makes no assertion on the determinant formed from products of these four logarithms, or on an upper bound for either depth as $p$ varies.
