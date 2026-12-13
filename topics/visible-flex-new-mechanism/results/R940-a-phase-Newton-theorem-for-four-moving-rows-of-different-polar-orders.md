# A phase Newton theorem for four moving rows of different polar orders

**Proved, abstract implication.** We give sufficient estimates on a family of four differentials for solving the corresponding nonlinear phase equations. The two pairs may have different orders and may mix by an unknown-state-dependent matrix. The estimates use a single fixed complex strip. They require only **absolute** remainder bounds on the edges after removing the known oscillation, without exponential decay in the modulation index. We include the column normalization for the [four polar rows](./R940-pole-direction-and-eigenvalue-ratio-separate-at-the-first-fractional-order-of-the-singular-stresses.md). Verifying the varying-state hypotheses for the actual [closed-sphere map](./R940-four-analytic-scalar-functions-on-the-critical-strip-suffice-for-the-whole-nonlinear-closed-sphere.md) is a separate question.

## Spaces and hypotheses

Let $0<\mu<1$, $s_*=\tfrac12\log(1/\mu)$, $n_m=1+|m|$. Use $\pi$-periodic functions on the closed strip of half width $s_*$ holomorphic inside, with frequencies $e^{2im\tau}$. Use the norms
$$
      |f|_j=\sum_{m\in\mathbb Z} n_m^j\mu^{-|m|}|f_m|,
      \qquad \|x\|_j=\sum_m n_m^j |x_m|
$$
for functions and ordinary control sequences respectively. We use sums for all finite-dimensional norms. Norms of indices $j$ in this proof are nonnegative integer orders. Write $\Lambda^a$ for multiplication on frequency $m$ by $n_m^a$ and $D_a=\operatorname{diag}(I_2,\Lambda^a I_2)$ for fixed integer $a\ge0$. In each pair the first row has even parity and the second odd. The real reflection subspace obeys $f_{-m}=\overline{f_m}=P f_m$ with $P=\operatorname{diag}(1,-1,1,-1)$, and analogously for $x$. In particular there are two mean coordinates. One can also complexify these reflection subspaces.

The input $h$ belongs to a complex Banach space with an isometric angular translation $U_v$, $v\in\mathbb R/\pi\mathbb Z$. Use translation derivative norms $[h]_j$ given by the sum of the suprema of the Banach norms of $\partial_v^k U_v h$, $0\le k\le j$. We need these derivatives only on inputs for which they exist. Suppose $b(0)=0$ and $b(h)$ is a bounded analytic map on a ball into four functions in the closed-strip **supremum** norm. Let $M(h)$ be an analytic, uniformly invertible four by four multiplication matrix there, with it and its inverse bounded in that norm. Assume translation equivariance, for example
$$
                 b(U_v h)(\tau)=b(h)(\tau+v),
$$
and the same for $M$, with $M(0)$ constant. Assume the appropriate reality and reflection symmetries on the invariant inputs, so multiplication by $M$ maps the above real function space to itself on those inputs.

Suppose there are linear single-frequency controls $\Gamma_m$ from four coordinates into inputs, with $U_v\Gamma_m=e^{2imv}\Gamma_m$, and operator norm at most $C n_m^L$ for some integer $L$. At zero frequency use just the two allowed coordinates. The sum $\Gamma x=\sum_m\Gamma_m x_m$ preserves reality and reflection. We require the following two tests.

1. The frozen normalization holds:
$$
        M(0)Db(0)\Gamma_m
            =e^{2im\tau}\mu^{|m|}
                    \operatorname{diag}(I_2,n_m^{-a}I_2).               \tag{1}
$$
At zero use the two permitted columns.
2. On each edge $\tau=v\pm i s_*$ the following **demodulated difference** has a common bound over $m$ in the sup norm, on a complex neighborhood of zero:
$$
 Z_m(h;v,\pm)=e^{-2imv}\operatorname{diag}(I_2,n_m^a I_2)
       \big(M(h)Db(h)-M(0)Db(0)\big)\Gamma_m(v\pm i s_*).               \tag{2}
$$
Here the argument at the right means evaluation of the output function, with $\Gamma_m$ the constant input operator. In particular the weight $n_m^a$ uses the **input** mode in (2). Analyticity in $h$ follows individually and the common bound gives common Cauchy estimates on a smaller ball. Equivalently it suffices to bound the first term separately since (1) has the bound.

Let $H$ be any fixed real reflection-invariant smooth translation vector with $Db(0)H=0$. Then for every sufficiently small real $d$ there is a real reflection-invariant $x$ with
$$
                 b(dH+\Gamma x)=0,\qquad
                 \|x\|_{2D}\le C|d|^{19/12},                            \tag{3}
