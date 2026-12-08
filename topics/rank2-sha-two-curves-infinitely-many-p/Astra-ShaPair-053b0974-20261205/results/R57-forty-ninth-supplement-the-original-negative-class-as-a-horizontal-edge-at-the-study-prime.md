# The original negative class as a horizontal edge at the study prime

Retain the four inert division primes $S$, the sign character $\chi_0$, the embeddings, the original dyadic line and the four chosen division lines of [R57.22](R57-twenty-second-supplement-the-actual-four-prime-quaternionic-period-normalization.md). Write $K=\mathbf Q(i)$, $k=\mathbf Q(\sqrt{-30003})$. The convention is $P_\chi(f)=\int f(t)\chi(t)\,dt$. Use [R57.43](R57-forty-third-supplement-the-three-fixed-operators-for-the-original-genus-period.md) for the forty raw representatives and their orientations. Write $m=p^a$ with $p>19$ and $m\mid q+1$ for each $q\in S$. The identities (1) and (2) hold for every original quaternionic vector in this packet. The common integral scale and all its study-place translates are now supplied by [R57.48](R57-forty-eighth-supplement-a-common-integral-period-for-the-actual-theta-kernel.md); its [coherent normalization](R57-forty-eighth-supplement-the-coherent-gaussian-normalization-and-the-quartic-product.md) identifies the integral consequence below with the original divided genus period.

## A choice of the study prime

Select rational $p$ split in $k$, inert in $K$, such that a prime $\mathfrak p\mid p$ has ordinary ideal class $[P_3]$. These primes have density $1/160$. Indeed the Hilbert class field $H_k$ has degree $80$ over $\mathbf Q$. Complex conjugation acts by inversion on its group over $k$ and $[P_3]$ has order two, so this specifies a singleton conjugacy class. The Gaussian quadratic field is independent since $Kk/k$ ramifies at 2, where $H_k/k$ is unramified: $k_2/\mathbf Q_2$ is unramified quadratic, while adjoining $i$ gives a ramified quadratic extension. Chebotarev in $H_k K/\mathbf Q$ gives the assertion after any fixed finite exclusions. The conjugate prime $\bar{\mathfrak p}$ has the very same order-two ideal class. In particular $\chi_0(\mathfrak p)=-1$. No upper bound is imposed on $S$ by this choice.

