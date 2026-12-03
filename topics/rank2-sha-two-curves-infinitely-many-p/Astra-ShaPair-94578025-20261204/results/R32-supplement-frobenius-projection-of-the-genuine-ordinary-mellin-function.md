# R32 supplement. Frobenius projection of the same ordinary Mellin function and its true angular inverses

**已证明（中间结果）。**

Keep the source, maps, fixed integer $u$, and all sufficiently large primes $p\equiv1\bmod4$, $(30003/p)=-1$, of [the ordinary single-map comparison](R32-the-same-original-map-on-a-positive-density-ordinary-ray.md). Write $c_i=f_{i,4}$ and $c=c_1/c_2\in\sqrt{30003}\,\mathbf Q(i)^\times$. In the chosen split embedding $f_{i,m}/c_i\in\mathbf Q_p$ for every $m$ and $\sigma(c)=-c$ for unramified arithmetic Frobenius $\sigma$. Choose the coefficient ring $W=W(\overline{\mathbf F}_p)$, containing the original unramified marked data and the ordinary periods. All rigid power series in $T$ below are bounded on the open unit disk.

## Frobenius acts on the full actual Mellin function

There is a single $\beta\in\mathbf Z_p^\times$ such that $\sigma(C)=\beta C$ for the common $X=C\log q$. Indeed the canonical source as an unmarked family $E_{1,t}$ and $X=X_1(t)$ are rational. The ordinary deformation parameter $q$ is obtained by evaluating the Serre–Tate pairing on its chosen étale Tate generator and its dual generator. Frobenius sends each generator to a $\mathbf Z_p^\times$ multiple over the original rational special fiber. By bilinearity the resulting germ is $q^v$ for the product $v\in\mathbf Z_p^\times$, in the unchanged variable $t$. The identity $X=C\log q$ and $X^\sigma=X$ give $\beta=v^{-1}$. Prime-to-$p$ marked sections over the formal disk do not change this underlying pairing. The two original rows have the same $C$ on the common deformation. No choice of an algebraic $C$ is required.

Write $\omega$ for the Teichmüller character and $\lambda_p(x)=\log_p(x)/\log_p(1+p)$. On each $a\bmod p-1$, the bounded unit $D_a(T)=\omega(\beta)^a(1+T)^{\lambda_p(\beta)}$ belongs to $\mathbf Z_p[[T]]^\times$. For the true Mellin transforms of [R12 (1)](R12-the-ordinary-first-shell-of-the-same-original-elliptic-germs.md) there is an equality of entire power series
$$
          \sigma(H_{i,a})=\frac{\sigma(c_i)}{c_i}\,D_a(T)\,H_{i,a}.         \tag{1}
$$
The left hand action is on coefficients. Indeed apply $\sigma$ to (4) of the preceding comparison and use $\sigma(f_{i,m})=(\sigma(c_i)/c_i)f_{i,m}$, $\sigma(C)=\beta C$. For $m\equiv a\bmod p-1$, $\beta^m=D_a(T_m)$. Letting growing $m$ tend to any $s\in\mathbf Z_p$ as there shows equality at every $T=(1+p)^s-1\in p\mathbf Z_p$. All errors $O(p^{m-1})$ retain that valuation under $\sigma$. The analytic identity principle proves (1) on the whole disk, including identically zero branches.

Set $Y_a=H_{F,a}=H_{1,a}+uH_{2,a}$ and $d_a=(\sigma(c_2)/c_2)D_a$, a bounded integral unit for the primes considered. Since $u\in I$ is fixed by $\sigma$ at a split prime, (1) and $\sigma(c)/c=-1$ give the explicit projections on the *same* disk
$$
 H_{1,a}=\tfrac12(Y_a-d_a^{-1}\sigma(Y_a)),\qquad
 uH_{2,a}=\tfrac12(Y_a+d_a^{-1}\sigma(Y_a)).                              \tag{2}
$$
For every $\sigma$-stable ideal $\mathfrak b$ in $W[[T]]$, membership $Y_a\in\mathfrak b$ is therefore equivalent to membership of both individual transforms. In particular this holds for extensions of all ideals of $\mathbf Z_p[[T]]$; it applies to $p$-power-accuracy ideals involving any coefficient truncation. As $2,u,d_a$ are units this statement loses no precision.

