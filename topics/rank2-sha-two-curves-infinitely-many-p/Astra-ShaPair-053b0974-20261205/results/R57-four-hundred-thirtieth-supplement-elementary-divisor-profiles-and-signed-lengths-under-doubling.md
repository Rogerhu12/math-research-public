# R57.430. The four elementary-divisor profiles and signed lengths under doubling

Let $G,p\in\mathcal P_\gamma$ be as in R429 (so $G$ here denotes the group of labels). Take $p$ sufficiently large and set $s=(p-1)m/2$, $m$ a positive integer. For clarity, in this note write $B_e(s)$ for the finite Bloch–Kato group of the diagonal lattice at label $e$. Let
$$
  S_r=\bigoplus_{d=r,\,30003/r}\operatorname{Sel}_{p^\infty}(E_d/\mathbf Q),
  \qquad c_r=\operatorname{corank}_{\mathbf Z_p} S_r.
$$
All Selmer groups on the right are usual. For each $r$, there are finitely many affine functions with integer slopes and intercepts such that, for all sufficiently large $v_p(m)$, the elementary divisors of
$$
                              B_{r*\gamma^m}(s)                       \tag{1}
$$
have exponents exactly the values of those functions at $v_p(m)$, omitting zeros. There are exactly $c_r$ positive slopes, all other slopes zero. The constant factors are exactly the nontrivial elementary divisors of $S_r/S_{r,\mathrm{div}}$. The same list works for odd and even $m$. In particular $c_{137}=4$ holds precisely when **both** original primaries are finite at $p$. The slopes need not have sum $c_r$ by this proof.

## 1. A single analytic matrix, including the ground point

Let $\Psi_r^0$ denote the conjugate inducing line of R424 at weight zero with label $r$, so that its induction is the direct sum of the two elliptic Tate representations. On $G_M$, let $U$ be the conjugate of the varying angular product at $(p-1)/2$, divided by the pullback of $\tau_\gamma$. It lies in $1+p\mathbf Z_p$ by R429 §3. In the branch of $\Psi_r^0$, specialize R424's compact matrix along the characters
$$
                   \Psi_r^0 U^X,\qquad X\in\mathbf Z_p.
$$
They land in the same finite component since the variable is pro-$p$ with torsion-free image. The matrix $P_r(X)$ has entries in $\mathbf Z_p\langle X\rangle$: all the lines are split, so choose the original coefficient ring $\mathbf Z_p$ before extending periods, and the three augmentation coordinates specialize to power series of Gauss norm at most $p^{-1}$ by the exponential series. At positive $X=m$ the character is exactly the one giving (1): the Teichmüller sign in the angular power and the label cancel. The specialization argument of R424 therefore gives the Pontryagin dual of (1) as its cokernel. The determinant is not identically zero by R426 and R429.

At $X=0$ no determinant nonvanishing is needed. Integral duality and the same specialization identify the cokernel with $S_r^\vee$: the two quadratic idempotents now split the induced discrete representation exactly at every depth, and the connected and étale lines recover the two usual local conditions as in R423 (4). Thus its rank over $\mathbf Z_p$ is $c_r$. This also shows that the constant and varying elementary divisors are those of the same integral presentation.

For every size $i$, the sum of the $i$ smallest exponents, including zeros, is the minimum valuation of the $i$-minors. Each nonzero minor is $X^j f(X)$ with $f(0)\ne0$, so for $v_p(m)\gg1$ it contributes $jv_p(m)+v_p(f(0))$, uniformly in the unit part. The minimum of a finite set of affine functions is eventually one of them. Successive differences give the asserted functions. The slopes are the Smith exponents over $\mathbf Q_p[[X]]$ by the same minors argument applied to $X$-order. Thus precisely $c_r$ slopes are positive by reduction at $X=0$ over $\mathbf Q_p$. Before those positive exponents begin, each sum is given by the minimum valuation of the corresponding minors nonzero at zero, which proves the assertion about the finite factors.

Write $J_r=\operatorname{ord}_{X=0}\det P_r(X)$. This is the sum of the slopes, so $J_r\ge c_r$. By R429 the total length is $2v_p(u_{r*\gamma^m}(s))$; evaluating at successive depths proves $J_r$ even. In particular for $\gamma=137$ and odd $m$ of sufficiently large depth, $Q(s)=u_{137}(s)/u_1(s)$ satisfies
$$
            v_p(Q(s)Q(as))=0\qquad(2\mid a,\ a>0,\ p\nmid a),        \tag{2}
$$
since $c_1=0$ and $S_1=0$ for these primes by R428, and the full lists for the other branch agree. This exact cancellation at two different weights does not require a choice of period unit.

## 2. A single signed expression with all four labels

The base $10001$ is not a unit row. Indeed $E_{10001}$ has the rational point
$$
        (73\cdot10001/64,\ 3\cdot10001^2/512).
$$
Substitution uses $73^2-64^2=9\cdot137$. It is nontorsion by Nagell–Lutz since its abscissa is nonintegral. Its sign is positive, so its usual $p^\infty$-Selmer corank is at least two by T. and V. Dokchitser, [*On the Birch–Swinnerton-Dyer quotients modulo squares*](https://arxiv.org/pdf/math/0610290) (2010), Theorems 1.4 and 4.19. In particular $c_{10001}\ge2$ (the other member of this pair is $E_3$). The group $S_{73}$ is zero for sufficiently large $p$ by R428.

Define the character $\epsilon$ of the label group to be 1 on $\{1,73\}$, $-1$ on $\{137,10001\}$, and put
$$
     W(s)=\left|\frac{u_{137}(s)u_{10001}(s)}
                             {u_1(s)u_{73}(s)}\right|.
$$
For every $m\ge1$, $n=1+v_p(m)$, R429 gives
$$
     \epsilon(\gamma)^m v_p(W(s))
        \ge\frac12\sum_{d=137,219}\operatorname{length}_{\mathbf Z_p}
              \operatorname{Sel}_{p^n}(E_d/\mathbf Q)+n.
$$

Indeed torsion of order dividing $p^n$ in a discrete usual Selmer group comes from the usual finite Selmer group by the multiplication sequence and Kummer conditions. Thus the extra pair supplies length at least $2n$. The lower bound is at least $3n$ always and $5n$ under failure of G1. At sufficiently large depth the left side is exactly affine in $v_p(m)$ with slope $(J_{137}+J_{10001})/2$ by §1. Again, no upper bound separating those two thresholds is asserted.