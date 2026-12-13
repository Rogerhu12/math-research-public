# R3167 — One fixed ordinary weight-two quotient and a norm-compatible Heegner point for all the genuine inverse-weight characters

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-fixed-ordinary-weight-two-quotient-and-a-norm-compatible-heegner-point-for-all-the-genuine-inverse-weight-characters.md)。以下保留全部证明正文。

# One fixed ordinary weight-two quotient and a norm-compatible Heegner point for all the genuine inverse-weight characters

Fix a sufficiently large split study prime $p=\pi\bar\pi$ on the strong old ray, the embedding at $\pi$, and $K=\mathbf Q(\sqrt{-3})$. Write $\psi_B((\beta))=\epsilon_B(\beta)\beta$, $\psi_C=\psi_B\Omega^{-1}$. Let $\Phi$ be the tame holomorphic inverse-weight character for the numerator in [the actual point construction](../notes/2026-12-13-the-actual-ordinary-point-quotient-is-nonzero-at-every-inverse-weight-wild-character-by-a-holomorphic-rank-one-cm-point.md). There is a single ordinary weight-two modular quotient, fixed as the wild conductor varies, on which a bounded norm-compatible system of CM points has nonzero projection onto every finite wild twist $\Phi\chi$, including the trivial character.

## The choice of the ramified side

Define the inducing and toric characters by
$$
 \xi((\beta))=\Omega^{-1}((\beta))\beta\,\omega_p(\beta)^{-1},\qquad
 \Lambda((\beta))=\epsilon_B(\beta)\,\omega_p(\bar\beta)^{-1}.          \tag{1}
$$
The first has infinity type $(1,0)$ and the second has finite order. The formulas are independent of the generator: on an old global unit $u$, $\omega_p(u)=u$, $\bar u=u^{-1}$ and $\epsilon_B(u)=u^{-1}$. On rational positive scalars the finite character $\Lambda$ agrees with the central character of $f=\theta(\xi)$, including the quadratic character $\chi_K$ from induction. At the study prime $\xi$ is tamely ramified only at $\pi$. Consequently the unique root in the local Hecke $L$-factor is $\alpha=\xi(\bar{\mathfrak p})$, a $p$-adic unit. The newform $f$ is ordinary of level with $p$-exponent one and can be realized on a fixed $\Gamma_1$ modular quotient for this $p$.

The two base-change factors in $L(f/K,\Lambda^{-1}\chi,s)$ are
$$
              \xi\Lambda^{-1}\chi=\Phi\chi,\qquad
              \xi^c\Lambda^{-1}\chi=\bar\psi_C\chi .                    \tag{2}
$$
Here $c$ conjugates the ideals. In fact the first finite factor at $p$ is $\omega_p(\bar\beta/\beta)$ whereas the second cancels completely there before inserting $\chi$. In the first factor the old multiplier is $\Omega^{-1}\epsilon_B^{-1}$; in the second it is $\Omega\epsilon_B^{-1}$. Hence (2) recovers the specified genuine holomorphic character and the rank-zero curve $C$. The first has a simple zero for every finite wild angular label, with possible inversion of the name of $\chi$ relative to the transverse coordinate. The second has nonzero central value at every finite wild label. Indeed the reference anticyclotomic Katz series for $C$ is a unit by [the common-period Katz comparison](../notes/2026-12-13-the-true-inverse-weight-cm-point-logarithms-measure-exactly-half-the-anticyclotomic-katz-lambda-invariant.md); its critical interpolation at any ramified finite angular character uses a nonzero Gauss factor and its old primitive factors. Conjugating ideals or inverting the finite label covers the displayed orientation. At the trivial label use $L(\psi_C,1)\ne0$. Thus the Rankin central derivative is nonzero at all these labels.

## An oriented local path with ordinary trace

Identify the split torus at $p$ with the diagonal torus, and use $d(v)=\operatorname{diag}(v,1)$ and upper unipotents $n(x)$. Use the newvector subgroup with lower-right entry $1\bmod p$. At conductor exponent $b\ge1$ take the finite local marking
$$
           g_b=n(1)d(p^b)=
                    \begin{pmatrix}p^b&1\\0&1\end{pmatrix}.
$$
Its toric unit stabilizer has $t_1\equiv t_2\bmod p^b$, with the additional tame condition $t_2\equiv1\bmod p$ for the generator marking. The $p$-power part of the class-field quotient is exactly the anticyclotomic principal-unit quotient of order $p^{b-1}$. The remaining ray and old marking characters are prime-to-$p$ after the fixed old exclusions. This follows also directly from the split local units modulo diagonal principal units, class number one, and the prime-to-$p$ global units.

