# R2931 — Two integral weight-one lifts of the old plane and the single surviving CM period

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-two-integral-weight-one-lifts-of-the-old-plane-and-the-single-surviving-cm-period.md)。以下保留全部证明正文。

# Two integral weight-one lifts of the old plane and the single surviving CM period

Let $K=\mathbf Q(\sqrt{-3})$, let $g=\theta(\Omega)$ be the weight-one Artin form for $K(\sqrt[3]{3})$, and retain the oriented CM test of [the one-sided period identity](../notes/2026-12-13-a-classical-one-sided-artin-theta-series-at-fixed-cm-elliptic-curves-gives-the-exact-native-central-value-product-on-every-tame-face.md). In particular $\mu_B$ is the unitary character of $B:y^2=x^3+2025$, $\psi_B\Omega=\psi_A$ and $\psi_B\Omega^{-1}=\psi_C$, with $A:y^2=x^3+225$ and $C:y^2=x^3+25$. Let $p>3$ be outside the fixed old exceptions. Mark one good split prime $\mathfrak q\mid q$ with $n=p^b\mid q-1$, and let $\Delta$ be the cyclic angular quotient of order $n$. Assume the Artin Frobenius is nonscalar, so
$$
 \alpha=\Omega(\mathfrak q),\qquad \beta=\Omega(\bar{\mathfrak q})
       =\alpha^{-1},\qquad \alpha+\beta=-1 .
$$
Use the same marked prime, same diamond convention and same toric functional for both forms below.

There are two weight-one cusp forms $F,V$ over $\mathbf Z[\Delta]$ in the sense of integral Fourier coefficients, integral as sections at the study prime. Their augmentations are $g,V_qg$, respectively, where $V_qg(z)=g(qz)$. Their span is free and split over the group ring, each ideal in their theta expansions has integer weight $0$, $1$ or $-1$ times a group element, and the Shimura cup product kills the whole old plane in coherent cohomology modulo $n$. Write $\mathcal P$ for the original oriented CM test, extended linearly, including the moving toric weights and old test operations. Then
$$
 \mathcal P(F)=\beta\mathcal P(V),\qquad
 P_{\{q\}}=(\beta-\alpha)\mathcal P(V).                                      \tag{1}
$$
These identities hold before taking the first-order term. In particular the single rational integral lift $V$ realizes the actual first reading of the original period, with the explicit fixed-algebraic-unit-at-$p$ scale in (1).

## The two lifts and their $U_q$ action

For $\mathfrak a$ prime to $\mathfrak q$ let $d(\mathfrak a)=[\mathfrak a]_+$ be its one-sided class. Define two families on the same marked cover by
$$
 G_\pm=\sum_{\mathfrak a} \Omega(\mathfrak a)^{\pm1}
               d(\mathfrak a)^2 Q^{N\mathfrak a},
 \qquad
 V=\frac{G_+-G_-}{\beta-\alpha},\quad
 F=\frac{\beta G_+-\alpha G_-}{\beta-\alpha}.                              \tag{2}
$$
The sum is over nonzero integral ideals prime to the old conductor and to $\mathfrak q$, including multiples of $\bar{\mathfrak q}$. Each specialization has central character $\chi_K\nu^2$, where $\nu$ is the corresponding rational one-sided angle. This holds for $G_-$ as well because $\Omega^{-1}$ is also trivial on the rational ideles. The characteristic-zero modularity at the common level and integrality at $p$ follow from the one-sided Hecke theta series and the integral Fourier expansion principle as in the linked period identity. All primitive inductions here are cuspidal, since the order-three part of the inducing character differs from its conjugate and the moving factor has $p$-power order.

For $\Omega(\mathfrak a)=1,\alpha,\beta$ the weights in $V$ are respectively $0,-1,1$, and those in $F$ are $1,0,-1$. Thus their coefficients already belong to $\mathbf Z[\Delta]$. Conjugating ideals gives $\theta(\Omega^{-1})=g$. The deletion of just $\mathfrak q$ gives $G_+(1)=g-\alpha V_qg$ and $G_-(1)=g-\beta V_qg$. This proves the augmentation claim.

Put $D=d(\bar{\mathfrak q})^2$. Dividing an allowed ideal of norm $qm$ by $\bar{\mathfrak q}$ bijects it with the allowed ideals of norm $m$, also for $q\mid m$. Hence
$$
 U_q G_+=\beta D G_+,\qquad U_qG_-=\alpha D G_-,\qquad
 U_q V=DF,\quad U_q F=-D(F+V).                                             \tag{3}
