# R3077 — The direct ordinary Heegner logarithm generates the half-Katz ideal on every sufficiently large split prime without an old ray

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-direct-ordinary-heegner-logarithm-generates-the-half-katz-ideal-on-every-sufficiently-large-split-prime-without-an-old-ray.md)。以下保留全部证明正文。

# The direct ordinary Heegner logarithm generates the half-Katz ideal on every sufficiently large split prime without an old ray

Let $K=\mathbf Q(\sqrt{-3})$, $A:y^2=x^3+225$. Use the original old marking and rational map on the fixed Shimura curve for $(-3,10)$ and the direct points of the [strong-ray comparison](../notes/2026-12-13-direct-points-on-the-fixed-coefficient-225-curve-generate-the-specified-global-heegner-orbit-at-every-wild-depth.md). Now take **any** sufficiently large rational prime split in $K$. At the chosen connected place put
$$
   \pi=\psi_A(\mathfrak p),\qquad \alpha=\bar\pi,\qquad p=\pi\alpha,
   \qquad \theta=[\psi_A/\bar\psi_A\bmod\pi].
$$
The generator here is the actual Frobenius of $A$, not a generator selected by a ray condition. On the full ratio field at precision $p^b$ take $P_b=e_\theta X_b$ in the connected coefficient, using the ordinary old trace of the [integer numerator](../notes/2026-12-13-one-ordinary-integral-stickelberger-numerator-on-the-fixed-elliptic-curve-and-its-exact-division-depth.md), and set
$$
    y_b=\alpha^{-b}(P_b-\alpha^{-1}P_{b-1}),\qquad P_0=0 .
$$
Write $\gamma=1+p$, $s=\sigma_\gamma$, $\Lambda=\mathbf Z_p[[s-1]]$, $T=s/\gamma-1$, $R_b=\Lambda/(s^{p^{b-1}}-1)$. Let $\mathcal L_b$ be the entire local completed point lattice in the indicated tame and connected slot at $\mathfrak p$.

The local lattices admit bases over $R_b$ compatible by trace. The points $y_b$ are compatible by trace and their local coordinates in any such bases define $V_0\in\Lambda$. In the variable $T$,
$$
         \boxed{\qquad (V_0^2)=(\mathcal K_A^-(T)),\qquad \mu(V_0)=0 .\qquad}   \tag{1}
$$
The Katz ideal is in the inverse CM convention with arithmetic generator of principal ratio $\gamma$, after the common unramified extension when necessary. Thus the actual direct orbit at every depth has the full local ideal of the unary angular measure there. There is no simultaneous splitting hypothesis at any old marking or on an auxiliary elliptic curve.

## The ordinary chart and both Frobenius factors

Use the [split Serre–Tate calculation](../notes/2026-12-10-the-split-serre-tate-logarithm-of-the-tame-heegner-point-and-its-exact-local-index-on-the-original-curve.md) over $O=\widehat{\mathbf Z_p^{\rm ur}}$. For $W=A,R$, where $R=E_{5625}$, write $\pi_W=\psi_W(\mathfrak p)$ and $\alpha_W=\bar\pi_W$. Let $G_W(q)$ be the old toric primitive based at the canonical point $q=1$, and $D=q\,d/dq$. Use the real choices and algebraic horizontal frames of the [two differential comparison](../notes/2026-12-10-the-real-structure-on-the-two-heegner-differentials-and-their-single-place-katz-comparison.md). Write
$$
        DG_W(q)=\int_{\mathbf Z_p} q^x\,d\mu_W(x),\qquad
     M_W(\gamma^z-1)=\int_{\mathbf Z_p^\times}\langle x\rangle^z d\mu_W(x).
$$
These are integral bounded transforms, excluding the fixed denominators.

We keep track of the old marking in identifying an axis quotient with the starting CM object. The split CM ideal has its actual generator $\pi_W$ or $\alpha_W$. In the expression $\psi_W((\beta))=\epsilon_W(\beta)\beta$ the finite character is one on either of these generators by definition and conjugation. The compact old character in the ratio projection is $\epsilon_W/\bar\epsilon_W$ or its inverse, hence the old toric sum is unchanged on translation by the generator, even if individual marks move. The graph trace implementing that projection works away from the ray as well: the full new unit quotient maps isomorphically to the ratio by using generators one on the old level. The kernel in the marked field is the graph of the inverse old character on labels, and its new component is tame. Thus the tame projector on points gives exactly the old projector of the primitive, up to its fixed normalization. This uses the complete old sum.

