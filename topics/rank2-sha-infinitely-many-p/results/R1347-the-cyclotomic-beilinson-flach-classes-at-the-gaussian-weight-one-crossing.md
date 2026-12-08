# R1347 — 高斯权一交点的原循环 Beilinson–Flach 类

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-cyclotomic-beilinson-flach-classes-at-the-gaussian-weight-one-crossing.md)。以下保留全部证明正文。

# The cyclotomic Beilinson–Flach classes at the Gaussian weight-one crossing

Keep the three curves
$$
 A:y^2=x^3-102x,\qquad E:y^2=x^3-34^2x,\qquad B:y^2=x^3-3^2x.
$$
Let $K=\mathbf Q(i)$, $D=K((34/3)^{1/4})$, and take a sufficiently large rational prime $p$ completely split in $D$. Let $L$ be a finite extension of $\mathbf Q_p$ containing the chosen coefficient and period scalars. Write $\Gamma=\operatorname{Gal}(\mathbf Q_\infty/\mathbf Q)$ for the cyclotomic $\mathbf Z_p$-extension, $\mathscr A=\mathcal O_L[[\Gamma]][1/p]$, $t=\gamma-1$ for a topological generator, and $R=\mathscr A_{(t)}$. All statements on vanishing order below are over this discrete valuation ring. The finite Teichmüller component is the one on which the cyclotomic variable $j$ of Kings–Loeffler–Zerbes evaluates at zero. Use the same compatible roots of unity in both Coleman maps. The self-dual representation of a curve $C$ is $V_C=T_p(C)\otimes L$.

The elementary descent and analytic calculation for this packet give two independent rational points on $E$, $L(B,1)\ne0$, and $A$ of analytic rank one. The present argument uses only the first two facts. The quartic character $\eta$ is normalized by $\psi_A\eta=\psi_B$ and $\psi_A\eta^{-1}=\psi_E$. Write $\rho=\operatorname{Ind}_{K}^{\mathbf Q}\eta$. Thus
$$
 V_A\otimes\rho \simeq V_E\oplus V_B
$$
over $\mathbf Q$, with the isomorphisms to the two fixed elliptic-curve representations chosen once. This follows by restricting to $K$, where $\eta^c=\eta^{-1}$ and the two conjugate pairs of one-dimensional characters are precisely the ones inducing $V_E,V_B$. At $p$ both characters of $\rho$ are trivial, but their distinct global $K$-lines still index the two CM branches of the ordinary weight-one crossing. Use the ordinary line on the first branch for which $F^-V_A\otimes F^+\rho$ is the negative local line of $V_E$. The other CM branch has $F^-V_A\otimes F^+\rho=F^-V_B$. We label the two lines by $+$ and $-$ in this order. This definition is also unambiguous in the contragredient convention for modular Galois representations. The three curves are isomorphic at $p$, with the relevant CM identifications already defined over $\mathbf Q_p$. Write $\alpha$ for their common unit root of $X^2-a_pX+p$. In particular $\alpha\ne1$, $\alpha^2\ne1$ and $\alpha^2\ne p$. The first two assertions follow from the complex absolute values $\sqrt p$ of the two algebraic roots.

## The statement

Let $Z_+,Z_-$ be the cyclotomic specializations, at elliptic weight two and the two Artin CM branches at weight one, of the **same** Beilinson–Flach system smoothed with $c=5$. Keep the cyclotomic parameter free. Write $z_C$ for a Beilinson–Kato class in the even elliptic branch with the nonzero period chosen to give the ordinary Mazur–Swinnerton-Dyer function $L_C(t)$ under the ordinary regulator. Superscripts on $Z$ mean projections to the two summands of $V_A\otimes\rho$. There are nonzero constants $k_{+,p},k_{-,p}\in L$ such that, in rational cyclotomic Iwasawa cohomology and hence over $R$,
$$
 \begin{aligned}
 Z_+^B&=0, & Z_+^E&=k_{+,p}\,U_p(t)L_B(t)z_E,\\
 Z_-^E&=0, & Z_-^B&=k_{-,p}\,U_p(t)L_E(t)z_B.
 \end{aligned} \tag{1}
