# The transverse diagonal class on the fixed Beilinson–Kato line of the coefficient-144 curve

Use the triple and ordinary prime of [the four refinements](2026-12-10-the-four-ordinary-refinements-of-the-fixed-cubic-diagonal-class-and-its-comparison-with-the-hamilton-first-moment.md). Thus $K=\mathbf Q(\sqrt{-3})$, $p>5$ has Frobenius a three-cycle in $K(\sqrt[3]{10})/\mathbf Q$, $f=f_{144}$, and $g=\theta(\xi)$ is the level-$300$ cubic theta series. We keep the same ordinary CM place, the same anticyclotomic generator and Hsieh's same tame adjustments $(d_f,d_g,d_h)=(10,81,1)$. All vector spaces and Taylor expansions below are in characteristic zero. Use a common coefficient field $L$ containing the periods used for the regulator, enlarging the completed unramified coefficient field if necessary. The variables $X=W_1$ and $Y=W_2$ are centered at the pair of weight-one points. Write $\mathcal L_{ij}(X,Y)$ and $\mathcal K_{ij}(X,Y)$ for Hsieh's scalar and Castella's family class for $\lambda_1=\xi^i,\lambda_2=\xi^j$, with $i,j\in\{+1,-1\}$. The class is viewed in the second CM summand of the balanced group, by the vanishing of the other three compact summands proved in the four-refinement calculation.

There is a fixed rational representation in the mixed refinement on the transverse slice $X=0$. We identify its full geometric class as a multiple of the ordinary Beilinson–Kato class of $E_{144}/\mathbf Q$. In particular the order of this multiple at $Y=0$ equals the order of the original Hamilton toric measure on $E_{225}$, although the two classes belong to different Galois representations.

## A coefficient-independent Selmer line

For $(i,j)=(+,-)$ the character in the second summand of Castella (4.3) is $\psi_{144}$, with Galois deformation $\Psi_X^{c-1}$ in his convention $T_\nu$ for the inverse avatar of $\nu$. At $X=0$ this is exactly $V=V_{\psi_{144}}$, with trivial action on the entire $L[[Y]]$ coefficient ring. The condition at $\mathfrak p$ remains strict and that at $\bar{\mathfrak p}$ relaxed. These assertions are at the level of the representation and local restriction maps, independently of any interpolation identity.