One can also place the two series in a common rational integral lattice. There exists $V_a\in W[[T]]^\times$ with $\sigma(V_a)=D_a V_a$. To construct it, write $D_a=\sum d_nT^n$. First solve $\sigma(v_0)=d_0 v_0$ with $v_0\in W^\times$: here $d_0=\omega(\beta)^a$ is Teichmüller, so choose a Teichmüller lift of a nonzero $(p-1)$st root of $\bar d_0$ in the algebraic closure. At step $n\ge1$ the recursion is $\sigma(v_n)-d_0v_n=\sum_{j=1}^n d_jv_{n-j}$. After dividing by $\sigma(v_0)$ and writing $v_n=v_0w_n$, the left side is $(\sigma-1)w_n$. This map surjects on $W$: solve $x^p-x=b$ in the algebraically closed residue field, subtract $\sigma(x)-x$ for any lift, divide the error by $p$ and iterate using $p$-adic completeness. Induction gives all coefficients of $V_a$ integral. Now
$$
              H_{i,a}(T)=c_i V_a(T)\,G_{i,a}(T),
                 \qquad G_{i,a}\in\mathbf Z_p[[T]].                        \tag{3}
$$
Indeed the quotient is integral and coefficientwise fixed by $\sigma$ by (1), and $W^\sigma=\mathbf Z_p$ by the unique Witt digit expansion. This is a common analytic unit chosen at $p$, with no global normalization asserted.

It follows that for any finite totally ramified $L/\mathbf Q_p$ and every $T_0\in\mathfrak m_L$, including every wild-character point $(1+p)^s\zeta_{p^n}-1$, $s\in\mathbf Z_p$, the two conclusions (2) of the preceding comparison and the same leading-coefficient statement hold at $T_0$. In fact $G_{i,a}$ and all their Taylor coefficients at $T_0$ lie in $L$. Its residue field is still $\mathbf F_p$. If the terms have equal valuation, cancel their common powers of a uniformizer in $L$; $\bar c/\bar u\notin\mathbf F_p$ prevents cancellation of the unit residues. The common $V_a$ is a unit on the entire open disk. This also proves the exact Newton polygon comparison: on any disk of radius $0<r<1$ centered at such a $T_0$, the Gauss norm of $Y_a$ is the maximum of the two constituent norms. In fact the coefficientwise comparison applies to $c_1G_{1,a}+u c_2G_{2,a}$ at **every** coefficient in $T-T_0$. Multiplication by $V_a$ or its inverse is an isometry on each such disk, since both are integral and have unit constant in this translation. Thus no residue-field assumption on the numerical radius is needed. For non-leading individual Taylor coefficients of $H_{i,a}$ themselves, a nonconstant $V_a$ mixes different coefficients; the norm statement does not require their termwise separation.

## Genuine $X$-operators and their radii in the algebraic $t$-disk

Since $J_i/c_i\in I[[X]]$ and $X=tU_1/B_1\in\mathbf Q[[t]]$, one also has $J_i/c_i\in\mathbf Q_p[[t]]$ at the split places. More generally take any common coefficientwise well-defined $\mathbf Q_p$-linear operator from $\mathbf Q_p[[X]]$ to $\mathbf Q_p[[t]]$, extended by scalars to the same $J_i$. Every output coefficient of the $i$th row is then in the single line $c_i\mathbf Q_p$. In particular for an original common Gaussian angular multiplier $\gamma\in I$ of infinite order, take the positive-degree centered formal inverse with eigenvalue $(\gamma^m-1)^{-r}$ in $X$, for any fixed integer $r\ge0$, followed by the *actual* substitution $X=X(t)$. It is defined on the based logarithms, has coefficients in $\mathbf Q_p$ after dividing by $c_i$, and sends their actual sum to the corresponding sum of inverses. Thus for every $t$-degree the valuation of the transformed sum is the lesser of the two constituent valuations. The Cauchy–Hadamard formula gives equality of its radius about the original $t=0$ to the minimum of the two individual radii, and the same equality of supremum norms on each smaller disk. The same reasoning applies to any finite sum of these common linear diagonal operators with rational $p$-adic coefficients.

This is separation on the given true map. The tame-generation condition in R12/R15 for inferring continuation across a shell from a central usual-primary vanishing alone remains the one in those results; the coefficientwise equality of radii just established is unconditional on the stated split ray.