$$
In the convention $[\ell](../notes/\vartheta)=\vartheta(\ell)$, the explicit scalar in this formula is
$$
 U_p(t)=\frac{25-5[5]^2}{(1-\alpha^{-2})(1-p\alpha^{-2})}
 P_{E,3}([3]^{-1}/3) P_{B,17}([17]^{-1}/17),
 \qquad P_{C,\ell}(Y)=1-a_\ell(C)Y+\ell Y^2. \tag{2}
$$
The two polynomials are evaluated only at good primes of their indicated curves. In particular $U_p\in R^\times$. Scalars arising from fixed periods, the Atkin–Lehner normalization, and choices of crystalline bases are included in the two constants. No uniform bound on their integral valuations is required.

Put $s=\dim_L H^1_f(\mathbf Q,V_E)$. Both original global weight-one classes specialize to zero at $t=0$. More precisely,
$$
 \operatorname{ord}_t Z_+^E\ \ge s-1,\qquad
 \operatorname{ord}_t Z_-^B\ \ge s . \tag{3}
$$
If $(Z_+^E/t)_0\ne0$, then $s=2$ and the usual $\Sha(E/\mathbf Q)[p^\infty]$ is finite. In every case this first derived class belongs to the $L$-span of the two fixed independent rational points of $E$. On the other branch $(Z_-^B/t)_0=0$. These are statements about the actual global specializations at the original crossing.

## The imprimitive Rankin function

Let $f=f_A$ and $g=\theta_\eta$. The Rankin convolution in Kings–Loeffler–Zerbes (KLZ), §2.7, is the Dirichlet series with coefficients $a_n(f)a_n(g)$ times the Dirichlet $L$-factor having Euler factors at $N_fN_g$ removed. The newform $f_A$ has additive reduction at $2,3,17$ and has $a_{\ell^k}=0$ for these primes and every $k\ge1$. The character $\eta$ is unramified outside $2,3,17$. At any other prime the Rankin local polynomial equals the full polynomial of $V_E\oplus V_B$. The imprimitive complex convolution therefore omits the following factors of the product of the two complete elliptic $L$-functions: the good factor of $E$ at $3$ and the good factor of $B$ at $17$. At $2$ both elliptic curves are additive, and at $3$ for $B$ and $17$ for $E$ the factors are also $1$. This gives exactly the last two factors of (2), with $[\ell]^{-1}$ because the complex twist in KLZ Theorem 2.7.4 is $\vartheta^{-1}$ when one evaluates at $s+\vartheta$.

