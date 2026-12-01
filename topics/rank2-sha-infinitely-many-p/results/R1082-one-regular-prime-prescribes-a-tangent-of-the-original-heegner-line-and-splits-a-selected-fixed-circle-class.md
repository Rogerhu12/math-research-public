# One regular prime prescribes a tangent of the original Heegner line and splits a selected fixed-circle class

**已证明。** 固定达到最小忠实深度的实际分裂圆 $J$ 与一个指定正号通常残类 $x$。一组正密度的单个新素数 $q$ 即可使完整有号 Heegner 点在 $J,J_q$ 所成平面上的斜率首值张成 $x$；其在固定 $A_J$ 的通常群中的像在纯度 $p$ 域 $J_q$ 上消失，而原 $E$ 上的 Weil–Châtelet 像在度 $p^2$ 域 $JJ_q$ 中消失。证明给出一个统一线性同构，把真实傅里叶斜率切向量与可独立处方的双层 Frobenius 杯积值相联。若所取正点与固定负点已在 $A_J$ 的通常群中非零配对，该负点的残类不可能同时是这条纯圆的通常余限制。

Use the sufficiently large common $p$, $E=E_{137}$ and $K=\mathbf Q(\sqrt{-7})$ of the second-variation theorem. Write $S=\operatorname{Sel}_p(E/K)$, $S^-=ky$ with $y=\kappa_p Z$ the fixed negative point, $d=\dim S^+$ and $k=\mathbf F_p$. Fix the same least-depth center $J/K$, its marking $\eta_0$, its primitive positive residual class $u$, and the actual $\widetilde u$ and $\widetilde v_1,\ldots,\widetilde v_{d-2}$ on the two reciprocal slots of its integral norm-kernel lattice. The $v_i$ complete $u$ to a basis of $\ker B_0(\cdot,y)$. All lifts, cochains, orientations and tame datum are held fixed. [The full second variation](R1082-the-full-second-variation-of-the-marked-split-circle-point-and-the-exact-two-slot-faithful-group.md)

## One map independent of the finite compositum used to compute it

Consider the $k$-space $\mathcal X$ spanned by the elementary regular ring characters $\eta_q$ at the permitted new split primes. Require each to split the fixed control places, take $q$ split in $J$, $p\parallel q-1$, and prescribe scalar $-1$ at $V=E[p]$, with zero Frobenius translations on the original $S$-basis and the two-slot lifts. We allow arbitrary old and top cochain values. Distinct primes give linearly independent characters by ramification. With the signs fixed in the two-slot calculation let
$$
 F(\chi)=\big(B_\chi(u,y),\
        C_\chi(\widetilde u,\widetilde v_1),\ldots,
        C_\chi(\widetilde u,\widetilde v_{d-2})\big)\in k^{d-1}.
$$
The rows are additive sums of the true local invariants at the supporting primes. For a *single* $\eta_q$ the joint Heisenberg prescription allows arbitrary values of all coordinates. Indeed the commutators of two bottom translations first prescribe the whole original row and fix all the two-slot translations, even if they change a top cochain value. The commutator of a top-only and a bottom translation then independently corrects each top value leaving all bottom cochains invariant. One may fix arbitrary additional values of the old row on a chosen complement of $ku$ in $S^+$. The prime-to-conjugate-prime radicals, the splitting at the center and the exact cyclotomic step are those of the two preceding proofs. Thus for each prescribed vector of values there is a positive-density set of rational primes, for fixed $p$ and the fixed base data. [The simultaneous prime and local lifting formulas](R1082-a-prescribed-regular-prime-obstruction-and-strict-descent-from-every-shallow-odd-heegner-depth.md)

For each finite set of these primes take the actual product conductor, the original two $32$ flags, the full $137$ genus, and all the prime-to-$p$ Hall traces. Normalize the common center by $\prod_q(a_q(E)-2)^{-1}$. For the marked raw Fourier sum along $\eta_0+\sum a_q\eta_q$, let $P(\mathbf a)$ denote its residual point Kummer after division by its common minimal power $s^r$, $r=w+1$. This polynomial includes zeros and has total degree at most $r<p-1$. For $\chi=\sum b_q\eta_q$ define
$$
          D(\chi)=\partial_{\mathbf b}P(\mathbf 0)\bmod ku
                         \quad\in S^+/ku .
$$
This gives one $k$-linear map on $\mathcal X$. To check compatibility when another prime $l$ is introduced with zero character coordinate, take the actual full norm of the added circle. The Euler multiplier on the smaller Fourier tensor is
$$
 a_l(E)-\exp\big(s(\eta_0+\textstyle\sum a_q\eta_q)(\operatorname{Fr}_{\mathfrak l})\big)
       -\exp\big(-s(\eta_0+\textstyle\sum a_q\eta_q)(\operatorname{Fr}_{\mathfrak l})\big).