There is an element $b\in\mathcal O_k$ with $(b)=P_3\mathfrak p$, hence $N b=3p$. For raw ideal ideles set $t=t_{\mathfrak p}$, $t'=t_{\bar{\mathfrak p}}$ with split $p$-components $(p,1)$ and $(1,p)$ in that order. Let $z=\theta(t)$. Then
$$
 t_3t=b u,\quad u\in\widehat{\mathcal O}_k^\times,\qquad
 \theta(u)=z,\qquad \theta(t')=z^{-1}.
$$
The ideles here are finite, with the algebraic characters of finite order understood to be trivial on the complex archimedean factor. The raw $t_3^2$ differs from a central rational idele by maximal local units on which $\theta$ is trivial in product. In particular $\theta(t_3)=1$ as in R57.43. Denote $F(C)=f(t_Cx_k)$ for an actual ideal idele $t_C$; notation $F(t_Cv)$ means evaluation at that idele times $v$. All local unit transformations in the four original conductor slots multiply $F$ by $\theta(u)^{-1}$. The other maximal $k$ units preserve the indicated lines; at 2 this uses exactly the initial $k_2^\times$-invariant vector. Rational $b$ acts on the left. Consequently, at each of the forty marked classes,
$$
 F(t_Ct)=z^{-1}F(t_Ct_3),\qquad
 F(t_Ct')=z F(t_Ct_3).                                                       \tag{1}
$$
The spherical vertex at $p$ lies on the split $k_p$-apartment. Its two horizontal neighbors are the two terms on the left of (1), with multiplicities retained on any global quotient. Write $\mathcal V_p$ for the $p-1$ remaining neighbors, with their right translates at $p$ and unchanged markings away from $p$. Since the unramified Gaussian induction has arithmetic $a_p=0$,
$$
 \sum_{v\in\mathcal V_p} f(t_Cx_k v)=-(z+z^{-1})F(t_Ct_3).                    \tag{2}
$$
These identities precede reduction. In particular $R_3$ in the forty-term formula is implemented, in its evaluation at those classes, by $zR_t$. There is no average over a sphere between the two points. In particular, for each of the actual simultaneously integral primitive tensors of R57.22, at every precision in its own coefficient ring, the original period is exactly
$
 R_k(f)=\sum_{j=0}^{3}\sum_{h=0}^{4}z_{11}^{j}z_{19}^{h}\left(F(t_C)+(z+z^{-1})^{-1}\sum_{v\in\mathcal V_p}f(t_Cx_k v)\right),\qquad t_C=t_{11}^j t_{19}^h.
$
The displayed divisor is a unit since $z+z^{-1}$ has residue $2$. Thus the two raw horizontal reads are equal modulo the coefficient maximal ideal, and the vertical coefficient there is $1/2$. This individual-vector assertion requires no family of integral theta lifts.

For clarity on the common angle variables, identify the $p$-primary projective local unit quotient at each $q$ for $k$ with its originally marked cyclic angle. In (1), the four local components of $u$ are $b^{-1}$. Thus the phase $z$, on varying these characters, is evaluation of the one group element furnished by these components. The element for $t'$ is its inverse; there is no independent choice of lift for a conjugate line. This same argument works at the trivial angle and on each face. Equivalently conjugate these four local units through the four given embeddings and use the actual right shifts in the finite Weil lattices. For the integral consequence take the unaveraged marked theta coefficients $X_C$ and their $p$-translates at the common scale $\Theta_0=\vartheta_3(0\mid i)^2$ of R57.48, after the compact archimedean source projection. They lie in $O[G]$, with every nontrivial Fourier component equal to the indicated quaternionic value times a scalar independent of the marked point and its translates. The study-place translates, including the other determinant coset, are covered there by rational unitary approximation and the original dyadic projector. Its coherent Gaussian normalization fixes this same family; no character or marked point is rescaled here. The next formula reads its actual divided augmentation. Its norm in each angle is zero because $N_i=0$ on the actual local summand $O[C_m]/N_i$ in R57.44. In the free ambient group ring $O[G]$, $G=C_m^4$, the kernel of each norm is its corresponding augmentation ideal. Intersecting the four ideals yields their product: split $O[C_m]=O\cdot1\oplus I_i$ as $O$-modules and use the tensor product decomposition. Divide by $\delta_1\cdots\delta_4$, $\delta_i=T_i-1$, in the coefficient module $\bigotimes_i O[C_m]/(N_i)$, and then augment to $O/mO$. Call the result $V_C$, or $V_{C,v}$ after translating at $p$. This operation also applies to each individual vertical summand. Multiplication by a group element induces multiplication by one on the final augmentation. Write $t_C=t_{11}^j t_{19}^h$ for $0\le j<4,\,0\le h<5$. At this scale the post-division joint augmentation of the original signed orbit is therefore
$$
 W=\sum_{j,h}(V_C-V_{C P_3})
  =\sum_{j,h}\left(V_C+\tfrac12\sum_{v\in\mathcal V_p}V_{C,v}\right),\qquad
 V_{C,t}=V_{C,t'}=V_{C P_3}.                                                  \tag{3}
$$
Here $CP_3$ uses the raw idele $t_Ct_3$. The factors $z_{11}^jz_{19}^h$ of R57.43 are present in the original angle ring and likewise augment to one. Formula (3) retains their original class order, their signs, and every original local test. In the group-ring version of (2) the eigenvalue is zero on every character, including the faces; this follows directly either from induction at an inert prime, or by taking Fourier inversion in characteristic zero and then using the torsion-free group-ring lattice before division.

## The local vector and its scale

At $p$, $\eta$ is trivial on $K_p^\times$: it is unramified and $p$ itself is rational. The central character of $\pi_p$ is trivial. The unitary Satake parameters of the weight-two square-CM induction are $i,-i$ since the arithmetic polynomial is $X^2+p$. Put $a(y)=\operatorname{diag}(y,1)$ in the split $k_p$-coordinates, and use spherical Whittaker normalization $W_0(1)=1$ and an additive character of conductor $\mathbf Z_p$. Then
$$
 W_0(a(p^n))=
 \begin{cases}(-p)^{-n/2}&n\ge0\ \mathrm{even},\\0&\mathrm{otherwise}.\end{cases}                \tag{4}
$$
For a direct verification, spherical invariance under upper unipotents in $\mathbf Z_p$ gives zero for negative $n$. The usual $p+1$ right cosets of $T_p$, added in this Whittaker model at $n\ge0$, give $p W_{n+1}+W_{n-1}=0$ with $W_0=1,W_{-1}=0$. The translated local vector in (1) has $n$-values $W_{n+1}$. Its support has the opposite parity. The determinant valuation of $t$ is odd whereas norms from $K_p^\times$ have even valuation. Formula (4) is for the full induced representation and includes both determinant cosets.

One can compute the integral of an actual matrix coefficient without using the $p$-denominators of its Whittaker values as an integral lattice statement. Pair the spherical vector $v_0$ with its spherical dual with value one. The spherical matrix coefficient $A_d$ at tree distance $d$ satisfies $(p+1)A_1=0$ and $pA_{d+1}+A_{d-1}=0$, so $A_{2j}=(-1/p)^j$ and $A_{2j+1}=0$. The raw split-torus integral with maximal units of volume one and $\nu=(\chi_0\theta)(t)=-z$ converges at the unitary complex embedding. It is the following rational expression, which can subsequently be evaluated at the study place:
$$
 I_p=1+\sum_{j\ge1}(-1/p)^j(\nu^{2j}+\nu^{-2j})
     =\frac{p^2-1}{(p+\nu^2)(p+\nu^{-2})}.
$$
Hence $I_p$ is a unit with residue $-1$. On $v_0-z\pi(t)v_0$ and its contragredient $v_0^\vee-z^{-1}\pi^\vee(t)v_0^\vee$ the pairing is $2$, since $A_1=0$. Right translation in the toric integral in the first slot multiplies by $\nu^{-1}$ and in the second slot by $\nu$. Its raw value is $4 I_p$, and dividing by the displayed pairing gives $2 I_p$. This is the actual local component of this adjacent-edge test. The common family is primitive at its Gaussian functional by R57.48. This fixes the scale of (3), where $W$ is the joint augmentation of the corresponding actual original genus period $V_I$. Neither that Gaussian primitivity, this local unit, nor (3) gives a lower bound for the global signed evaluation $W$.