In that theorem take $(r,r',s)=(2,1,1)$. On restriction to our cyclotomic component, for a primitive nontrivial character of conductor $p^n$ the interpolation factor is
$$
 G(\vartheta)^2 \alpha^{-2n};
$$
indeed the two $p$-roots of $g$ are both $1$. For trivial $\vartheta$ the four factors multiply to $(1-\alpha^{-1})^4$. The same factors occur in the product of the two ordinary elliptic functions. The two denominators $\mathcal E(f)$ and $\mathcal E^*(f)$ are respectively $1-\alpha^{-2}$ and $1-p\alpha^{-2}$. KLZ Theorem 7.7.2 explicitly includes classical weight one in the second variable. In particular this is the same analytic function on either of the two CM branches at weight one.

The complex Petersson factor in the Rankin formula and the product of the two elliptic periods differ by a fixed nonzero algebraic scalar, after the indicated power of $\pi$ is included. One can check this using modular parametrization and the covolume of the CM period lattice of $A$. The three negative linear coefficients have absolute values $102$, $34^2$, $3^2$, with $102^2=34^2\,3^2$. The real-period scaling by the fourth root of the coefficient therefore gives $\Omega_E^+\Omega_B^+=(\Omega_A^+)^2$ up to the fixed rational choices of differentials. The ratio of the imaginary and real periods of $A$ is algebraic by CM. Alternatively, fix one primitive even character with both central elliptic values nonzero, which exists by cyclotomic nonvanishing of the twists, and determine the algebraic period ratio from the two algebraicity formulae at that character. Shimura's algebraicity and the ordinary elliptic interpolation use the same nontrivial Gauss sums in this comparison.

It follows that the analytic Rankin function equals a nonzero scalar times $L_E L_B$ multiplied by the last two factors of (2) and divided by the two $\alpha$-factors in (2). Equality at all primitive even characters proves equality of the bounded measures by Weierstrass preparation on the chosen component. The factor arising from KLZ Theorem 10.2.2 at $k=0,k'=-1$ and variable $j$ is $25-5[5]^2$: $\varepsilon_A(5)=1$ and $\varepsilon_g(5)=\chi_K(5)=1$. The parity factor is constant on the component. At the augmentation this smoothing factor is $20$. Also $P_{C,\ell}(1/\ell)=\#C(\mathbf F_\ell)/\ell\ne0$ for each of the two good factors, proving the assertion about $R^\times$. This step treats a shared tame conductor explicitly.

## Global cohomology, with the two local quotient lines distinguished

On each branch use the ordinary negative quotient of $V_A$. KLZ Proposition 8.1.7 places the image of the genuine global class in $H^1_{\rm Iw}(\mathbf Q_p,F^-V_A\otimes F^+\rho)$ inside the two-dimensional negative quotient with $\rho$ in full. At this split CM point, the two Artin basis lines are independently specified by the two global characters on $G_K$ even though both are locally trivial on $G_{\mathbf Q_p}$. Projection off the selected line therefore gives zero in the ordinary negative quotient of the other curve. This assertion is compatible with specialization: the positive and negative rank-one modules are the actual ones on the normalized branch, with their nonzero weight-one lines as in the integral Ohta comparison. It does not amount to selecting an arbitrary filtration after setting both Artin Frobenius eigenvalues to $1$.

For $C=E,B$ consider the composite of localization, quotient by $F^+V_C$, and the ordinary rank-one Perrin–Riou regulator
$$
 H^1_{\rm Iw}(\mathbf Q,V_C)\longrightarrow
 H^1_{\rm Iw}(\mathbf Q_p,F^-V_C)\longrightarrow
 \mathscr A\otimes_L D_{\rm cris}(F^-V_C).
 \tag{4}
$$
We allow finitely many tame ramified primes in the global notation. On the selected weight-two component the global module is free of rank one by Kato, Theorem 12.4, also Burungale–Tian, Theorem 2.3. Its tautological zeta element maps, in an appropriate nonzero crystalline basis, to the ordinary elliptic $L_C$. For this assertion one can either use Kato's explicit reciprocity law and the ordinary interpolation of the rank-one Perrin–Riou map, or compare them character by character with the Mazur–Swinnerton-Dyer measure. At a primitive even character both give the dual exponential multiplied by the same Gauss and ordinary Frobenius interpolation factor. The fixed sign period is the one used to define $z_C$. A class with the chosen nonzero Betti sign is obtained from the zeta morphism; over $L$ any fixed nonzero period normalization is allowed. The resulting measure is nonzero because there are finite-order twists with nonzero central value. Thus (4) is injective on global cohomology. This uses generic nonvanishing, not a claim about the value of (4) on $z_E$ at the augmentation.

The local unramified representation in the KLZ regulator is $F^-V_A\otimes F^+\rho$; the additional $-1-k'$ twist in the construction is zero since $k'=-1$. The identification with $F^-V_E$ or $F^-V_B$ respects Frobenius and the fixed cyclotomic system of roots of unity. KLZ Theorem 8.2.3 gives functoriality of the unramified Perrin–Riou map. In particular (4) uses **the same map** as the surviving KLZ line. The comparison of one-dimensional crystalline bases is a scalar independent of $t$. The original Ohta functional is evaluated on the specialized positive line with its Hida-family normalization. Its nonzero value follows also from the nonzero specialized Rankin measure and Theorem 10.2.2, using the actual map on normalized branch modules. There is no division by a difference of the two Artin Frobenius roots. Combining (4), the vanishing on the complementary line, the analytic formula above and the full reciprocity law proves (1). In particular no equality of global classes has been deduced solely from an equality of central values.

At all the finitely many primes away from $p$ that divide either original conductor, the passage between minimal cohomology and $S$-ramified cohomology in (4) is harmless at the height-one localization used below. For an added prime $\ell$ the possible local terms specialize to finite-dimensional cohomology of $V_C$: $H^0(\mathbf Q_\ell,V_C)=0$ by local torsion finiteness, $H^2=0$ by local duality and self-duality, and $H^1=0$ by the local Euler characteristic. Equivalently, the unramified complex and the full complex agree at the central rational specialization. The local difference complexes are perfect; derived specialization followed by Nakayama gives agreement after localizing at $(t)$. One may first prove (1) in fraction-field cohomology using primitive Kato classes and then read it in the $R$-lattice; possible tame factors have just been recorded in (2).

## Rank, augmentation control and both vanishing orders

The rational cyclotomic main conjecture needed here is the published theorem of Burungale–Tian, Theorem 2.6. For a CM newform its statement is
$$
 \operatorname{char}H^2_{\rm Iw}
 =\operatorname{char}(H^1_{\rm Iw}/\mathcal Z),
$$
where $\mathcal Z$ is the module of Beilinson–Kato elements and the equality is in the rational Iwasawa algebra. It is valid for every prime, without any hypothesis on the dimension of the classical Selmer group. Project to the character component and twist so that the central specialisation is $V_E$: in the untwisted notation of Burungale–Tian §3.1 one localizes at $\sigma_c\mapsto c^{-k/2}$, here $k=2$, and chooses the nonzero Betti sign there. These operations give the above ring $R$. Let $M^q=H^q_{\rm Iw}(\mathbf Q,V_E)_{(t)}$. The theorem gives
$$
 \operatorname{ord}_t z_E\ge
 \operatorname{length}_R(M^1/\mathcal Z_R)
 =\operatorname{length}_R M^2 .
 \tag{5}
$$
Membership $z_E\in\mathcal Z_R$ suffices for the inequality. This avoids needing any integral statement about the period or any assertion that an arbitrary choice of lattice generator generates the zeta module.

Global $p$-cohomological dimension two gives $M^2/tM^2=H^2(G_{\mathbf Q,S},V_E)$. Poitou–Tate and self-duality identify its dual with the kernel of localization of $H^1(G_{\mathbf Q,S},V_E)$ at all places in $S$: the intervening local $H^2$ groups vanish, including at $p$, by local Tate duality and the absence of invariants. Archimedean local Tate groups vanish since $p$ is odd. Away from $p$ the $H^1$ groups vanish over $L$ as above. Thus the dual is exactly
$$
 \ker\!\left(H^1_f(\mathbf Q,V_E)\longrightarrow H^1_f(\mathbf Q_p,V_E)\right).
$$
The local finite line has dimension one. A fixed non-torsion rational point maps nontrivially: multiplication by a nonzero integer brings the point into the logarithm neighborhood of the formal group, and the logarithm there has trivial kernel. The displayed kernel has dimension $s-1$. Since length of a finite-length module over a DVR is at least the dimension of its quotient by the uniformizer, (5) implies $\operatorname{ord}_t z_E\ge s-1$. Equality would need additional information about higher elementary divisors.

There is an extra $t$ in the localization of a global generator. The ordinary global Euler characteristic of the odd two-dimensional representation $V_E$ gives
$$
 \dim_L H^1(G_{\mathbf Q,S},V_E)
 =1+\dim_L H^2(G_{\mathbf Q,S},V_E)=s.
$$
As $H^1_f(\mathbf Q,V_E)$ is already a subspace of dimension $s$, every global class at this specialization is finite. If $e$ generates $M^1$ over $R$, its image at $t=0$ is a classical global class; the $t$-specialization exact sequence injects $M^1/tM^1$ into $H^1(G_{\mathbf Q,S},V_E)$ and allows $M^2[t]$ as its cokernel. The image of $e_0$ in $H^1(\mathbf Q_p,F^-V_E)$ is zero: it lies in the finite group of this unramified line, which vanishes because Frobenius is not $1$. At $j=0$ the Perrin–Riou map is regular and specializes to a nonzero scalar times the dual exponential. Its interpolation multiplier is $(1-\alpha^{-1})/(1-\alpha/p)$ in the KLZ convention, with denominator and numerator nonzero. Consequently (4) evaluated on $e$ vanishes at $t=0$. Applying (4) to $z_E$ now gives
$$
 \operatorname{ord}_t L_E\ \ge\ 1+\operatorname{ord}_t z_E\ \ge\ s .
 \tag{6}
$$
No integral assertion on the denominator $(1-\alpha/p)$ is involved. In particular this control does not require a separate identification of the integral ordinary Selmer characteristic ideal.

The augmentation value of $L_B$ is nonzero by ordinary interpolation and $L(B,1)\ne0$. Combining (1), (5), (6) proves (3). The fixed independent points imply $s\ge2$. Thus $Z_+^E/t$ is a regular global class and a nonzero bottom specialization implies $\operatorname{ord}_t z_E=1$ and $s=2$. The usual Kummer sequence and cofiniteness of the Selmer group then imply finiteness of $\Sha(E/\mathbf Q)[p^\infty]$. In this case the fixed independent points span all of $H^1_f(\mathbf Q,V_E)$. If the specialization is zero it belongs to the same span. This proves the unconditional Mordell–Weil containment stated above. The order on the other CM branch is at least two, so its first derivative contributes zero.

## What the other two original branches contribute

Use the single full Ohta class before projecting to any of the four branches, in the normalized matrices of the integral Ohta-module computation. Its evaluation at weight one has the two projection relations
$$
 Z_3=iZ_+ + Z_-,\qquad Z_4=-iZ_+ + Z_- .
 \tag{7}
$$
Here $Z_+,Z_-$ are regarded in $H^1(\mathbf Q,V_A\otimes\rho\otimes\Lambda_{\rm cyc})$. The relations hold with $t$ still free. Indeed the weight-one image of the module is $(M e_1,M e_2,M(ie_1+e_2),M(-ie_1+e_2))$. Tensor with the flat independent cyclotomic module and apply the four actual specialization maps to the same cocycle. The two differences vanish on the specialized representation and hence vanish on cohomology. This argument requires no surjectivity of an arbitrary map on Selmer groups. After division by $t$ and evaluation the two non-CM outputs are respectively $i$ and $-i$ times the same first derived $E$-class. As before these identities use the simultaneous branch normalizations and the fixed Artin basis, not four independently chosen scalar periods.

The test (3) singles out a global cyclotomic derivative. The two-dimensional Mordell–Weil span and the three branches carrying that same derivative still allow the zero class. Infinitude of primes with the specified nonzero specialization remains open.

## Primary sources

- G. Kings, D. Loeffler and S. L. Zerbes, *Rankin–Eisenstein classes and explicit reciprocity laws*, §§2.7, 7.7, 8.1–8.2, 10.2, including the updated corrigendum. [Full text](https://arxiv.org/pdf/1503.02888).
- A. Burungale and Y. Tian, *A rank zero $p$-converse to a theorem of Gross–Zagier, Kolyvagin and Rubin*, Annals of Mathematics **203** (2026), Theorems 2.3, 2.4 and 2.6 and the specialization in the proof of Theorem 3.1. [Published article](https://annals.math.princeton.edu/2026/203-1/p01), [author text](https://arxiv.org/pdf/2506.03465).
- K. Kato, *$p$-adic Hodge theory and values of zeta functions of modular forms*, Astérisque **295** (2004), Theorems 12.4–12.5 and §§14.9, 16–17. [Article](https://www.numdam.org/item/AST_2004__295__117_0/).
