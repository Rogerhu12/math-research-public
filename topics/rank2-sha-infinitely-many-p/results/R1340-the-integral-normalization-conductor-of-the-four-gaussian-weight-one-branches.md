# R1340 — 高斯权一四分支的整正规化导子

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-integral-normalization-conductor-of-the-four-gaussian-weight-one-branches.md)。以下保留全部证明正文。

# The integral normalization conductor of the four Gaussian weight-one branches

Fix the primitive weight-one point and the four actual ordinary CM branches of the [Gaussian packet](../notes/2026-12-08-four-ordinary-cm-branches-and-a-nonsplit-gaussian-rankin-lattice.md). This calculation concerns the image of the integral ordinary Hecke algebra on these four branches. It gives the normalization quotient, including the arithmetic factor at $p$. The elliptic curves in the Rankin problem are still the same $A:y^2=x^3-102x$, $E:y^2=x^3-34^2x$ and $B:y^2=x^3-3^2x$.

## The integral image

Put $K=\mathbf Q(i)$, $K'=\mathbf Q(\sqrt{-102})$, $F=\mathbf Q(\sqrt{102})$, $M=KK'$ and $D=K((34/3)^{1/4})$. Let $p$ be sufficiently large and split completely in $D$. Use one place above $p$ throughout. Write $\mathcal O=\mathbf Z_p$, or its integers after a common finite unramified scalar extension. The relevant fourth roots of unity already belong to $\mathbf Z_p$. Take $\Lambda=\mathcal O[[X]]$ with $X=0$ at weight one and with the principal weight character sending $1+p$ to $1+X$.

