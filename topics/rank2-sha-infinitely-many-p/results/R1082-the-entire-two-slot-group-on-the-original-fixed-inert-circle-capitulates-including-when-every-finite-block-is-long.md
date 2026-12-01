# The entire two-slot group on the original fixed inert circle capitulates, including when every finite block is long

**已证明。** 保留原来指定的短惯性圈 $C$ 本身，不改成极小混合圈。它的整个忠实通常群的前两槽，在同一个有限纯正则合成域中都消失。本证明也包括原全部有限块长度至少四的情形；此时原二阶提升形式恒零，改用两个独立的正规参数及其真正点系数。结论只到 $z_C^2$-扭元，除非原块本来全是长度二。

Let $B=A_C$ for the original specified short inert circle (or another circle with the same stated hypotheses), $z=z_C$, $H$ its all-positive strict residual Selmer space, $y$ the primitive point class and $D:H\to S_B[z]$ the usual diagonal with kernel $ky$, $S_B=\Sha(B/K)[p^\infty]$. By [the fixed-circle theorem](R1082-the-full-usual-group-of-the-specified-short-inert-norm-kernel-is-finite-and-its-even-blocks-have-half-length-at-most-its-actual-hall-depth.md), all elementary divisors are even of lengths below $p-1$, their socles are positive, and each length occurs with even multiplicity. Thus $z:S_B^-\to S_B^+$ is an isomorphism. Denote by $b_x$ the unique negative lift with $zb_x=D(x)$. The group $S_B[z^2]$ consists of their span and the positive socles. Let $Q$ be the alternating second-lifting form on $H$, $R=\operatorname{rad}Q$. It has odd dimension since $\dim H=d-1$ is odd. It contains $y$ and includes all the longer-block socles. Every element of $H$ lifts through two true slots.

We use the genuine two-slot marked construction and the ramified-place comparison in [the two-slot negative-head pointification proof](R1082-every-negative-head-on-a-two-slot-fixed-inert-circle-capitulates-in-a-single-regular-degree-p-field.md): on a plane with *regular* parameters the forms for the ordinary mixed inert norm kernel are
$$
 Q_{\theta+a\lambda+b\chi}
 =Q+a C_{\theta,\lambda}+b C_{\theta,\chi}
   +a^2 Q^t_\lambda +ab C^t_{\lambda,\chi}+b^2Q^t_\chi .
 \tag{1}
$$
Here $\theta$ is the fixed inert character and a superscript $t$ denotes the fixed transverse local condition for regular labels. All first obstructions vanish on $H$. The expansion is the finite three-slot cocycle identity with the actual local corrections. At the old inert prime the two regular labels split, every global residual bottom is locally zero, and the top correction to make $s\theta v$ a coboundary is $s^2\theta^2v/2$ modulo $s^2\theta V$. The same correction applies linearly to each regular first lift $\theta v_\lambda,\theta v_\chi$. Purely regular terms use the split transverse condition, and their allowed top $\theta V$ is removable in the mixed local isogeny coefficient. This is the identical old-place verification for two independent variables.

The simultaneous prescriptions below use complete alternating matrices, not merely their $y$-rows. For a basis of $H$, take all genuine signed two-slot lifts and their reciprocals at the relevant old characters. Independent translations over the coefficient-splitting field exist for their bottom basis. At a prime where exactly one of the old labels has nontrivial inertia action, the double commutator $[[\tau,n_i],n_j]$ prescribes the $(i,j)$ top Weil cup entry and its negative transpose, fixing the other entries. In every other system the coefficient action of all three elements is trivial, so translations together with their cup primitives form a two-step nilpotent group there, on which the double commutator is trivial. This also fixes the auxiliary pure matching boxes, whose new labels split at each reserved place. The regular-prime Frobenius prescription with order-two scalar, zero translations and the two conjugate contributions, and pure matching through degree two, are exactly those of the cited proof. In particular one may prescribe simultaneously $C_{\theta,\chi}$ and $Q_\chi^t$ by writing $\chi=\mu+\nu$, reserving different places for $\theta$ and a fresh regular $\mu$, prescribing their mixed matrices on $\nu$ and arranging $Q_\nu^t=0$. If a third old regular label $\lambda$ with disjoint support is present, one *also* prescribes $C_{\lambda,\nu}^t$ independently at a prime of $\lambda$, with the same proof. All new labels split at $t$ and the fixed support/study places. Supports can be made disjoint.

