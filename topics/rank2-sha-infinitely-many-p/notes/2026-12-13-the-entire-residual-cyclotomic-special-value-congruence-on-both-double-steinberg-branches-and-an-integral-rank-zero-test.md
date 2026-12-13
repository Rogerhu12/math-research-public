# The entire residual cyclotomic special-value congruence on both double Steinberg branches and an integral rank-zero test

Let $E:y^2=x^3+225$ and use a split study prime $p>5$ and the pair $q,r$ from the [double Steinberg theorem](2026-12-13-the-original-residual-tate-shafarevich-group-alone-on-a-doubly-level-raised-factor-with-primitive-monodromy-at-both-steinberg-places.md). Choose $q$ for which both monodromies are primitive. Write $g_+,g_-$ for the two newforms, with $U_q=+1$ and $U_r=\pm1$. Their coefficient DVRs have residue field $k=\mathbf F_p$. Use the cyclotomic $\mathbf Z_p$-extension of $\mathbf Q$, its group $\Gamma$, the component trivial on the Teichmüller group, and primitive ordinary $p$-adic $L$-functions $\mathcal L_E,\mathcal L_+,\mathcal L_-$ with canonical plus periods. Write $\gamma$ for a generator, $T=\gamma-1$, and $x_v$ for the inverse Frobenius element $x_v=[\operatorname{Frob}_v]^{-1}\in\Gamma$. All reductions below use the coefficient maximal ideal of the form in question.

There are constants $c_+,c_-\in k^\times$ such that in $k[[\Gamma]]$ one has
$$
 \overline{\mathcal L}_+
   =c_+(1-x_q)(1-x_r)\overline{\mathcal L}_E,\qquad
 \overline{\mathcal L}_-
   =c_-(1-x_q)(1+x_r)\overline{\mathcal L}_E.                       \tag{1}
$$
Put $m_q=p^{v_p(q^{p-1}-1)-1}$. Unconditionally,
$$
 \overline{\mathcal L}_+\in (T^{m_q+3}),\qquad
 \overline{\mathcal L}_-\in (T^{m_q+2}).                               \tag{2}
$$
If the old cyclotomic $\mu$ vanishes, all three primitive cyclotomic main conjectures hold integrally and
$$
 \lambda_+=\lambda_E+m_q+1,\qquad \lambda_-=\lambda_E+m_q.             \tag{3}
$$
Here either the analytic or the algebraic definition gives the same $\lambda$. A certificate of this one old $\mu$-condition can come from any one of the branches for any allowed pair at the same study prime.

Under that $\mu$-condition, for every such pair with $L(g_+,1)\ne0$ the entire finite-size formula is
$$
 v_\lambda\!\left(\frac{L(g_+,1)}{-2\pi i\,\Omega_{g_+}^+}\right)
 =2+\operatorname{length}_{O}\operatorname{Sel}_{\lambda^\infty}
                      (B_{q,r}^+/\mathbf Q),                            \tag{4}
$$
using Skinner's canonical-period convention and the normalization $v_\lambda(\lambda)=1$. The right hand side is even. In particular a finite left hand side at most three forces the entire original $\Sha(E/\mathbf Q)[p^\infty]$ to vanish. More generally, writing $d_p=\dim_k\Sha(E/\mathbf Q)[p]$, every finite left hand side is at least $2+d_p$. This bound applies simultaneously for every positive branch of the packet with the two primitive monodromies. Its hypotheses concern the untwisted central value and the true cyclotomic branch of the old form.

## Comparison in the residue group ring

The residual representation is absolutely irreducible. Over the CM field the split Cartan gives distinct characters interchanged by conjugation. At $p$ the ordinary and complementary inertia characters are $1$ and $\omega$ and hence distinct. The same residual ordinary stabilization therefore works for every form under consideration. The newforms are good ordinary at $p$ since the old ordinary eigenvalue stays nonzero modulo the coefficient prime. These are precisely the residual hypotheses in Emerton, Pollack and Weston.

