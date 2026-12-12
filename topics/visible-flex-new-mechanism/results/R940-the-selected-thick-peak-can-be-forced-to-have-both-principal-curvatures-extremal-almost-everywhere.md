# The selected thick peak can be forced to have both principal curvatures extremal almost everywhere

**Proved.** Keep the [same initial metric, strict tube window, full motion problem and axis data](./R940-only-the-tube-can-stop-uniform-descent-on-a-three-mirror-sphere-at-one-fixed-initial-metric.md). For almost every $R$ in that window a positive infimum implies the existence of one embedded conformally registered $C^{1,1}$ peak sphere $X$ having **both**
$$
              |\kappa_1|=|\kappa_2|=k=1/R\quad\text{a.e.}             \tag{1}
$$
It has the calibrated focal equilibrium, the full support and ordinary physical frequency tests, as well as the [quadratic defect estimate](./R940-a-necessary-quadratic-scale-budget-for-focal-defects-using-a-moving-graph-average.md). Here and below $S=dX^{-1}dN$, $B=GS$ in the actual metric $G$. Thus its Gauss map satisfies $(dN)^*e=k^2G$ a.e. with fully unrestricted changes of orientation at this point in the proof. It remains possible a priori to mix signed umbilics and saddles. The argument does not prescribe both extreme curvatures on a preselected immersion.

## Vary the selection functional at the two offsets

In the [superlacunary construction](./R940-one-saturated-equilibrium-testing-superlacunary-directions-in-the-physical-octant.md) use $K_1=256$, $K_{l+1}=2^{K_l^{20}}$, coefficients $K_l^{-1/4}$. Interleave the ordinary terms there with the following new terms, repeating every ordinary direction and, for each $s=\pm1$, each of the three coordinate directions $d$ infinitely often. Display one octant term at $K=K_l$ only, with all reflected copies as usual. Write $C_s=X+sRN$ and use
$$
              B_l^R=K^{-1}\int \chi(X)\sin(Kd\cdot C_s)\,dA .       \tag{2}
$$
Here $\chi$ is the same spatial cutoff positive on the interior octant. Write $p=d-(d\cdot N)N$ and identify material and physical tangent vectors using $dX$. On a $C^{1,1}$ immersion and any Lipschitz velocity $V$, the derivative has leading part
$$
    -s R K\int\chi(X)\sin(Kd\cdot C_s)\,
                   \langle(I+sRS)p,p\rangle\, (N\cdot V)\,dA,       \tag{3}
$$
with remainder bounded by $C\int|V|\,dA$ uniformly. Indeed a tangential velocity differentiates a surface density by a divergence. For normal speed $f$ the normal varies by $-\nabla_G f$, giving $-sR\int\chi\cos(Kd\cdot C_s)\, p\cdot\nabla_G f$. Integration by parts gives (3) since differentiation of $p$ and the cutoff is bounded, and all remaining terms are of order zero. These operations are valid with weak first derivatives of Lipschitz fields. Direct variation of (2) and (3) therefore give both bounds
$$
   |DB_l^R[V]|\le C\int (|V|+|dV|),\qquad
   |DB_l^R[V]|\le CK\int |V| .                                    \tag{4}
$$

There is a small radius-dependence to take into account in selecting the peak. Denote the series sum by $J_R$ and take as scalar in the objective a positive affine rescaling of $\arctan J_R-c_0R$ into $(0,1)$. On the common bounded area window $|\partial_R B_l^R|\le C$ directly in (2). Thus one fixed $c_0$ makes the scalar decreasing in $R$, also for all finite truncations. The scalar is used only on the common bounded log window of the selection proof, where the area bound is uniform. Equivalently fix a larger log cut than any near-minimizer can reach by the bounds on the denominator and the given starting family. One can continue the coefficients in the scalar outside this window using a smooth area cutoff equal to one through the larger area bound, so the monotonicity holds there too.