## A nonzero original quadratic form

Suppose first $R\ne H$. For any $x\notin R$, choose an alternating form $C'$ with $C'(y,\cdot)=0$, $C'|_R$ nondegenerate on $R/ky$ and $C'(x,R)=0$. Extend a basis of $R$ by $x$ to make this choice; $\dim R/ky$ is even. Choose another alternating form $Q_*$ with $Q_*(y,\cdot)=-Q(x,\cdot)$, possible since $y\in R$. Use a single pure regular $\chi$ with $C_{\theta,\chi}=C'$ and $Q_\chi^t=Q_*$. At the common full conductor divide the actual points on the entire line by its minimum faithful depth; the point at the original center is nonzero up to omitted Euler units. Denote their two-slot point Kummers in the common $B$-coordinate over $K_\chi$ by $Y(a)$ with bottoms $P(a)$. The latter are a nonzero $H$-valued polynomial of degree at most $w_C+1$, the upper slot has degree at most $w_C+2$. These are the complete Fourier polynomials with the extra augmentation-ideal power, and their coefficients are linear combinations of the actual point Kummers, by interpolation and global restriction injectivity as in the pointification proof.

Writing $P(a)=\sum P_i a^i$, the true identity $(Q+aC'+a^2Q_*)P=0$ is a polynomial identity since $w_C+3<p$. Let $j$ be the least index with $P_j\ne0$. The coefficient $j$ gives $P_j\in R$. Coefficient $j+1$ restricted to $R$ gives $P_j=c y$, $c\ne0$; its full equation now gives $P_{j+1}\in R$. At $j+2$ on $R$, $Q_*(P_j,R)=0$, so $P_{j+1}=\mu P_j$. The full $j+2$ equation now gives $P_{j+2}\equiv c x\bmod R$. At $j+3$ on $R$ the term $Q_*(P_{j+1},R)$ vanishes and $C'(P_{j+2},R)=0$. Since $C'(x,R)=0$, the remaining ambiguity is in $ky$. As a result $P_{j+2}-\mu P_{j+1}\equiv c x\bmod ky$. The corresponding actual point Kummer $Y_{j+2}-\mu Y_{j+1}$ over $K_\chi$ is invariant, since its upper character shift is proportional to $P_{j+1}-\mu P_j=0$. It descends with its true usual local conditions and its negative Weil–Châtelet image is $c b_x$. Thus $b_x$ capitulates over $K_\chi$. Any $x\in R$ is a difference of two vectors outside $R$, so every $b_x$ capitulates in a finite regular compositum in this case.

## Zero original quadratic form

Suppose $Q=0$. Fix any $x\notin ky$. Choose an alternating $U$ on $H$ with radical $ky$ and an alternating $V_*$ with $V_*(y,\cdot)=-U(x,\cdot)$. Choose first one disjoint regular $\lambda$ with $C_{\theta,\lambda}=U$ by the old-inert marked prescription; its actual pure $Q^t_\lambda$ may be left as it is. Next choose a new regular $\chi=\mu+\nu$ satisfying
$$
 C_{\theta,\chi}=-Q^t_\lambda,\qquad
 C^t_{\lambda,\chi}=0,\qquad Q^t_\chi=V_* .
 \tag{2}
$$
For explicitness choose the $\theta$-row matrix of $\nu$ to be $-Q^t_\lambda-C_{\theta,\mu}$, its $\lambda$-row matrix to be $-C^t_{\lambda,\mu}$, and its $\mu$-row matrix to be $V_*-Q^t_\mu$. Use respectively the old inert prime, a prime of $\lambda$ and a prime of $\mu$ for the independent commutators. Pure matching for $\nu$ through order two completes (2). This uses two independent regular parameters; one of them can have arbitrarily many new marks.

Put $L=K_\lambda K_\chi$. Across the full $k^2$ affine plane use the common complete Hall points at every $\theta+A\lambda+B'\chi$ and divide by the minimum faithful depth on that whole finite plane. At $(0,0)$ the old point times the omitted regular units is nonzero, so the minimum is at most $w_C$, and the array of leading bottoms $P(A,B')$ is nonzero. All corresponding norm kernels identify with the fixed $B$ over $L$. The two-slot point Kummers $Y(A,B')$ over $L$ and their lower $P(A,B')$ are polynomial arrays in the two original variables as above, of total degree at most $w_C+2$ and $w_C+1$ respectively after full splitting. Coefficients of $Y$ are actual linear combinations of the original grid's point Kummers, by interpolation in the two variables, not arbitrary finite Selmer lifts. The two-variable form identity
$$
 Q_{\theta+A\lambda+B'\chi}\bigl(P(A,B'),\cdot\bigr)=0