Choose the rational base-field Beilinson–Kato class $z_{144,p}$ for $E_{144}$, using the Néron differential to fix its dual exponential. Its normalization is the one in [Burns–Kurihara–Sano, (2.1.5) and Remark 2.1](https://kurihara.math.keio.ac.jp/bks4.pdf#page=11), obtained by Kato's explicit reciprocity. Thus
$$
 \exp_\omega^*(\operatorname{res}_p z_{144,p})
   =\frac{L^{\{p\}}(E_{144},1)}{\Omega_{144}^{+}}
   =\frac{\#E_{144}(\mathbf F_p)}p
                       \frac{L(E_{144},1)}{\Omega_{144}^{+}}\ne0 .       \tag{1}
$$
This uses only the rational normalization; possible denominators of the integral zeta element play no role. Under the CM induction isomorphism from $K$ to $\mathbf Q$ we use the same symbol for its preimage in $H^1(K,V)$. The class satisfies the finite conditions away from $p$. Indeed it is unramified outside the original finite set, and at the remaining rational primes $\ell\ne p$ the rational local $H^1(\mathbf Q_\ell,V_pE_{144})$ vanishes. For the latter assertion, both the local invariants and the local invariants of the Cartier dual vanish because the local $p$-primary torsion on an elliptic curve over $\mathbf Q_\ell$ is finite. Apply the local Euler characteristic formula and Tate duality.

The nonzero central value of $E_{144}$ and the rank-zero theorem give zero rational usual Selmer group. In particular its localization to Mordell–Weil at $p$ is zero. In the proof of [Castella, Lemma 6.2.2 and (6.3)](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf#page=24) the relaxed group in both places then has dimension one, and the reversed group has dimension one as well. Since the latter is a subspace of the former, they agree. Equation (1) now specifies an actual generator:
$$
 \mathrm{Sel}_{0,\varnothing}(K,V)
   =\mathrm{Sel}_{\mathrm{rel}}(K,V)
   = L z_{144,p}.                                                       \tag{2}
$$
We understand scalar extension to $L$ in this formula. At $\bar{\mathfrak p}$ localization followed by the dual exponential identifies this line with the one-dimensional de Rham coordinate. The local Bloch–Kato finite subspace of this CM character there is zero, the dual exponential is injective by Castella (5.2) and Lemma 6.1.3, and the rational class in (1) has zero component at the strict prime.

Reduction at $X=0$ of the two-variable family produces a well-defined class
$$
              \mathcal K_{+,-}(0,Y)=k_p(Y)\,z_{144,p}.                \tag{3}
$$
To justify this statement for all coefficients, first project its cocycle modulo $(X,Y^{m+1})$. The resulting representation is a direct sum of $m+1$ copies of $V$, with the group acting coefficientwise. Unramified restriction away from $p$ and strict restriction at $\mathfrak p$ commute with each of these finite direct-sum projections. Thus every coefficient of this class is in the line (2). Passing to the compatible truncations proves (3) and uniquely determines the scalar series $k_p\in L[[Y]]$. This argument only specializes a given global class. It requires no assumption about Hodge-theoretic control or a specialization isomorphism for the entire global Selmer group.

## Switching the slice and the refinement

Let $A_d$ be the primitive ordinary Katz branch in the normalization of Castella, immediately after (3.8); an iota denotes inversion of the anticyclotomic generator. His Proposition 3.3.1, applied with the two indicated choices of $\lambda_2$, gives
$$
 \begin{aligned}
 \mathcal L_{++}(Y,0)^2
   &=w_{++}\, A_{22500}^{\iota}(Y) A_{225}(Y)\, A_{144}(0)^2,\\
 \mathcal L_{+,-}(0,Y)^2
   &=w_{+,-}\, A_{144}(0)^2\, A_{22500}^{\iota}(Y) A_{225}(Y).
 \end{aligned}                                                        \tag{4}
$$
Here each $w$ is a nonzero scalar in the period field. For the second line the first two algebraic characters are both $\psi_{144}$; the third and fourth are $\psi_{144}\xi^2=\psi_{22500}$ and $\psi_{144}\xi^{-2}=\psi_{225}$. Therefore the orientation of the wild variable agrees in these two formulas. In particular $\mathcal L_{+,-}(0,Y)=b_p\mathcal L_{++}(Y,0)$ for a *constant* $b_p\ne0$ with $b_p^2=w_{+,-}/w_{++}$. Indeed both series are nonzero by the positive signs and Greenberg's anticyclotomic nonvanishing used in Castella's proof of Theorem A. The ratio of their first nonzero coefficients is $b_p$, and the identity of their squares in the integral domain then gives this assertion for the entire series. Its constant term vanishes since $A_{225}(0)=0$.

For the mixed refinement specialize its local regulator of Theorem 5.1.1 to $X=0$. Applying it to the constant local class $\operatorname{res}_{\bar{\mathfrak p}}z_{144,p}$ gives a series $u_p(Y)$ with $u_p(0)\ne0$. Here is the local base-change justification. Work in the completed local ring at the characteristic-zero origin. At the closed point, the unramified CM component has $H^0=0$ because its Frobenius unit root is different from one, while $H^2=0$ by local duality since its dual twist has nontrivial cyclotomic inertia. The local Euler characteristic gives a one-dimensional $H^1$. The perfect complex of local Galois cochains consequently has a free rank-one $H^1$ in a neighborhood of this point, with cohomology commuting with specialization there. Equivalently, in a minimal free complex over the complete local ring the dimensions of the terms are the dimensions of the cohomology of the residual complex. Only the term in degree one occurs. On $X=0$ the cochains have constant coefficients in the sense used for (3), so the constant vector in question is in the domain of the specialized regulator. Its value at $Y=0$ is a nonzero scalar times (1) by the $(1,1)$ interpolation in Theorem 5.1.1. This proves the assertion about $u_p$. It includes the actual period of that regulator; no equality of the periods for the two refinements is necessary.

Applying the explicit reciprocity law to (3) gives the full identity
$$
       u_p(Y)\,k_p(Y)=b_p\,\mathcal L_{++}(Y,0).                       \tag{5}
$$
In particular the mixed geometric specialization at $Y=0$ vanishes and its transverse first coefficient is
$$
 \left.\partial_Y \mathcal K_{+,-}(0,Y)\right|_{Y=0}
    =\frac{b_p}{u_p(0)}\,\left.\partial_X
                    \mathcal L_{++}(X,0)\right|_{X=0}\,z_{144,p}.    \tag{6}
$$
Unlike an arbitrary derivative in a varying Galois representation, the left side of (6) is itself a global cohomology class with coefficients in the fixed representation of the rank-zero curve. No choice of a connection or a splitting of the coefficient deformation enters the differentiation.

Let $\Theta_H$ be the pure ordinary Hamilton toric measure for the marked pair $E_{225},E_{400}$. The two companion factors on the right and left of (5) of the four-refinement calculation are units in the local ring at zero, and the change between the marked anticyclotomic generators has a nonzero linear term. Thus (5) here gives
$$
          \operatorname{ord}_Y k_p(Y)
             =\operatorname{ord}_Y\Theta_H(Y)\ \ge 1.                 \tag{7}
$$
In particular (6) is nonzero exactly when the original ordinary Hamilton logarithm $J_w$ is nonzero. By the four-refinement comparison and the mixed-height theorem this is also equivalent, for the stated sufficiently large ordinary primes, to finiteness of $\Sha(E_{225}/\mathbf Q)[p^\infty]$. Equation (1) supplies a nonzero rationally normalized generator on the right for every such $p$. The remaining cross-prime question is whether the *coefficient* in (6) is nonzero for infinitely many of them.