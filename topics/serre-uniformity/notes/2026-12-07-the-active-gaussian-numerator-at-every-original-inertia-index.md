# The Gaussian numerator at every original inertia index

Let $E/\mathbf Q$ be non-CM and let $p>37$ be an exceptional prime with original nonsplit Cartan quotient $K=\mathbf Q(i)$. Write $J=j(E)$ and put
$$
 U=\prod_{\substack{q\ge5\\v_qJ>0,\;3\nmid v_qJ}}q,\qquad
 P=U/p^{\mathbf1_{p\mid U}},\qquad b=\tfrac43 e^{2/3}.
$$
Thus $U$ is defined from the numerator of the reduced fraction for $J$. No condition is imposed on the denominator, the two-division sign, or the index of the image of $I_p$. For every $\epsilon>0$ one has the following dichotomy.
- If $U=1$, then $E[p]$ is isomorphic over $\mathbf Q$ to the $p$-torsion of a rational quartic twist of $y^2=x^3-x$. The true two-division sign field $k$ satisfies $|\operatorname{disc}(k)|\gg p^{4+\eta}$ for an absolute $\eta>0$.
- If $U>1$, then
$$
       U\gg_\epsilon p^{b-\epsilon},\qquad
       P\gg_\epsilon p^{b-\mathbf1_{p\mid U}-\epsilon}.       \tag{1}
$$
Every prime dividing $P$ divides the prime-to-$p$ ring-class conductor $f$ of the actual two-division cubic character over its sign field, whenever that character is defined. In particular throughout the imaginary-sign setting of the bare two-division period, independently of the local behavior at $2$,
$$
       \sqrt{|\operatorname{disc}(k)|}\,f
                  \gg_\epsilon p^{b-1-\epsilon},\qquad
                  b-1=1.5969787214\ldots .                    \tag{2}
$$

The first alternative is R1332. R229 Theorem 229.1 supplies the general estimate for a cubic Hecke character. R232 used it for the original inertia image $C^3$. The additional step giving (1) at either inertia index is to compute the conductor of the same Gaussian character from the entire numerator, including $p$ when it is active. R2042 treats all-depth products which also see noncubic pole orders. [R229 §1](../results/R229-cubic-hecke-burgess-and-stronger-conductor-growth.md), [R232 §1](../results/R232-quadratic-trace-field-and-linear-prime-obstruction.md), [R1332 (GQ.1)–(GQ.2)](../results/R1332-original-Gaussian-cubic-difference-removal-and-variable-sign-witness.md), [R2042](../results/R2042-cubic-resolvent-and-all-depths-for-every-non-eisenstein-original-quotient.md).

## The conductor of the prescribed cubic character

Take the original oriented Cartan character $\lambda$ and the matching CM character $\psi$ for $A:y^2=x^3-x$. The single global orientation of R21 gives $\nu=\lambda/\psi$, $\nu^{12}=\nu^{p+1}=1$ and $\nu^c=\nu^{-1}$. Use $\chi=\nu^4$, with its Teichmüller values. The prime $p$ is inert in the Gaussian field. [R21, Theorem B](../results/R21-twelfth-power-signature-and-cm-twists.md).

For $q\ge5$, $q\ne p$, the Gaussian field and $A$ are unramified at $q$. If $v_qJ<0$, the normalizer has order prime to $p$, so the potentially multiplicative inertia at most contributes the scalar sign. If $v_qJ\ge0$, the actual semistability defect is $e_q=12/\gcd(12,v_q\Delta_{\min})$. Its cyclic inertia acts faithfully on the prime-to-$q$ Tate module and on $E[p]$, since $p>37$ and $e_q\mid12$. The identity $v_qJ=3v_q(c_4)-v_q\Delta_{\min}$ shows that the order-three part occurs precisely when $q\mid U$. Passing to $G_K$ preserves the inertia group, and both Cartan coordinates retain order three on this subgroup. Thus $\chi$ is ramified exactly at the primes over $q\mid P$, of conductor exponent one. The order-three subgroup also injects into $\mathrm{GL}_2(\mathbf F_2)$, since the kernel of reduction on the $2$-adic Tate module is pro-$2$. Its image is a three-cycle, whose action on the sign field is trivial. In particular $H=\mathbf Q(E[2])$ ramifies over $k$ at $q$: in either splitting behavior in $k$ every prime over $q$ sees the same order-three inertia. This proves $P\mid f$.

At $p$, set $T=p^2-1$, $\delta=v_p\Delta_{\min}$. For some $j\in\{0,1\}$ we have
$$
 \lambda|_{I_p}=\omega_2^{p^j(1-\delta T/12)},\qquad
 \psi|_{I_p}=\omega_2^{p^j}.