$$
and the two-slot equivariance identity
$$
   \sigma Y(A,B')=Y(A,B')+
       s\big(A\lambda(\sigma)+B'\chi(\sigma)\big)\operatorname{res}_L P(A,B')
 \tag{3}
$$
hold as polynomial identities: they hold on the entire grid by the genuine global lifts/point equivariance, and their degrees in each original variable are less than $p$. Here $s$ includes the residual top slot with the fixed consistent frame.

Make the *formal polynomial substitution* $A=a$, $B'=a^2+t'$ in these already established identities. It is invertible as a substitution between the two polynomial rings. Let $m$ be the lowest $t'$ index such that $P^{[m]}(a)=[t'^m]P(a,a^2+t')$ is not the zero polynomial, and put $Y^{[m]}=[t'^m]Y(a,a^2+t')$. Such $m$ exists even if every actual graph value on the parabola vanishes. In the form identity all lower $P^{[i]}$ vanish identically, so the remaining equation uses (1) evaluated at $t'=0$, namely
$$
          (aU+a^4 V_*)P^{[m]}(a)=0,\qquad
          (U+a^3 V_*)P^{[m]}(a)=0.
 \tag{4}
$$
The second equality is polynomial cancellation, without division at any individual physical slope. Similarly the extra $s\chi(\sigma)P^{[m-1]}$ in (3) vanishes. Thus the upper action on $Y^{[m]}$ is exactly $s(a\lambda(\sigma)+a^2\chi(\sigma))\operatorname{res}_L P^{[m]}$. There is no one-variable degree bound required after substitution; coefficients remain genuine finite linear combinations of the original two-parameter point Kummers.

Let $j$ be the least power of $a$ in $P^{[m]}$ with nonzero coefficient. By (4) this coefficient is $c y$, $c\ne0$; the coefficients at $j+1$ and $j+2$ are multiples of $y$. Multiply both polynomials $P^{[m]}$ and $Y^{[m]}$ by a scalar polynomial $1+c_1a+c_2a^2$ chosen to kill these next two bottom coefficients. This preserves (3) at the selected $t'$ coefficient and preserves (4). Write $\widehat P,\widehat Y$ for these normalized polynomials. The $j+3$ equation gives
$$
           U(\widehat P_{j+3},\cdot)=-c V_*(y,\cdot)
                                      =c\,U(x,\cdot).
$$
Consequently $\widehat P_{j+3}\equiv c x\bmod ky$. By (3) the actual point Kummer $\widehat Y_{j+3}$ over $L$ is invariant: the $\lambda$ term uses $\widehat P_{j+2}=0$ and the $\chi$ term uses $\widehat P_{j+1}=0$. It descends uniquely by zero global finite-coefficient invariants. Its local conditions reflect since $L$ splits at $t$ and the old study/bad places, all ramified regular places have vanishing residual cohomology, and at unramified good places use point norm reflection. The projection of its physical Weil–Châtelet image to negative sign still restricts to zero (both conjugate representatives are actual points over $L$) and its $z$-multiple is exactly $cD(x)$. Injectivity of $z$ on the negative group identifies it with $c b_x$.

Taking a finite basis gives simultaneous capitulation of all the $b_x$ on a finite pure regular compositum, hence of $S_B[z^2]$. In the zero-quadratic case each individual target needs at most two new degree-$p$ directions, regardless of whether the original pure circle had any length-two blocks. No assertion about the heads at heights greater than two, or about a nonorthogonal corestriction from the same chosen field, follows from this signed point comparison.