Identify the quotient by the étale axis with the starting center by $\alpha_W$. The isogeny has multiplication $\alpha_W$ on the connected coordinate and $\pi_W$ on the étale coordinate. Functoriality of extensions gives target parameter $q'$ with
$$
             (q')^{\pi_W}=q^{\alpha_W},\qquad
             (q')^p=q^{\alpha_W^2}.
$$
The connected-axis quotient instead has parameter $q^{\pi_W^2/p}$. In the first identity the $p$ choices after taking a root give all the graph quotients. Accordingly differentiating the full good Hecke relation on the old elliptic map at the canonical lift gives
$$
      a_p(W) DG_W(1)
        =(\pi_W^2/p)DG_W(1)+\alpha_W^2\int_{p\mathbf Z_p}d\mu_W .
$$
Indeed on the $p$ branches $q'=\zeta_p^t q^{\alpha_W^2/p}$ the logarithmic derivative contributes $\alpha_W^2/p$ and the sum at $q=1$ projects to the nonunits with multiplier $p$. This argument differentiates germs in characteristic zero. Any Hodge constant disappears. In particular
$$
           M_W(0)=(1-1/\alpha_W)(1-p/\alpha_W^3)\,DG_W(1).            \tag{2}
$$
For both curves $\alpha_W\not\equiv1\bmod p$: anomalous reduction would give order $p$ by Hasse for large $p$, whereas the visible rational three-torsion reduces injectively. The reference tangent is an algebraic nonzero coefficient times an integral frame unit, by the [fixed tangent calculation](../notes/2026-12-10-the-two-fixed-waldspurger-values-in-the-first-differential-of-the-actual-heegner-parametrizations.md). Hence $M_R$ is a unit, and $M_A(0)=0$.

For the actual $A$-graph of depth $i$ the fixed frames give the parameters
$$
                   \zeta_{p^i}^{\,k\alpha^{2i} t}
                         \qquad(t\in(\mathbf Z/p^i)^\times)            \tag{3}
$$
with compatible roots and one unit $k\in\mathbf Z_p^\times$. Here it matters that the depths use compatible frames. In fact before identifying the étale-axis quotient, use the target étale generator for which the map on the étale factor is $p^i$ and leave the connected factor unchanged. The root of the extension at the split source is then the connected graph value $\zeta_{p^i}^{k t}$, by the Kummer description on pulling back by $p^i$. This construction uses the two fixed Tate bases on the source, so $k$ includes only the initial sign and basis comparison. Identifying by $\alpha^i$ changes the connected map by $\alpha^i$, the étale map by $\pi^i/p^i=\alpha^{-i}$, hence the extension value by exponent $\alpha^{2i}$. The old translation just checked has no scalar cost. This proves (3) without requiring these ideal generators to be one on the full old level.

## The full Mellin ideal without a rationality assumption on the old frame

Use the [ordinary angular square](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md) for the two physical unary series $U_A,U_R$ in the common chart of degree $360$, trivial tame branch. Here $U_R$ is a unit and $U_A$ is nonzero with $\mu=0$ by the [ordinary divisor theorem](../notes/2026-12-12-the-complete-zero-divisor-and-unit-content-of-the-original-ordinary-unary-measure.md). The change from degree $90$ to $360$ is a unit scaling of the argument. In the generator of ratio $\gamma$ we have $(U_A^2)=(\mathcal K_A^-)$, the translation being a group-ring unit.

By the algebraic cross-product of the two differential squares, exactly as in the strong-ray comparison,
$$
       M_A(\gamma^z-1)^2 U_R(\gamma^z-1)^2
          =a_0\exp(z\log\langle a_1\rangle)
                         M_R(\gamma^z-1)^2 U_A(\gamma^z-1)^2 .
$$
Indeed approach $z\in\mathbf Z_p$ by positive integers tending to infinity divisible by $6$, $p-1$ and the residue order of the fixed algebraic unit $a_1$. The full moments on both sides differ from the unit moments by $O(p^n)$ at weight $n$. The common factorial and the ratio of the two horizontal tangent frames in the comparison leave constants $a_0,a_1$ that are units outside fixed primes. Only the ratio of the tangent frames is used, so their individual formal periods need not be algebraic.

Here $d=\log\langle a_1\rangle/\log\gamma$ need not be assumed in $\mathbf Z_p$. To avoid treating $(1+T)^d$ as a bounded series, put $F=M_A^2 U_R^2$ and $G=M_R^2 U_A^2$. Their quotient as a germ has logarithmic derivative $d/(1+T)$. Hence
$$
                      (1+T)(F'G-FG')=d F G
$$
holds on the entire open disk by power series uniqueness. At any zero of either series the logarithmic derivative would have a pole if the multiplicities differed. Thus their distinguished factors coincide by preparation over $O$. The quotient is a power of $p$ times a unit, and the germ at zero after cancellation gives the unit value $a_0$. It follows that $(M_A)=(U_A)$ over $O[[T]]$, as required.

## An intrinsic generator over the actual local ratio field

We give the integral generator argument to avoid comparing two differently twisted local point fields. Write $e=e_\omega$ for the tame point projector on the local extension, $\mathcal F=\widehat A$, $K_i=\mathbf Q_p(A[\pi^i])$, and take compatible generators $Q_i$ with $[\pi]Q_{i+1}=Q_i$. The lift of Frobenius fixing the connected tower acts by $\alpha$ on the étale coefficient. Hence with $D_b$ the unramified extension of degree the order of $\alpha$ modulo $p^b$ and $\varphi$ its arithmetic Frobenius fixing $K_b$, the local field of the ratio is
$$
                  F_b=(K_bD_b)^{\langle\varphi\sigma_\alpha\rangle}.
$$
This is the local description of the [ratio-field lattice proof](../notes/2026-12-13-the-anticyclotomic-local-field-whose-entire-tame-logarithm-lattice-is-generated-by-one-top-heegner-orbit.md) on the actual curve $A$. The formal group is Lubin–Tate for $\pi$ since $[\pi]$ reduces to Frobenius. The field is totally ramified of degree $\varphi_{\rm Euler}(p^b)$ and its connected torsion vanishes since $\alpha-1$ is a unit. Its tame logarithm lattice equals $\mathcal L_b$ via the logarithm: reduction contributes no nontrivial tame part.

In a multiplicative marking over $O$ take $Q_i$ to correspond to $z_i=\zeta_{p^i}^{\alpha^{i-1}}$, possible since $z_{i+1}^{\pi}=z_i$. Over $O$ we claim a generator of the full logarithm lattice is
$$
            L_b^*=\sum_{i=1}^b\pi^{i-b} u^{b-i}e z_i,\qquad
                      u=\sigma_{\alpha^{-1}}\big|_e .                 \tag{4}
$$
In (4) group actions on the new variable use inertia; on the indicated tame component a tame group element is its scalar. To see that the generator construction works without the strong ray, start with any integral parameter $t$ of $\mathcal F$ over $\mathbf Z_p$. Take the power series
$$
              H(t)=t-\frac1p\sum_{Q\in\mathcal F[\pi]}(t+_{\mathcal F}Q)
$$
and project it by the tame idempotent acting on the input. In the multiplicative coordinate the subtraction restricts the integral transform of $t$ to unit exponents. Hence it is integral, descends to $\mathbf Z_p$ by invariance of the torsion sum, and its linear coefficient is a unit: the discarded exponents contribute multiples of $p$ to the derivative at one. The tame projection preserves this coefficient and removes the constant. With this projection understood,
$$
                 H(Q_i)=W(s)e z_i,\qquad W(s)\in O[[s-1]]^\times .
$$
Indeed the integral transform on units acts by $\sigma_x$ on $z_i$, and on $e$ this is $\omega(x)[\langle x\rangle]$ in tame and wild notation. Its augmentation modulo $p$ is the derivative in the multiplicative coordinate. Thus a single unit works at all levels, with no lower additive shells in $H(Q_i)$.

For completeness take $a=\sum_{j=0}^{[D_b:\mathbf Q_p]-1}u^{-j}\varphi^j\eta$ for an integral unramified normal basis generator $\eta$. Then $a$ is a group-ring unit by reduction at $(p,s-1)$, $\varphi a=ua$, and the coefficient trace is zero since $u-1$ is a unit. Use a polynomial representative for $a(s)$ and put $k(t)=a(s)H(t)$ with $s$ acting by $[\gamma]$ on the input. Solve
$$
            B(t)-\pi^{-1}B^\varphi([\pi]t)=k(t)
$$
as in the ratio-field lattice proof. The linear term is solvable by trace zero, and in degree $m\ge2$ the operator $1-\pi^{m-1}\varphi$ is invertible. The resulting $\log_{\mathcal F}^{-1}B$ is integral: on a previously constructed integral truncation the two maps after applying $[\pi]$ on the output and after applying Frobenius to coefficients and $[\pi]$ on the input agree modulo $p$. Their logarithm difference is divisible by $p$, and the same unit operator in the next degree proves integral lifting. Evaluation and iteration now give $a W(s)L_b^*$. This logarithm is invariant under the graph subgroup since it equals $a\sum_i\pi^{i-b}u^{b-i} H(Q_i)$ with $\varphi a=ua$. The point descends after subtracting connected torsion, since $\varphi\sigma_\alpha-1$ acts by the unit $\alpha-1$ on it.

Finally over the common unramified base the additive integers are those of the cyclotomic tower. Their $e$ component is the direct sum of the shells on $e z_i$ with rings $O[s]/\Phi_{p^{i-1}}(s)$: in adjoining the next root, the primitive conjugates span the nontrivial last-translation part integrally by the power basis over the previous integers. At the first level the nontrivial tame component removes constants. The group-ring order in the direct sum has colength $\sum_i (b-i)\varphi_{\rm Euler}(p^{i-1})$ by the successive cyclotomic resultants. The powers $\pi^{i-b}$ in (4) cancel this exactly. The torsion-free formal logarithm lattice has the same covolume as the additive one by the identical tame graded pieces and the isometry at high depth. This proves the generator claim. The module over $\mathbf Z_p$ is itself cyclic by reduction at $(p,s-1)$ and is free by rank. Moreover the trace of $L_b^*$ for $b>1$ equals $\alpha u L_{b-1}^*$, a unit multiple, by (4). Hence trace is surjective integrally, and bases can be chosen compatibly.

## All exact shells including their imprimitive contributions

The [direct Hecke recurrence](../notes/2026-12-13-free-integral-orbits-of-direct-heegner-points-and-exact-descent-of-usual-sha-at-half-the-faithful-coefficient-primes-through-every-wild-layer.md) proves trace compatibility of the stabilized $y_b$ on the present ray-free set. By the primitive Gauss calculation in the strong-ray comparison, the shell of wild order $p^{i-1}$ in $\log y_b$ equals
$$
              p^{i-b}\alpha^{-i} M_A(T)\ e\zeta_{p^i}^{\,k\alpha^{2i}}
$$
up to a common fixed normalization unit from the old map. Indeed the inverse character on the graph turns the primitive integral of $q^x/x$ into the factor $\chi(x)/\langle x\rangle$ at a wild character $\chi$. The parent vanishes on its exact shell and trace from $b$ to $i$ contributes the normalization $p^{i-b}$. This includes $i=1$ with its nontrivial tame character. By (3) these shells together equal
$$
                 M_A(T)\,\alpha^{-b}\sigma_{k\alpha^{b+1}} L_b^*
$$
up to that unit: on shell $i$ the root exponent is $k\alpha^{b+1}\alpha^{i-b}\alpha^{i-1}=k\alpha^{2i}$, and $\alpha^{-b}\pi^{i-b}=p^{i-b}\alpha^{-i}$. This proves the finite integral orbit equality, with a group-ring unit rather than separate unrelated units on the shells.

In compatible local bases the coordinates give $V_0$. Its ideal agrees with that of $M_A(T)$ modulo $s^{p^{b-1}}-1$ over $O$ for every $b$. These relations tend to zero in the maximal-ideal topology and both ideals are closed, so their ideals agree in $O[[s-1]]$. This proves (1). The assertion concerns localization; global nondivisibility at the infinite-order character still has to be established for infinitely many primes.