For precision apply [the smooth equilibrium proof](./R940-an-equilibrium-of-true-reach-contacts-at-smoothness-above-two-derivatives.md) to truncations through $n$ with heat weight $1/n$. For each truncation the mean curvature derivative is bounded using (4) and bounded speed. Decreasing the tube radius in that proof also increases the scalar, a favorable bounded rate in the denominator. In (7) there the additional numerator term is $b\,\partial_R(\text{scalar})\le0$, independent of the velocity. Hence the same multiplier upper estimate follows by setting $V=0$, and separation after scaling $V$ is unchanged. At fixed $R$ the first-order tests for the scalar are just a positive multiple of $DJ_R$. The infima remain nondecreasing and the truncations converge uniformly in cost on the window, so the [bounded subsequence and calibration argument](./R940-vanishing-heat-weight-gives-a-nonzero-contact-stress-calibrated-by-the-limiting-immersion.md) still applies. The tail on fixed variations is uniformly small by the first estimate (4). At ordinary frequencies the small bump and Taylor tests are unchanged, as the costs of all other frequencies satisfy exactly the bounds used there. Consequently we obtain the [saturation and equilibrium](./R940-actual-principal-curvature-saturation-almost-everywhere-with-no-exception-for-other-contacts.md), now with $DJ_R$ times a fixed strictly positive coefficient, and the same [directional jet tests](./R940-directional-first-jets-on-singular-focal-stress-and-separation-by-the-opposite-center.md). In particular the net term away from the finite net and the diameter term are order zero on **normal speeds**. For the former this also uses invariance under tangential reparametrization fixed at the marks. For the latter the two contact normals are parallel to the diameter chord. We always localize away from the mirrors and the finite net.

## A little-oh estimate at each new frequency

Fix a subsequence of (2) with $s,d$ fixed. Put $h=K^{-1}$, $L=K^{3/4}$. On each compact subchart we have
$$
 \int d_h\,d\rho=o(L h^2),\qquad
 d_h=\dashint_{B(q,4h)}(kG_y+\epsilon B_y)(a,a)\,dy ,              \tag{5}
$$
where $(q,a,\epsilon)$ is the focal tag, and $a$ is extended by constant coordinates. This improves the big-oh bound **at the new frequencies**.

Use the [moving graph average](./R940-a-necessary-quadratic-scale-budget-for-focal-defects-using-a-moving-graph-average.md) at any fixed multiple of $h$. In that proof one may take the auxiliary $\delta\to0$ first for each fixed $h$, with the stated vanishing outer error. The value of the resulting graph velocity divided by $h^2$ is uniformly bounded and converges a.e. as $h\to0$, by the second Taylor expansion and even averaging. This is true also for each fixed multiple of the radius. In (3) the amplitude
$$
                       A_s=\langle(I+sRS)p,p\rangle
$$
is nonnegative and vanishes wherever the Lipschitz phase $d\cdot C_s$ has zero derivative, since that derivative corresponds to $(I+sRS)p$. The push of any integrable density multiplied by $A_s$ under this phase is absolutely continuous. Indeed on the set of nonzero differential apply one-dimensional change of variables along coordinate lines with nonzero partial derivative, using Fubini (or the coarea formula). Its Fourier transform tends to zero. Replace the normalized velocity by its limit by dominated convergence. Thus the term of this frequency in the weighted variation is $o(L h^2)$. Lower frequencies cost $O(h^2\sum_{i<l}K_i^{3/4})$, higher ones $O(h\sum_{i>l}K_i^{-1/4})$ by (4), and all other costs after absorption are $O(h^2)$. This proves (5).

## A determinant that removes the opposite sign

In a smooth conformal material chart denote ordinary convolution by a subscript $h$, using a smooth nonnegative kernel supported on the radius $h$ disk. Define
$$
             W_h=\det(kG_h-s B_h)/\det G_h .
$$
It is bounded, smooth and nonnegative, with ordinary first derivative $O(h^{-1})$. At every tag the following bounds hold with uniform constants on the subchart:
$$
\begin{aligned}
 |a^i\partial_i W_h|&\le C(1+\sqrt{d_h}/h),\\
 |(\nabla_G^2 W_h)(a,a)|&\le C(1+h^{-1/2}+\sqrt{d_h}/h+d_h/h^2),       \tag{6}\\
 \epsilon=-s:\quad |W_h|&\le C d_h,\qquad
 |\partial W_h|\le C(d_h/h+\sqrt{d_h}) .
\end{aligned}
$$
For the last line use a constant basis with first vector $a$. The positive semidefinite tensor $P=kG+\epsilon B$ has bounded entries. Its entries $aa,ab,bb$ have averaged absolute values $O(d_h),O(\sqrt{d_h}),O(1)$ respectively, by positivity. After convolution the same estimates hold with an additional factor $h^{-j}$ for derivatives of orders $j=0,1,2$. Expand the determinant. In fact the derivative in the last line is bounded by $Cd_h/h$ for small $h$.