$$
where $D$ can be taken any sufficiently large fixed integer before reducing the size of $d$. In particular the correction is $o(d)$ in any preassigned finite list of translation norms. The construction uses a fixed sequence of control operators. The smoothing cutoffs tend to infinity at each fixed nonzero small $d$.

## Uniform inverse in phase

Write $h=dH+\Gamma x$. We have $[h]_j\le C_j(|d|+\|x\|_{j+L})$. Translation equivariance gives $Z_m(h;v,\pm)=Z_m(U_v h;0,\pm)$ because translating the column contributes exactly the removed exponential. On a smaller ball the derivatives in $v$ through order $j$ are therefore bounded by $C_j[h]_j$, uniformly in $m$. For $j=0$ use the vanishing at zero. For $j>0$ use Cauchy estimates on the input ball and the chain rule, with interpolation on the real translation circle. Explicitly each order $i$ of the input costs at most $C_j[h]_0^{1-i/j}[h]_j^{i/j}$, by Taylor differences or applying the scalar estimate to bounded linear functionals. Products of total order at most $j$ then have at most one high factor. The same estimates hold for $b$ and for $M-M(0)$.

Define the linear operator
$$
          T(h)y = {\cal W} D_a\big(M(h) Db(h)\Gamma y\big),
                 \qquad ({\cal W}f)_k=\mu^{-|k|} f_k .
$$
It acts on ordinary sequences. By (1), $T(0)=I$. For the matrix entries of $E=T(h)-I$ take the lower boundary for $k\ge0$ and the upper boundary for $k<0$. Its Fourier coefficient at $k$ already includes the full weight $\mu^{-|k|}$. Thus
$$
       |E_{km}|\le C n_{k-m}^{a}
         \sum_{\pm} |(Z_m(h;\cdot,\pm))_{k-m}|.                         \tag{4}
$$
Indeed $n_k^a/n_m^a\le n_{k-m}^a$. This argument does not divide a small opposite-edge trace by a small exponential. Integration by parts through $a+j+2$ derivatives on each edge and $n_k^j\le C_j(n_m^j+n_{k-m}^j)$ give
$$
             \|Ey\|_j\le C_j\big([h]_{a+2}\|y\|_j+
                                            [h]_{a+j+2}\|y\|_0\big).    \tag{5}
$$
The estimate is first for finite columns. The series converges in the indicated output norm by (4),(5). For $y$ with sufficient input regularity its sum coincides with the stated derivative by convergence in the Banach input norm and continuity of the individual output Fourier coefficients. For lower orders this defines the continuous extension of the matrix.

Choose $D\ge10(L+a+6)$ and $K=200D$. For a sufficiently small bound on $|d|+\|x\|_D$, the coefficient of the first term of (5) can be made at most $1/4$ at every order through $K$, with the whole norm at zero at most $1/2$. For an input with finite high norms, sum the Neumann series first at zero and then by (5) at the needed orders. This gives
$$
        \|T(h)^{-1}y\|_j\le C_j\big(\|y\|_j+[h]_{a+j+2}\|y\|_0\big).
$$
No smallness of the second coefficient at high order is needed. The inverse preserves the real reflection subspace. It is on that subspace that the identity at frequency zero was asserted.

Set $F(x)=b(dH+\Gamma x)$, suppressing $d$. Take
$$
                    Q_x f=T(h)^{-1}{\cal W}D_a(M(h)f).
$$
This is a right inverse of $F'(x)$ on sufficiently regular data. Indeed after the preconditioning the coefficients agree. Equality of the original functions follows by invertibility of $M$ and equality of Fourier coefficients. For $0\le j\le K-D$ we obtain
$$
 \begin{aligned}
 |F(x)|_j&\le C_j(1+\|x\|_{j+D}),\\
 \|Q_x f\|_j&\le C_j\big(|f|_{j+D}+(1+\|x\|_{j+D})|f|_D\big),\\
 |F'(x)y|_0&\le C\|y\|_D,\qquad
 |F''(x)(y,z)|_0\le C\|y\|_D\|z\|_D .                                  \tag{6}
 \end{aligned}
$$
In fact the derivative estimates along both edges give $|M|_j\le C_j(1+[h]_{j+2})$ and the corresponding bound for $b$. Use the product estimate from convolution with $\mu^{-|k|}$ submultiplicative, placing the polynomial weight on one factor at a time. This gives (6) since the multiplier $D_a$ costs $a$ orders. For the last two estimates use the chain rule along the real translation circle through order two on the bounded analytic first and second differentials, differentiating both state and directions, and sum on the two edges. This also proves the same low estimates along small straight segments. The construction does not differentiate a residual-dependent choice of row basis as part of $F'$.

## Convergence at fixed input