Order the branches by the two inducing characters of $K$ followed by the two of $K'$. For each field $L=K,K'$, use the same ordinary CM type in writing its two families, assigning the two conjugate finite characters to that type successively. Thus the two lines in the coefficient of the weight-one point are still the two distinct lines of that field. Let $P_L$ be the chosen ramified direction of the principal weight character and let $\bar P_L$ be the other prime. Take $h_L$ prime to $p$ for which $\bar P_L^{h_L}=(\alpha_L)$. With compatible embeddings and reciprocity convention put
$$
 d_L=\frac{\log_p(\alpha_L)}{h_L\log_p(1+p)},\qquad \delta_p=d_K-d_{K'}.
 \tag{1}
$$
A simultaneous inverse local reciprocity convention reverses both signs. A change of generators of the principal ideals only multiplies by roots of unity. The normalization in (1) follows by evaluating the weight character on the unramified Frobenius at $\bar P_L$. Its $h_L$-th power is the analytic principal part of the generator of $\bar P_L^{h_L}$ evaluated at $P_L$. Equivalently, define $d_L$ by the $U_p$-eigenvalue $(1+X)^{d_L}$ on either of its two families. Both finite characters are trivial at $p$ since $p$ splits in $D$. The possible choice of a sign in both conventions does not change the ideal $(\delta_p)$.

Let $\mathcal T$ be the closed image in $\Lambda^4$ of the ordinary Hecke algebra on these four primitive tame components. It contains the diagonal weight algebra. This definition retains $U_p$, the tame operators at the original conductor and the diamonds. It does not include idempotents for individual components from the total quotient ring.

**Theorem.** For every such $p$, $\delta_p$ is nonzero and
$$
 \mathcal T=\left\{(u_1,u_2,u_3,u_4)\in\Lambda^4:
 u_1(0)=u_2(0)=u_3(0)=u_4(0),\
 u'_1(0)+u'_2(0)-u'_3(0)-u'_4(0)\in\delta_p\mathcal O\right\}.
 \tag{2}
$$
The normalized ambient ring is $\widetilde{\mathcal T}=\Lambda^4$. As a module over the diagonal weight algebra the quotient is
$$
 \widetilde{\mathcal T}/\mathcal T
 \simeq \Lambda/(X)\ \oplus\ \Lambda/(X)\
       \oplus\ \Lambda/(\delta_p X,X^2).
 \tag{3}
$$
In particular,
$$
 {\rm Fitt}_{0,\Lambda}(\widetilde{\mathcal T}/\mathcal T)
 =X^3(\delta_p,X),\qquad
 (\mathcal T:\widetilde{\mathcal T})
 =\prod_{i=1}^4 X(\delta_p,X)\Lambda .
 \tag{4}
$$
The conductor contains $X^2\Lambda^4$ integrally, with no varying scalar. Over $\mathbf Q_p[[X]]$ it is $X\mathbf Q_p[[X]]^4$. On either *pair* belonging to one field the integral image already consists of all pairs with the same value at $0$.

## Actual Hecke traces separating the branches

Use the dihedral presentation of the linked note, with $r^4=c^2=1$, $crc=r^{-1}$. The residual representation has $r$-eigenvalues $i,-i$. On the inducing group $\langle r^2,rc\rangle$ of $K'$ the two characters have values $1,-1$ at $rc$ and both give $-1$ at $r^2$.

For $L=K$ or $K'$, write $\Psi_L$ for the universal principal CM character, ramified in the $P_L$-direction. Its conjugate $\Psi_L^c$ is ramified in the $\bar P_L$-direction. Their images on the local principal units at $P_L$ are $(1+X)^{\mathbf Z_p}$ and $1$, respectively, with the roles exchanged at $\bar P_L$. This follows directly from local reciprocity on $1+p\mathbf Z_p$ in the ray class construction. One excludes the finitely many $p$ dividing the fixed class numbers and numbers of roots of unity. The finite characters of the inducing field and these principal characters can be specified independently. Indeed the relevant quotient for the finite characters is a 2-group and the simultaneous principal characters have pro-$p$ image. Their common quotient is trivial.

For an element $\tau\in G_{\mathbf Q}$ the four traces of its universal induced representations form a vector of $\mathcal T$. To see this integrally, reduce the four continuous representations modulo any $(p,X)^n$. Their joint image is finite. Chebotarev realizes the conjugacy class of $\tau$ there by a Frobenius away from all the level primes and $p$. The good Hecke eigenvalue is the trace of the corresponding theta-series representation. Completeness gives the assertion. The same argument works over any of the indicated coefficient rings after scalar extension.

Choose $\tau$ in $G_K$ above $r$ with $\Psi_K(\tau)=1+X$ and $\Psi_K^c(\tau)=1$. It is outside $G_{K'}$, so the traces of both $K'$-inductions vanish identically there. The other two actual traces give $iX$ and $-iX$. Next take $\tau'\in G_{K'}$ above $rc$ with $\Psi_{K'}(\tau')=1+X$, $(\Psi_{K'}^c)(\tau')=1$. The $K$-inductions vanish on it. Therefore
$$
 x=(X,-X,0,0),\qquad y=(0,0,X,-X)
 \quad\hbox{belong to }\mathcal T.
 \tag{5}
$$
Multiplication is componentwise. Taking $x^2$, $Xx$, $y^2$, $Xy$ isolates $X^2 e_i$ for each standard basis vector $e_i$, since $2$ is invertible. The complete diagonal $\Lambda$ gives $X^2\Lambda^4$, and projecting (5) to either pair gives the asserted integral two-branch result.

## Every generator to first order

At $X=0$ all four representations and all four ordinary eigenvalues coincide. For an element above $G_M$ the finite representation is scalar ($I$ or $-I$). The derivative of the trace on each of the four induced branches is given by the derivative of its determinant divided by this common scalar. In weight coordinates the four determinants are identical, the finite determinant of $\rho$ times the universal principal cyclotomic weight. Thus these four derivatives agree. For an element of $G_K$ outside $G_M$ the finite $r$-eigenvalues are opposite, the two $K$-traces add to zero identically, and the two $K'$-traces are zero. On $G_{K'}$ outside $G_M$ the reversed assertion follows from the two opposite values on reflections. Outside both groups all four traces are zero. Consequently every good trace satisfies the last condition of (2) with right side zero before reduction modulo $\delta_p$. The diagonal diamonds, including their common weight part, also have zero difference.

At $3$ and $17$ the fourth root defining $D/K$ has odd valuation in the Kummer radicand. Inertia contains a rotation of order four. At $2$ the subextension $M/K$ is ramified, as follows from the biquadratic discriminant formula with quadratic discriminants $-4,408,-408$. Its relative discriminant has positive 2-valuation. Inertia inside $G_K$ therefore also contains a nonidentity rotation at $2$. Such a rotation fixes no vector of $\rho$. The principal CM characters on every branch are unramified away from $p$, so all three inertia-invariant spaces remain zero on the primitive branches. Equivalently the three bad $U_\ell$ eigenvalues are zero. These operations introduce no new first derivative.

The remaining generator is $U_p$. Its four eigenvalues are
$$
 ((1+X)^{d_K},(1+X)^{d_K},(1+X)^{d_{K'}},(1+X)^{d_{K'}}).
 \tag{6}
$$
The linear functional in (2) therefore takes the value $2\delta_p$ on $U_p$. Tuples with common constant satisfying (2) form a closed subring, by the product rule. This proves the inclusion of $\mathcal T$ into that subring. Conversely subtract a constant and work modulo the already proved $X^2\Lambda^4$. The span of the diagonal $X$, of (5), and of (6) minus its constant is precisely the submodule of four linear coefficients cut out in (2). This proves equality.

If $\delta_p=0$, $\alpha_K^{h_{K'}}/\alpha_{K'}^{h_K}$ is a local unit of $M$ with logarithm zero. The kernel of the usual logarithm on units of a finite extension of $\mathbf Q_p$ consists of roots of unity. Hence the ratio is a global root of unity. Its divisor contradicts this: $\bar P_K$ and $\bar P_{K'}$ select different pairs among the four primes above $p$ in $M$, with exactly one prime in common. This proves the claimed nonvanishing without any assertion that $\delta_p$ is a $p$-adic unit.

## Quotient, Fitting ideal and use for the Rankin problem

In the additive quotient first divide by the diagonal copy of $\Lambda$, writing $e_4=-e_1-e_2-e_3$. The vectors
$$
 a=e_1-e_2,\qquad b=e_1+e_2+2e_3,\qquad c=e_1+e_2
$$
form a basis of this free triple since their determinant is a unit ($\pm4$). Relations (5) give $Xa=Xb=0$. Subtracting the last component of (6) from all four gives $\delta_p Xc=0$ modulo $X^2$. The remaining relation is $X^2c=0$ and (2) shows these are all the relations. This gives (3), and the product of the three cyclic Fitting ideals gives the first identity of (4). Since $X^2\Lambda^4\subset\mathcal T$, the two rings have the same total quotient ring; $\Lambda^4$ is normal and finite over the diagonal subring $\Lambda$. It is the normalization. To calculate the conductor coordinatewise, $h e_i\in\mathcal T$ exactly when $h(0)=0$ and $h'(0)\in\delta_p\mathcal O$. This is the second identity of (4).

For any module with its four branch-image lattices, the conductor gives an integral patching statement. Given elements $z_i$ of the individual images, pick any four lifts to the module. Multiplication by $X^2 e_i$ and addition produces a common element with images $(X^2z_i)_i$. Over $\mathbf Q_p[[X]]$, $X e_i$ suffices. This bounds the cost of separating the four branches for classes that genuinely belong to the common module, as in the single underlying ordinary Beilinson–Flach class of the Gaussian packet.

The arithmetic question still concerns the weight expansion of that particular common class in the finite Selmer subspace of $E$. Even in this exact four-branch algebra one can multiply a class by $X^n$ for any $n$ without changing the intersection lengths. Equation (4) alone gives no upper bound for the vanishing of the original class. To obtain such a bound from a calculation in a nearby weight one must control the valuation of the actual projected class in a specified integral cohomology lattice, including its normalization in the branch. The full usual-primary finiteness statement for infinitely many study primes remains open.