We detail the directional second derivative since no differentiability of the active lines is available. The conformal metric is $C^{1,1/2}$ locally, by the bounded curvature log equation. In any constant frame,
$$
           \partial_a B_{ij}=\partial_i B_{aj}+E_{aij},
$$
where $E$ consists of bounded connection coefficients times $B$, by weak Codazzi. This gives $|\partial_a B_h|\le C(1+\sqrt{d_h}/h)$ using $B_{aj}=\epsilon(P_{aj}-kG_{aj})$. Apply the identity a second time to get
$$
     \partial_{aa} B_{ij,h}
        =\partial_{ij} B_{aa,h}
           +\partial_i(E_{aja})_h+\partial_a(E_{aij})_h              \tag{7}
$$
where in the first error $E_{aja}$ uses the slots $a,j,a$ (symmetry $B_{aj}=B_{ja}$). The first term is $O(d_h/h^2+h^{-1/2})$. In the last error freeze the connections at the base point with derivative-of-convolution error $O(h^{-1/2})$, then use the first directional bound. In the first error the contracted Codazzi formula reads
$$
        E_{aja}=\Gamma_{aa}^m B_{jm}-\Gamma_{ja}^m B_{am}.
$$
The term containing an unrestricted $B_{jm}$ need not have a small coordinate derivative. It must be combined with the Christoffel subtraction in the covariant acceleration. Indeed, after freezing, subtract $\Gamma_{aa}^m\partial_m B_{ij,h}$ from (7). The remainder from that unrestricted term is bounded up to $O(h^{-1/2})$, since $\partial_i B_{jm}-\partial_m B_{ij}$ is a bounded connection term. All terms with $B_{am}$ cost at most $C(1+\sqrt{d_h}/h)$. This proves the bound on the scalar covariant second directional derivative of each entry of $B_h$. The same derivative of each entry of $G_h$ is $O(1+h^{-1/2})$. The chain rule, including products of the first directional bounds, gives (6).

## The resonant test

Take a fixed nonnegative smooth material cutoff $\eta$ in the subchart, $u=\eta W_h$, $g(z)=\sin(Kd\cdot z)$. Use the [first-jet velocity](./R940-directional-first-jets-on-singular-focal-stress-and-separation-by-the-opposite-center.md) for $F(x,n)=g(x+sRn)$ multiplied by $u$, and the equivariant copies. The normal speed is $u g(C_s)$. Formula (1) of the jet proof is multiplied by $u$ with extra terms
$$
        \epsilon g(C_s)\nabla_G^2u(a,a)
            +2(\epsilon-s)\,(\partial_a u)\,Dg(C_s)\cdot v,         \tag{8}
$$
where $v=dX(a)$. Indeed $N\cdot V=F$, $N\cdot\partial_a V=F_x\cdot v$ and $V\cdot v=sR Dg\cdot v$ for the unmultiplied velocity. The same mollification proof applies for every fixed smooth material multiplier. On $\epsilon=s$ the unmultiplied focal term is $sk^2g$, and the mixed term in (8) vanishes. On $\epsilon=-s$ the unmultiplied focal term costs $O(K^2)$ but its multiplier costs $O(d_h)$. In the mixed term use the last estimate of (6). By (5), (6) and Cauchy-Schwarz the **entire focal integral is $o(L)$**, since $h^{-1/2}=o(L)$ and $\int\sqrt{d_h}/h\,d\rho=o(\sqrt L)$. The two order-zero terms cost $O(1)$, even though the tangential velocity can be large.

In the objective use only the normal speed. It is bounded, with Lipschitz norm $O(K)$, so (4) makes all other frequencies $o(L)$. Divide by $L$. The leading term of (3) is now, apart from a fixed nonzero scalar,
$$
      \int \chi(X)\eta W_h A_s\sin^2(Kd\cdot C_s)\,dA .
$$
By area differentiation $W_h\to W=\det(kI-sS)$ a.e. and in local $L^1$. The same absolutely continuous phase argument as for (5) gives limit $\frac12\int\chi(X)\eta W A_s\,dA$. Equilibrium therefore forces this integral to vanish. Summing the three coordinate directions and exhausting the free charts yields
$$
           \det(kI-sS)\,\operatorname{tr}(I+sRS)=0
                 \qquad\text{a.e. for each }s=\pm1 .
$$
The zero trace alternative is exactly $S=-s kI$. Otherwise the determinant supplies eigenvalue $s k$. Applying both signs proves (1).