Use $d\ne0$, start at $x=0$, and put $N_0=|d|^{-1/(12D)}$, $N_{j+1}=N_j^{3/2}$. At the step with $N=N_j$ add the terms with $n_m\le N$ in $y=-Q_x F(x)$. The induction bounds are
$$
                   |F(x)|_0\le N^{-20D},\qquad \|x\|_K\le N^{6D}.
$$
They hold initially by $Db(0)H=0$ and the Taylor estimate through two edge derivatives, giving $|F(0)|_0=O(d^2)$ here. Keep the low ball of (5) by summing the changes.

By (6) the residual through $K-D$ is bounded by $C N^{6D}$. Hölder interpolation of the weighted sequence sums gives
$$
               |F(x)|_{3D}\le C N^{(-20+78/199)D},\qquad
               \|x\|_{3D}\le C N^{(12/199)D}
$$
using the small order-$D$ state for the latter. It follows that $\|y\|_{2D}\le N^{-19D}$ and $\|y\|_{K-D}\le C N^{6D}$ for sufficiently large $N_0$. Thus this is a genuine right inverse step in a norm controlling the input series, before truncation. The retained part has $K$ norm at most $C N^{7D}$ and the discarded part has $D$ norm at most $C N^{-192D}$. The high state therefore stays below $N^{9D}$ for the next step. By (6), the new residual at zero is at most $C(N^{-192D}+N^{-38D})\le N^{-30D}$. The low changes sum to at most $2 N_0^{-19D}$, closing the induction. The series converges in order $2D$ to (3) by continuity. The case $d=0$ uses $x=0$.

## Verification of the column test from two singular and two regular rows

Here are explicit sufficient conditions for (1),(2). They explain the different polynomial weights required of the two pairs. Write $\delta=10/3$, let $P_0$ be a sufficiently large multiple of six and put
$$
                  r_m=|m|^{-P_0}/3,\qquad
                  a=43P_0/6=(2\delta+1/2)P_0 .
$$
For positive large $m$ use the four unscaled radial moment tests of the four-row theorem at scale $r_m$, including the common factor $(2\pi r_m^2)^{-1}$ and angular factor $e^{-2im\theta}$. Denote these columns by $V_m$. Use conjugates for negative indices. Suppose under the moving row transform $M(h)$ the leading column table of $Db(h)V_m$ is
$$
 e^{2im\tau}
 \begin{pmatrix}
      A_m\operatorname{diag}(r_m^{-4},r_m^{\delta-4})&0\\
      0&B_m\operatorname{diag}(r_m^\delta,r_m^{2\delta})
 \end{pmatrix}.                                                        \tag{7}
$$
Here $A_m,B_m$ are independent of $h,\tau$, their norms at most $C n_m^C\mu^{|m|}$ and inverse norms at most $C n_m^C\mu^{-|m|}$. Suppose the errors in the first two rows on **all four** columns are at most $C n_m^C r_m^{-1/3}$ and those in the last two rows at most $C n_m^C r_m^{27/4}$ in closed-strip sup norm on the complex ball. Polynomial exponents here must be independent of $P_0$. For the fixed background (7) and these estimates follow from the four-row theorem, after a constant row recombination. They must also hold on the stated ball for using this criterion.

Multiply on the right by the inverse of the constant block matrix in (7), and then by $\mu^{|m|}\operatorname{diag}(I_2,n_m^{-a}I_2)$. The two blocks of the total right multiplier have sizes at most
$$
                C n_m^C r_m^{2/3},\qquad C n_m^C r_m^{1/2},
$$
respectively. Apply the **input-index** row weights of (2). The four error blocks are bounded up to polynomial factors by
$$
                 \begin{pmatrix}
                    r_m^{1/3}&r_m^{1/6}\\
                    r_m^{1/4}&r_m^{1/12}
                 \end{pmatrix}.                                         \tag{8}
$$
For example the lower right exponent is $27/4+1/2-43/6=1/12$. All four bounds shrink by choosing $P_0$ sufficiently large. At zero input translation equivariance gives just one phase frequency. Reading that frequency on its growing edge after demodulation gives identity plus a small matrix by (8). Postmultiply the columns by the inverse of this constant near-identity matrix. This gives (1) exactly and preserves (2). The norms of the raw radial tests in any fixed power-weighted finite derivative input norm are bounded by some $C n_m^L$ now that $P_0$ is fixed. The same holds for the normalized columns. The parity construction is by the actual inverse at zero on the span of the four radial weights, which is preserved by conjugation and angle reversal; the prescribed output symmetries therefore give the corresponding input symmetries. Low modes can be handled by any finite set of equivariant right inverses with the specified mean conditions. Their analytic bounds on a smaller ball are automatic. This proves the criterion and the phase theorem.