Between $b$ and $b+1$ the new toric conjugates are represented by $d(v)$ with $v=1+ip^b$, $i\bmod p$. One has the exact double-coset formula
$$
 g_b^{-1}d(v)g_{b+1}
       =\begin{pmatrix}p&i\\0&1\end{pmatrix}d(v).
$$
The last factor fixes the newvector structure. The $p$ displayed matrices are the right coset representatives in the double coset of $d(p)$, hence the trace of the deeper divisor is the $U_p$ correspondence on the preceding divisor. Its arithmetic eigenvalue on $f$ is $\alpha$: in the Whittaker newvector, summing the right translates evaluates at the identity as $pW(d(p))$, which is the unnormalized weight-two coefficient $\alpha$. In particular this trace does not divide the points by $p$.

The same path is a nonzero local toric test for every primitive label of conductor $p^b$, $b\ge2$. Indeed $g_b=d(p^b)n(p^{-b})$. Left toric translation only introduces a nonzero character factor. For the remaining Whittaker integral the phase is the additive character of conductor zero evaluated on $tp^{-b}$. On the unit coordinate the newvector is constant, and for $v_p(t)\ge0$ its diagonal values are scalar on each unit shell, with zero values at negative valuations. The unit character being integrated has exact conductor $p^b$, also after its fixed tame twist. The shell of valuation zero gives its primitive Gauss integral, which is nonzero; every positive shell vanishes by conductor. For the trivial wild label use $b=1$. If the unit character is nontrivial tame, the same primitive Gauss argument applies. In the unramified case the valuation-zero shell contributes $-1/(p-1)$ with unit-group volume one. The positive shells sum to $c/(1-c)$, where $|c|_{\mathbf C}=p^{-1/2}$ in unitary Whittaker normalization. Their sum could vanish only for $c=1/p$, which has a different absolute value. This checks the local test including the orientation giving the ordinary eigenvalue.

## Global points at every depth

Away from $p$, use spherical tests at the good unramified places and choose old toric tests once for the fixed form. The pure wild anticyclotomic character is trivial on the old nonsplit local tori, so their tests and local functionals are independent of $b$. At $2,5$ the inducing $\xi$ is unramified there and the principal series is distinguished on the split quaternion algebra; a translated old vector may be used for a ramified toric character. At infinity the finite toric character is in the Heegner-point case. Since the total Rankin sign is minus and the study prime is split, the only remaining old place $3$ must also be distinguished on the split algebra, by the local sign criterion and the product of the signs. One may therefore use a modular curve with fixed additional old marking. Linear combinations of old Hecke translates realize the required nonzero local test.

Take the CM divisor at these old tests and local marking $g_b$, and pass to the abelian quotient for $f$. To work in degree zero one may first apply $T_\ell-(\ell+1)$ for one good rational prime inert in $K$, away from the levels. This kills the degree and acts on the quotient by the nonzero scalar $-(\ell+1)$ since $a_\ell(f)=0$. It commutes with the vertical trace. Project the tame ray components by the finite toric character in (1) in the common geometric convention. Equivalently one can first work over a fixed prime-to-$p$ marked ray extension and use its tame idempotent, taking the corresponding character twist on descent. The character is trivial on each successive order-$p$ trace kernel. For a single fixed integral realization of this quotient and tame projection, clearing any fixed denominator at the old tests is independent of $b$.

Denote the resulting point at depth $b$ by $P_b$. The preceding computation gives $\operatorname{Tr}_{b+1/b}P_{b+1}=\alpha P_b$. Hence $\alpha^{-b} P_b$ gives a bounded norm-compatible sequence in the completed point lattices. For a character $\chi$ of order $p^j$ use $b=j+1$, including $j=0$. The Gross–Zagier formula gives a nontorsion projection at this character, since the global derivative in (2) and all the local tests are nonzero. The second component has coefficient rank zero, so the nonzero point is in the holomorphic component $\Phi\chi$. It survives the ordinary normalization and the fixed old degree correction. [Yuan–Zhang–Zhang, Theorem 1.2](https://press.princeton.edu/books/hardcover/9780691155913/the-gross-zagier-formula-on-shimura-curves)

In particular this produces nonzero global norm-compatible points on a single ordinary modular quotient throughout the true inverse-weight family. Identifying their integral indices, or their individual normalized logarithms with the earlier point reading on different modular quotients, requires a further comparison. Nontorsion at these primitive characters alone gives no primitivity at the original central weight.