$$
For the first equality use R294 (294.4)–(294.5). Good supersingular reduction of $A$ gives the two possible exponents $1,p$ on the right of the second equality. To identify the same $j$, take twelfth powers on the **whole** $I_p$: $\lambda^{12}=\psi^{12}$ there, and $\omega_2^{12}$ and $\omega_2^{12p}$ are distinct since $\omega_2^{p-1}$ has order $p+1>12$. Consequently
$$
            \chi|_{I_p}=\omega_2^{-p^j\delta T/3}.
$$
It has exact order three just when $3\nmid\delta$, equivalently $3\nmid v_pJ$. The original $J$ is $p$-integral; the conductor exponent here is therefore $\mathbf1_{p\mid U}$. This also covers $p$-adic contact with $1728$ and the full Cartan inertia case. [R294, Theorem 294.1](../results/R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md).

At $2$, the Gaussian field is ramified with residue field $\mathbf F_2$, so its local units have no cubic quotient. At $3$ it is unramified and $(1+3\mathcal O)^3=1+9\mathcal O$ by the local logarithm. For the exact conductor ideal $\mathfrak f_\chi$ these calculations give
$$
             U\mathcal O_K\mid\mathfrak f_\chi\mid9U\mathcal O_K .
$$
In particular $\chi=1$ implies $U=1$. Conversely if $U=1$, R1332 §§1–2 tests the only possible nontrivial cubic character of conductor dividing $9\mathcal O_K$ at $(1+2i)$ and rules it out for every $p>37$. R1332 then gives the stated quartic twist and its two-division discriminant bound. If $p\equiv7\bmod12$, the relation $\nu^{p+1}=1$ already forces $\nu^4=1$.

## Applying the fixed-field estimate

Suppose $U>1$. Put $\mathcal Q=\max(3,4N\mathfrak f_\chi)\ll U^2$. Take all primes over $2,3$ and the support of $\mathfrak f_\chi$ as the excluded set of R229. The product of their norms is $\ll\mathcal Q$, so a fixed exponent in R229 (229.2) suffices. The cubic character is anticyclotomic. Its value at an unramified prime fixed by complex conjugation equals its inverse, hence is one. R229 Theorem 229.1 therefore gives a split rational prime $q\ge5$ and an unramified $\mathfrak q\mid q$ such that
$$
          \chi(\mathfrak q)\ne1,\qquad
          q\ll_\epsilon \mathcal Q^{3/(8e^{2/3})+\epsilon}.
$$
In particular $q\ne p$. No factor $p$ has been inserted into the analytic conductor when $p\nmid U$.

For $q\ge p-1$ we already have $p\le 2q$. Otherwise the original pole congruence $q\equiv\pm1\bmod p$ excludes potentially multiplicative reduction. Take an arithmetic Frobenius lift at $\mathfrak q$. The good-reduction extension may be taken totally ramified preserving that lift: modulo the kernel of geometric inertia on the auxiliary Tate module, the closed subgroup generated by the lift projects isomorphically to the unramified quotient $\widehat{\mathbf Z}$, with finite index. Its open inverse image cuts out such an extension. Thus the same lift has an actual integer trace $a$ on the good special fiber over $\mathbf F_q$, $|a|\le2\sqrt q$. On $A$ take the Gaussian CM eigenvalue $\alpha=m+ni$ of norm $q$. For $\zeta$ the lift of $\nu$ at this Frobenius, $\zeta^4\ne1$ and
$$
             a\equiv t=\zeta\alpha+\zeta^{-1}\bar\alpha
                   \pmod{\mathfrak P},\qquad \mathfrak P\mid p .
$$
Both $m$ and $n$ are nonzero. R232 §3 computes $t=\pm m\pm n\sqrt3$ or $t=\pm n\pm m\sqrt3$. Hence the nonzero integer $N_{\mathbf Q(\sqrt3)/\mathbf Q}(a-t)$ is divisible by $p$. Each of its real factors is bounded by $4\sqrt q$, giving $p\le16q$ (the sharper $9q$ of R232 works as well). Good or additive reduction at a new prime is allowed; both traces use the specified Frobenius and the same residue field. [R232 §§1–3](../results/R232-quadratic-trace-field-and-linear-prime-obstruction.md).

Combining the bounds for $p,q,\mathcal Q$ and rescaling the arbitrary exponent loss gives (1). If $U=1$, the discriminant bound from R1332 already gives a stronger inequality than (2); if $U>1$, use $P\mid f$ in (1). In particular neither Gaussian integrality window of the bare two-division period gives additional original exclusions. Its one- and two-parity arguments still give the asserted spectral tests, including the local genus-character comparison at dyadic discriminant exponent two.
