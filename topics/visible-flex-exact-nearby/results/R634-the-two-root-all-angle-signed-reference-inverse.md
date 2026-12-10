# An inverse with all angular couplings at the two leading roots

Keep the original [true directional density and separate faces](R634-separate-the-two-true-faces-on-every-directional-mask.md). Add the complete unequal-scale mixed Bessel terms of both actual leading angular functions, with both temporal carriers. We also restore the exact Wronskian normalization on the directional density. **On every mask of orders at least 355 this combined reference has signed relative real part greater than .241, and raw inverse norm less than 7.103.** The inverse and the same real-part bound include all feedback through any subset eliminated inside this reference.

## The operator in dephased units

Use $N_j=-\pi j\alpha$, $\mathsf Z_j=(6j/W_j)^{1/2}$, $a_j=(2j/W_j)^{1/2}(3j)^{-1/6}$, $D_j=j$, $\xi_j=2|\cos N_j|$, and write $s,c$ for the diagonals $\sin N_j,\cos N_j$. Keep $R,U,B$ of the directional proof. Write $M_S,M_N$ for multiplication by the complete southern and northern root coefficients on their respective common angular circles, compressed to orthonormal cosine modes (or the corresponding orthonormal signed-mode embedding). Translations of the endpoint bases are allowed by conjugation. In particular the sum-frequency entries must be kept. The order-zero angular mode does not enter this compression.

Let $K_L(M), K_P(M)$ denote the [two proved Schur multipliers](R634-the-complete-unequal-scale-mixed-Mellin-row.md) acting on $M$, in the order row over column. In the real endpoint bases define
$$
 \begin{split}
 T={}& 2Dc+\mathsf Z(UB-2Dc)\mathsf Z\\
 &-a\left[sK_L(M_S)+cK_P(M_S)+K_L(M_N)s+K_P(M_N)^*c\right]a. \tag{1}
 \end{split}
$$
In the southern inward clock the left height is $L$, the right height $sL+cP$. At the northern end these roles are reversed, giving the adjoint in the last term, while the $L,L$ kernel is self-adjoint. For example, before Mellin rescaling the mixed product on the south has prefactor $-2\sqrt{mn}/\sqrt{W_mW_n}$ multiplying the kernel integrand $2A(3m t)L(3n t)-D_A(3m t,3n t)$ for angular orders $m,n$. This is the symmetric raw normalization with diagonal $-2j\int R_{3j}UL_{3j}$. The $D_A$ part is assigned to the plane reference; the reflected plane is included in (1). This definition does not assume that the true physical propagation equals a half-line Bessel integral. In particular any same-carrier opposite-spatial-sign component absent from the chosen directional row still belongs to the physical difference.

Center the complete coefficients at $4.785$ and $46.575$, respectively. From the [two root bounds](../notes/2026-12-10-e68bc6c3-R634-both-mixed-robin-root-means-on-the-retained-list.md) the physical pure terms are each less than $.000002$ in absolute value and
$$
 \|M_S-4.785I\|+\|M_N-46.575I\|<12.96.
$$
These are multiplication-norm bounds on the entire circle; they apply also to projections retaining both spatial signs. The center of (1), using $c_0$ of the directional proof and initially setting $\mathsf Z=I$ only on its constant directional term, is
$$
 \Delta_j=2j\cos N_j+(2c_0/3)\sin N_j-A_j\cos(N_j+\pi/6),
 \quad A_j=51.36\,C_B a_j^2 .
$$
Indeed $k_L(0)=-C_B/2$ and $k_P(0)=\sqrt3 C_B/2$. This is exactly the center covered by the mixed diagonal test since $c_0/(3\pi)$ lies in the tested interval. Thus $p_j=|\Delta_j|>1.284499887$ for $355\le j<4096$ and $p_j>.58427$ thereafter. Set $J_j=\operatorname{sgn}\Delta_j$, $H_j=p_j^{-1/2}$.

## Simultaneous all-mask price

For an arbitrary vector $y$ of finite support pair (1) with $Jy$. The previously separated body and face error, now tested on $\mathsf Z y$, costs at most
$$
 (2\cdot .348909128983/3)\|y\|^2+4.790431\|y\|\|\xi y\|.
$$
The lost directional center is at most $4.40\cdot2.55/(6j)$ on the diagonal. The complete centered $L,L$ pair costs at most $.841\cdot12.96\|a y\|^2$ by applying the multiplier norm with the factors $s,J$ on the indicated sides. The other pair costs at most
$$
 2.164\cdot12.96\|a y\|\|a c y\|
 \le \frac{2.164\cdot12.96}{6\cdot10.2}\|y\|\|\xi y\|,
$$
since $a_j^2\le[3(3j)^{1/3}]^{-1}$. The combined mixed charge is less than $5.25\|y\|\|\xi y\|$. Use a single Young parameter $.020$ for both bands, giving
$$
 \Re\langle y,J T y\rangle\ \ge\
 \sum_j\left(p_j-u_j-131.25\,\xi_j^2\right)|y_j|^2 ,
 \quad u_j=\frac{2(.348909128983)}3+.0525+
 \frac{4.40\cdot2.55}{6j}+\frac{.841\cdot12.96}{3(3j)^{1/3}} . \tag{2}
$$
This inequality prices cross-band terms before splitting the scalar estimates.

Use the following outward endpoints. In a band starting at $j_0$, $d$ is a lower bound on $p$, $A$ bounds $A_j$, $u$ bounds $u_j$, $a_*=j_0-.434A$, and $b_*=4.40+A/2$.

| $j_0$ | Lower cube root | $d$ | $A$ | $u$ | Fee at $d$ | Fee at $2a_*-b_*$ |
|---:|---:|---:|---:|---:|---:|---:|
|355|10.2|1.284499887|1.86|.646562|.53900|.74767|
|4096|23.07|.58427|.82|.443046|.75869|.06419|

Indeed $|(2j-\sqrt3 A_j/2)\cos N_j|\le p_j+4.40+A_j/2$, hence $\xi_j\le\min(2,(p_j+b_*)/a_*)$. The fee is $(u+131.25\min(4,(p+b_*)^2/a_*^2))/p$. It is convex up to the transition, then decreasing. All entries follow by rational substitution. Inserting $y=Hx$ gives $\Re\langle x,HJTHx\rangle>.241\|x\|^2$ for nonzero vectors. The normalized matrix is bounded since all perturbations of the diagonal are bounded; it and its adjoint have the same real-part bound. Undoing the weights gives the inverse estimate $1/(.241\cdot.58427)<7.103$ with the maximal diagonal domain recovered from the equation. Complementary zero-output extension gives the same bound for arbitrary Schur eliminations, since the added coordinates have zero paired output.

Thus, in these units a sufficient remaining high-row test is a joint negative real part of $HJ(T_{\rm physical}-T)H$ strictly smaller than $.241$ in norm of forms. One can also debit (2) mode by mode. The true finite-clock replacement, density variation away from both roots, all additional histories, cap responses and low and control couplings are not certified by this reference inverse.