Apply their canonical-period comparison, Corollary 3.6.3, after removing Euler factors at $q,r$. Both branches and the minimal form have the same specialization at their common residual Hecke point. The comparison unit belongs to the branch coefficient algebra. After evaluation and reduction it is a scalar, independent of the cyclotomic variable. In the conventions of (1), the good Euler polynomial evaluated on the trivial Teichmüller branch at $v$ is
$$
 1-a_v v^{-1}x_v+v^{-1}x_v^2 .
$$
The Steinberg polynomial is $1-U_v v^{-1}x_v$. At both $q$ and $r$ the residual eigenvalues on the old representation are $1,v$, with $r=-1$ in $k$. Dividing the residual old polynomial by the positive Steinberg polynomial therefore leaves $1-x_v$. Division by the negative Steinberg polynomial at $r$ leaves $1+x_r$. The other polynomial factors cancel in the domain $k[[T]]$. If the common level comparison uses extra deleted primes, their equal residual factors cancel as well. At the original additive bad primes the inertia invariants are zero on these fixed old local types. This proves (1) even when all three series reduce to zero. The congruence is an equality of measures modulo the coefficient prime and descends to every finite cyclotomic group ring.

For a rational prime $v\ne p$, the exponent of $x_v$ in the chosen generator has valuation $v_p(v^{p-1}-1)-1$. Thus $1-x_v$ has exactly $T$-order $p^{v_p(v^{p-1}-1)-1}$ in characteristic $p$. At $r$ this order is one since $p\Vert r+1$, and $1+x_r$ is a unit. To see $T^2\mid\mathcal L_E$ integrally, restrict the two rational Mordell–Weil directions to the cyclotomic extension. The residual division image has prime-to-$p$ order and its representation is irreducible. Consequently $E[p^\infty](\mathbf Q_\infty)=0$ and restriction on global cohomology is injective. The invariant ordinary Selmer group has corank at least two. The dual cyclotomic Selmer module specialized at $T=0$ has rank at least two, so its characteristic series has $T$-order at least two. Rubin's CM main conjecture identifies this characteristic ideal with $(\mathcal L_E)$ at these ordinary primes, up to the fixed period choices, which are units outside finitely many $p$. This gives (2). Formula (1) gives (3) on the analytic side when the old series is nonzero modulo $p$.

## Integral transfer and canonical finite specialization

Theorem 5.1.3 and Corollary 5.1.4 of Emerton–Pollack–Weston transfer the primitive integral main conjecture to all the $p$-stabilized lifts of this residual representation on the given Teichmüller component if one lift satisfies the integral main conjecture and has both $\mu$-invariants zero. Rubin provides the equality of characteristic ideals on $E$, so a single cyclotomic analytic $\mu=0$ supplies both vanishings. Their Theorem 3.7.5 or (1) allows one to test the analytic hypothesis on a new branch. This is a comparison across distinct Hida branches. Theorem 5.1.2 over the coefficient algebra with $p$ inverted by itself does not compare integral lengths.

For the passage to $\mathbf Q$, use the proof of Skinner, §3.2, with the integral equality of characteristic ideals just supplied. The needed surjectivity and absence of finite cyclotomic dual submodules follow from his Propositions 2.3.2–2.3.3 under residual irreducibility and cotorsion. In the good ordinary case the unit Frobenius root $\alpha_p$ is different from 1 by the complex Weil bound at $p$. Equations (3-2-3) through (3-2-6) cancel the two factors of $1-\alpha_p$ in specialization and local control. This works also if $1-\alpha_p$ is a nonunit. The remaining finite factors are exactly the product of the rational local Tamagawa factors away from $p$. The double Steinberg theorem gives length one at each of $q,r$ on the positive branch and zero at the old bad places. The Bloch–Kato Selmer group on the weight-two representation is the usual group on its modular abelian variety. The irreducible residual representation has no global invariants. Its usual finite Selmer group is therefore the $\lambda$-torsion of the usual discrete Selmer group. The former is $\Sha(E/\mathbf Q)[p]$ by the double Steinberg theorem. This proves (4) and the generator bound.