$$
Its constant coefficient is $a_l(E)-2$, independently of every $\mathbf a$. Removing this common normalization gives exactly the former residual polynomial, not just its value at $\mathbf0$. At the center itself the multiplier is a scalar on every slot because $l$ splits in $J$. These computations use the two horizontal labels of the split Euler relation and retain the two original signed flags. Artin origins are compatible under traces. More generally any residual shift by a unit having constant coefficient one changes neither this normalized residual polynomial nor its derivative. Linear differentiation on each finite parameter space now proves the claimed linearity on their union.

There is a unique isomorphism
$$
             \mathcal L:k^{d-1}\xrightarrow{\ \sim\ } S^+/ku
            \quad\text{such that}\quad D=\mathcal L F.               \tag{1}
$$
Indeed if $D(\chi)=0$, the first variation of the leading point belongs to $ku$. Differentiating the first global identity gives $B_\chi(u,y)=0$. Subtract the corresponding scalar multiple of the actual three-slot center lift before dividing the derivative by $s$. As in the full second-variation proof, this gives the required $\chi$-lift of $\widetilde u$, finite at every fixed control place. The global Brauer identities against all the $\widetilde v_j$ give $C_\chi(\widetilde u,\widetilde v_j)=0$. This implication does not presume that the individual first rows of the primes in $\chi$ vanish; it uses only $D(\chi)=0$, the common polynomial and the fixed mixed-slot test. Thus $\ker D\subseteq\ker F$. As $F$ is onto and $S^+/ku$ has dimension $d-1$, both maps have rank exactly $d-1$ and their kernels coincide. This proves (1). The isomorphism depends on the fixed center and the indicated bases and cochains. Computing it requires only $d-1$ linearly independent actual test rows and their honest complete point derivatives.

## The pure order-$p$ field and the degree-$p^2$ field

Fix $x\in S^+$ and prescribe $F(\eta_q)=\mathcal L^{-1}(x\bmod ku)$ at one prime. For each such $q$, $P(0)=u$ and $\partial_a P(0)$ differs from $x$ by a multiple of $u$. The derivative of a degree-$<p$ polynomial at zero is a $k$-linear combination of its $p$ values, by interpolation over $k$. Therefore $x$ lies in the span of the actual $P(a)$ on the single parameter line. Each nonzero value is the primitive residual point Kummer on the true circle $J_a$ cut out by $\eta_0+a\eta_q$ and having the same minimal depth, with a nonzero normalizing scalar; zeros contribute nothing. For $x\in ku$ this includes the center itself.

Put $C=J_q$ and $W=JC$. Every $J_a C$ equals $W$. Moreover all the integral norm kernels $A_{J_a}$ become the same norm kernel $A_J$ over $C$: restriction of scalars commutes with this base change, and the generator of $\operatorname{Gal}(W/C)$ maps to the same preferred generator of $\operatorname{Gal}(J_a/K)$ for all $a$ since its $\eta_0$ coordinate is one. These actual identifications act as the identity on the diagonal $E[p]=A_{J_a}[z]$. Hence every $\operatorname{res}_C P(a)$ is in the point Kummer image of the *same* $A_J(C)/z$. By linearity,
$$
             \operatorname{res}_{C/K}\delta_J(x)=0
                      \quad\text{in } H^1(C,A_J),
$$
where $\delta_J:S\to\Sha(A_J/K)[z]$ is the map from the true Kummer sequence of this fixed lattice. On restricting from $C$ to $W$, the integral diagonal calculation puts all the $\operatorname{res}_W P(a)$ in the elliptic point Kummer subgroup $E(W)/p$. The image of $x$ in $\Sha(E/K)[p]$ therefore dies over $W$. In particular every individual class in this latter group has a degree-$p^2$ elementary abelian splitting field of this form, with $J$ fixed and a positive-density one-prime choice for the other factor: the negative base Selmer line already consists of points. No single $q$ is asserted to split the whole group.

For comparison with the corestriction question, if $B_0(x,y)\ne0$, differentiation of the global first-order identity implies that the required new prime has
$$
                B_q(u,y)=-B_0(x,y)\ne0.
$$
The same obstruction prevents the negative residual class from lifting to two reciprocal slots on this pure $C$. In particular it cannot be the usual elliptic Selmer corestriction from $C$: by Shapiro that corestriction would give a lift of $y$ through the augmentation $k[C]\to k$, and projection to its first two powers of the augmentation ideal gives the prohibited two-slot lift. At the fixed control places $C$ splits; at its ramified primes the residual $H^1$ vanishes; elsewhere the unramified point norm comparison gives the projected finite local condition. Equivalently, when the nonzero Cassels–Tate pair of the preceding theorem is used, simultaneous corestriction of the corresponding negative $A_J$ class would contradict the displayed capitulation by restriction-corestriction adjunction. Thus the affirmative one-prime prescription and the fixed local conditions that accompany it are both on the same circle. The ordinary group of the original curve over the base field can still have a divisible component.
