# A nonzero marked derivative through every zero-mass degree-seventeen section

Fix $E:y^2=x^3+B$ with $B=17$, $dz=dx/(2y)$, $X=x^3$, and $t=-x/y$. Take any ordinary prime on the strong ray in [the three reflected unit moments](2026-12-07-the-three-reflected-degree-seventeen-unit-moments.md), with the same formal group and period $\Omega_p$. Write $\nu_F$ for the measure with Amice series $F(\Omega_p\log(1+Z))$. The formal parameter $t(\Omega_p\log(1+Z))=t(\beta(Z))$ likewise gives an integral measure $\nu_t$. Put $G=\mathbf Z_p^\times$ and $\ell(w)=\log_p\langle w\rangle/\log_p(1+p)$ on $G$. Denote by $J_G(H)$ the integral of $\ell$ on the units against $\nu_H$.

The source space is $H_0=\sigma^{17}xy\langle1,X,X^2\rangle$. Its zero-at-origin plane is precisely
$$
 W=\{\sigma^{17}xy A(X):\deg A\le1\}.
$$
On the ordinary ray the unit mass of each such section is zero by the original degree-17 transfer. For $A$ in this plane of polynomials, set
$$
 F_A=-\sigma^{17}(X+B)A(X),\qquad H_A=t F_A=\sigma^{17}xy A(X).
$$
Then $F_A\in H_5=\sigma^{17}\langle1,X,X^2\rangle$, and the original factor $U$ is $H_{X-8B}$.

## An exact all-depth derivative in the marked dilation

For $a\in\mathbf Z_p$, define the genuine additive convolution evaluation
$$
 \mathcal A_A(a)=
 \int_{\substack{u,v\in\mathbf Z_p\\u+av\in G}}
 \ell(u+av)\,d\nu_{F_A}(u)\,d\nu_t(v).
$$
It is analytic on each residue ball $a_0+p\mathbf Z_p$: the domain agrees with the fixed congruence $u+a_0v\in G$, and on this domain the change in the logarithm has uniformly convergent Taylor expansion in $(a-a_0)v/(u+a_0v)$. Its derivative is exactly the integral of $v/((u+av)\log_p(1+p))$. Equivalently the marked Amice transform is $F_A(z)t(az)$, where a $p$-adic $a$ acts by multiplication on the formal group. In particular $\mathcal A_A(1)=J_G(H_A)$.

Since $D=d/dz$ gives $Dt=(X-2B)/(X+B)$, the apparent poles in the marked derivative at $a=1$ cancel:
$$
 F_A Dt=-\sigma^{17}(X-2B)A(X)\in H_5.
$$
The measure $v\,d\nu_t(v)$ has Amice transform $\Omega_p(Dt)(z)$. Taking its additive convolution with $\nu_{F_A}$ and applying the inverse-unit moment therefore proves the equality
$$
 \boxed{\mathcal A'_A(1)=
  {\Omega_p\over\log_p(1+p)}\,N_p\big(-\sigma^{17}(X-2B)A(X)\big),\qquad
 N_p(H)=\int_G w^{-1}\,d\nu_H(w).}
$$
All quantities in the integral are in the original ordinary embedding. This calculation retains the unit condition on the **sum** $u+av$.

The map $A\mapsto (X-2B)A$ is injective. By the reflected unit-moment theorem, $A\mapsto\mathcal A_A'(1)$ is injective over $\overline{\mathbf Q}$ on the whole two-dimensional plane. In particular, the ratio of the two first derivatives for independent algebraic $A_1,A_2$ is outside $\overline{\mathbf Q}$. If $J_G$ vanishes on $W$, then $a=1$ is an exact simple zero of $\mathcal A_A$ for every nonzero algebraic $A$, including the original $U$-presentation. In a sufficiently small punctured $p$-adic neighborhood of $1$ the corresponding marked values are nonzero. This conclusion allows that the value at $a=1$ itself vanishes.

## Two honest returns and their degree bound

For $\delta^2=-3$, $\operatorname{Im}(\delta)>0$, the actual CM isogeny has
$$
 x(\delta z)=\delta^{-2}x(X+4B)/X,\qquad
 y(\delta z)=\delta^{-3}y(X-8B)/X .
$$
These follow from the cubic isogeny with kernel $x=0$, followed by the scaling from $B'=-27B$ back to $B$; the leading terms fix the sign of the differential. Consequently
$$
 t(\delta z)=\delta\,t(z)(X+4B)/(X-8B).
$$
For the *same* $F_{X-8B}$ the marks $a=1,\delta$ give the two independent sections $H_{X-8B},\delta H_{X+4B}$ of $W$. Thus simultaneous vanishing of the two zero-mass slopes is equivalent to $\mathcal A_{X-8B}(1)=\mathcal A_{X-8B}(\delta)=0$. The labels lie in different residue balls for every prime under consideration: $\mathrm N(\delta-1)=4$. The uniform simple-derivative assertion in the preceding section concerns the ball about $1$.

The duplication formula gives a second presentation of the original $U$:
$$
 t(2z)={-2xy(X-8B)\over X^2+20BX-8B^2},\qquad
 \sigma^{17}(X^2+20BX-8B^2)t(2z)=-2U.
$$
This changes the first marked factor. For a fixed nonzero degree-17 section $F$ and a nonzero algebraic CM endomorphism $[a]$, global regularity of $F(z)t(az)$ requires $F$ to vanish at all inverse images under $[a]$ of the three nonzero two-torsion points. They are $3\mathrm N(a)$ distinct simple poles in characteristic zero. The section has precisely $17$ zeros with multiplicities, hence $\mathrm N(a)\le5$. This bounds direct returns with a globally regular product, independently of $p$. It leaves open a comparison using a nontrivial trace of the meromorphic product.

The original rank-two condition in [R295](../results/R295-jzero-original-ordinary-central-square-and-full-selmer-bridge.md) is the ordinary weight derivative of the degree-34 section $S=UV$. Neither variation of the auxiliary dilation $a$ nor the restriction of the unary functional to $W$ supplies that derivative here.