For completeness, in finite rank-zero specialization this Selmer group carries the perfect alternating Flach pairing. Indeed the free rank-two lattice has its determinant pairing to $O(1)$, and the determinant character is the cyclotomic character. Composing with the trace times a generator of the inverse different gives a perfect pairing of the underlying integral lattices. The Bloch–Kato local conditions are the orthogonal dual conditions. The radical of the global pairing is the divisible subgroup, which vanishes here. The pairing is alternating since $p$ is odd. Its order is therefore a square, and since the residue field is $\mathbf F_p$ its $O$-length is even. Thus a valuation at most three in (4) must be two. Vanishing of the original $p$-torsion forces vanishing of the entire original $p$-primary group.

## A finite old-form certificate and the remaining special-value question

One may test $\mu_E=0$ without using either new central value. Let $[a/p^n]^+_E$ be the usual rational plus modular symbol of $E$. For $a$ a unit and $n\ge1$ put
$$
 S_n(a)=\sum_{u\in\mu_{p-1}}[ua/p^n]^+_E ,
$$
where the numerators are read modulo $p^n$. Discard the finitely many primes of the fixed period and symbol denominators. Then
$$
       \mu_E=0\quad\Longleftrightarrow\quad
       S_n(a)\not\equiv0\pmod p
       \text{ for some } n,a.                                           \tag{5}
$$
In fact the ordinary modular-symbol measure on a wild class, up to an overall unit, is $\alpha_p^{-n}(S_n(a)-\alpha_p^{-1}S_{n-1}(a))$. The previous-level term at the bottom is a multiple of $[0]^+_E=0$. This last equality also follows by interpolating $\mathcal L_E(0)=0$ and using $\alpha_p\ne1$. Thus vanishing of all stabilized rows modulo $p$ is equivalent by induction to vanishing of all the raw rows. A second equivalent certificate is $v_\lambda(\mathcal L_g(\chi))<1$ for some finite wild cyclotomic character on any one branch, with valuation extended from its coefficient DVR. Indeed if an integral series has unit content, its Weierstrass degree is finite and evaluation at roots of unity of sufficiently large order has valuation tending to zero. Conversely a series divisible by the coefficient uniformizer cannot have such an evaluation.

The finite certificate in (5) concerns the rational norm cyclotomic family. The one-place CM distribution and its first or second elliptic derivatives concern a different variable. An old CM theta series also has zero characteristic-zero monodromy at both auxiliary primes, whereas $g_+$ has nonzero monodromy at each. Neither a comparison of these local representations nor the residual measure congruence identifies the characteristic-zero new central value with an old elliptic derivative. The first version of Chakravarthy's preprint on ordinary cyclotomic $\mu$ advertised a stronger result than its revised version, whose theorem states $\mu\le1$ for all but finitely many ordinary $p$. That bound does not supply (5). An unconditional source of the requisite pair consisting of a cyclotomic unit-content certificate and a central value of length at most three at infinitely many study primes remains missing.

## Sources

- M. Emerton, R. Pollack and T. Weston, *Variation of Iwasawa invariants in Hida families*, Invent. Math. 163 (2006), Corollaries 3.6.3 and 5.1.4 and Theorems 3.7.5 and 5.1.3. [Author's text](https://www.math.uchicago.edu/~emerton/pdffiles/iwasawa.pdf).
- K. Rubin, *The “main conjectures” of Iwasawa theory for imaginary quadratic fields*, Invent. Math. 103 (1991), 25–68. The cyclotomic ordinary specialization is also described in the introduction to [R. Pollack and K. Rubin, Ann. of Math. 159 (2004)](https://www.math.uci.edu/~krubin/preprints/pollack-rubin.pdf).
- C. Skinner, *Multiplicative reduction and the cyclotomic main conjecture for GL2*, Pacific J. Math. 283 (2016), §2.3 and §3.2. [Published text](https://msp.org/pjm/2016/283-1/pjm-v283-n1-p10-s.pdf).
- M. Flach, *A generalisation of the Cassels–Tate pairing*, J. reine angew. Math. 412 (1990), 113–127, Theorems 1 and 2.
- A. Chakravarthy, *The Iwasawa $\mu$-invariants of elliptic curves over $\mathbf Q$*, [revised text, arXiv:2408.07826v2](https://arxiv.org/pdf/2408.07826v2). This version comparison is bibliographical and is not needed in the proof.