$$
In particular $U_q^3=D^3$ on the plane. The first Fourier coefficients of $F,V$ are $1,0$. The coefficient of $Q^q$ in $V$ is $D$, a group-ring unit. These two coefficient maps provide a retraction onto the plane, also after reduction and any further base change in the group ring.

## Vanishing of the ordinary cup on the full old plane

Take a fixed fine old level and the intermediate quotient $Y\to X$ of the diamond cover at $q$ with group $\Delta$. Work over a good $p$-adic base for the fixed level and field of definition, and reduce modulo $n$. This is an étale torsor on the fine modular curve, also at its cusps: at a prime $q$ the unipotent cusp stabilizers of $\Gamma_0(q)$ have trivial image in the odd diamond quotient. One can alternatively check the cusp widths at $0$ and $\infty$. Write $\omega$ for the weight-one line bundle and twist by the cusp divisor for cusp forms. The formal diamonds of both lifts transform by the same squared tautological character, with its inverse if the pullback convention is reversed.

Choose a generator $\sigma$ of $\Delta$, put $X_1=\sigma-1$ and pass to $(\mathbf Z/n)[X_1]/X_1^2$. In local sections of the torsor a lift $H=H_0+X_1 H_1$ transforms by
$$
 H_1\longmapsto H_1+2\log_\sigma(d)H_0
$$
under change by $d$, for one consistent choice of sign. On overlaps the differences of the $H_1$ therefore give the Čech cocycle for $2H_0$ times the image of the Shimura covering class in coherent cohomology. The displayed $H_1$ are its explicit primitives. Taking $H=F,V$ shows that the image of the whole old plane under cup with this class in $H^1(X,\omega(-\mathrm{cusps}))$ vanishes, since $2$ is invertible. The original $F,V$ give compatible lifts to every augmentation quotient of the group ring at this depth. No division by the order of the covering occurs.

Darmon, Harris, Rotger and Venkatesh already explain the vanishing of the adjoint Stark regulator for an imaginary quadratic inducing field at a split Taylor–Wiles prime. Their Section 1.3 identifies the two incompatible adjoint summands. The argument above gives primitives on this marked curve, with the rational Fourier coefficients in (2), prior to any scalar adjoint pairing. [The derived Hecke algebra for dihedral weight one forms](https://arxiv.org/abs/2207.01304)

## The reverse period and the true first reading

Specialize at a finite angle and write $\lambda$ for its one-sided character, $\eta=\lambda/\lambda^c$ and $\nu\circ N=\lambda\lambda^c$. Undoing the same determinant twist on both forms gives the inducing characters $\Omega^{\pm1}\eta$ and the common toric test $\mu_B\eta$. The two rank-one factors are the products of the toric character with the inducing character and with its conjugate. For $G_+$ these give $L(\psi_A\eta^2,1)L(\psi_C,1)$. For $G_-$ they give
$$
                          L(\psi_C\eta^2,1)L(\psi_A,1)=0 .                  \tag{4}
$$
Here the original $A$ central value is zero. The global toric period-square formula gives zero for every test vector in this reverse representation, including at missing characters and after applying the fixed old test. Equivalently one may use the automorphic toric criterion that a nonzero period forces the central $L$-value to be nonzero. This argument requires no comparison of local normalizing constants on the reverse side. Fourier inversion in characteristic zero, followed by integrality, gives $\mathcal P(G_-)=0$ identically on the finite group. Meanwhile $\mathcal P(G_+)=P_{\{q\}}$ by definition. This proves (1).

The two degree-zero periods vanish. Thus modulo $n$, if $h_q=[X_1]P_{\{q\}}$, then $h_q=(\beta-\alpha)[X_1]\mathcal P(V)$ with $(\beta-\alpha)^2=-3$. The Galois and primary comparisons of [the one-place detection theorem](../notes/2026-12-13-one-local-artin-period-detects-the-usual-primary-at-a-positive-density-set-of-inert-study-primes-with-arbitrarily-long-unchanged-fourier-prefixes.md) transfer without a change of valuation whenever its test prime $q$ is nonscalar for this Artin representation. Vanishing of the coherent cup imposes no vanishing condition on the value of the specified primitive at the marked CM points. A bound on that latter value as the study prime varies is still required.
