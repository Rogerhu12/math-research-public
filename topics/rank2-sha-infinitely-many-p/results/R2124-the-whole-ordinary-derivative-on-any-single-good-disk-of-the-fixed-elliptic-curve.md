# R2124 — The whole ordinary derivative on any single good disk of the fixed elliptic curve

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-whole-ordinary-derivative-on-any-single-good-disk-of-the-fixed-elliptic-curve.md)。以下保留全部证明正文。

# The whole ordinary derivative on any single good disk of the fixed elliptic curve

Keep the strong split ray, the rational trace, and the fixed modular map $Y:X_0(N)\to B$, $B:y^2=x^3+2025$, of [R2107](../notes/2026-12-11-linear-shell-length-at-every-precision-for-the-original-ordinary-derivative-and-one-global-product.md). Denote the direction prime by $(\pi)$ and the unit root by $u=\bar\pi$ in that completion. Take $W=W(\mathbf F_{p^2})$; all congruences below are in $W$. Write $\omega=dx/(2y)$, $a=a_p(B)$, $L_B$ for the residue functional of [R2103](../notes/2026-12-11-the-complete-ordinary-linear-coefficient-as-a-residue-on-one-fixed-elliptic-curve.md) on $B$ itself, and $S_p$ for the unit of R2107 (1). In particular $a\not\equiv0,1,-1\bmod p$.

Use the **actual** pushforward differential and the degree-$p$ CM trace on the target:
$$
       \gamma=Y_*(H_0(q)\,dq/q),\qquad U_B=[\pi]_*,
                  \qquad \beta=(U_B^2-1)\gamma .                  \tag{1}
$$
Here $H_0$ is the rational diamond trace in R2107 (4)–(5). Its Fourier coefficients are the normalized logarithms of the original norm-one products. Take for $S$ the images in $B$ of the supersingular points and cusps, together with $O$, on the good special fiber. They are defined over $\mathbf F_{p^2}$ by R2103. Write $n_0=\#B(\mathbf F_{p^2})$, a $p$-unit. For any point of $B(\mathbf F_{p^2})$ use its unique prime-to-$p$ torsion lift. These lifts are killed by $n_0$.

Choose **any** $Q\in B(\mathbf F_{p^2})-S$. Such points exist for all sufficiently large primes on the ray, since the number of supersingular points at fixed level is $O(p)$ by the degree of the Hasse invariant and the number of points on $B$ is $p^2+O(p)$. On this disk use the parameter $t=-x(P-Q)/y(P-Q)$ centered at its torsion lift. Put
$$
        b_j(Q)=[t^{p^j-1}]\,\beta/dt,\qquad
        e_j=[t^{p^j-1}]\,\omega/dt .
$$
For **every** $j\ge1$ at every sufficiently large prime on the ray,
$$
  \boxed{\quad e_j\in W^\times,\qquad
        \frac{b_j(Q)}{e_j}\equiv
                    (u^2-1)S_p\Lambda_p^*\pmod {p^j}.\quad}        \tag{2}
$$
There is no precision offset in (2). More generally the primitive of $\beta$ on this disk is bounded if and only if the entire usual $p$-primary group of $E_{225}/\mathbf Q$ is infinite. If that group is finite and $s=v_p(\Lambda_p^*)$, then the coefficient of $t^{p^j}$ in the primitive has valuation exactly $s-j$ for every $j>s$. Thus each single good disk tests the original group using the same two traces, with no residue data as input. At the first precision we give a direct test using divisors on the special fiber below.

## Integral reduction of the actual differential

The form $\gamma$ has overconvergent expansions with a pole estimate **per removed point** independent of $p$. Here are details that avoid assuming overconvergence just from the integrality of its Fourier series. At precision $p^{h+1}$, $h\ge0$, use (6) of R2107, with the normalized Eisenstein lift $A$ of Hasse in that formula. The approximation to $H_0(q)\,dq/q$ has denominator $A^m$ for $m\le C_0(h+1)$ with an absolute constant depending only on the fixed data. On clearing $A^m$ the section is holomorphic and integral, including the scalar used to normalize the logarithm. This follows from the integral expansion in the R2107 comparison: the cleared form is holomorphic in characteristic zero, and after clearing its least vertical denominator a nonzero special fiber cannot have identically zero expansion at the good cusp. One can use the fixed fine cover $X_1(N)$ and divide its trace by its fixed degree, a $p$-unit, when checking these integral claims on the coarse curve.

On the fine cover the zeros of $A$ are simple and Hensel-lift the supersingular points over $W$. Indeed Hasse has simple zeros at the fixed prime-to-$p$ level, and its lift has unit derivative there. For a lifted zero use a parameter $s$ vanishing at that zero. If $T$ is the torsion lift of its image in $B$, the pullback of a parameter $v$ centered at $T$ belongs to $(s,p)$. Hence its $(m+h)$-th power belongs to $(s^m,p^{h+1})$. Multiplying the differential by $v^{m+h}$ gives a regular differential modulo $p^{h+1}$ on that source disk. Away from these zeros it was already regular. The finite trace on dualizing differentials preserves regularity and commutes with multiplication by target functions; this follows locally from the defining trace-dual module for a finite map of smooth curves. Applying it to the proper map (or first to the fine cover) proves that $\gamma$ modulo $p^{h+1}$ extends to $B/W_{h+1}$ with poles of order at most $C(h+1)$ at each of the fixed lifts in $S$ and no others. Here $W_{h+1}=W/p^{h+1}W$ and $C$ is independent of $p,h$. In particular this uses the sum of the logarithmic Fourier coefficients in the modular differential before taking its trace.

There exist meromorphic differentials $\gamma_h$ integral on the good model with just this pole allowance at these same torsion lifts such that
$$
                         \gamma=\sum_{h\ge0}p^h\gamma_h .          \tag{3}
$$
To choose digits successively, subtract the already chosen partial sum modulo $p^{h+1}$, allowing its pole orders as well in the increasing divisor bound. The difference vanishes modulo $p^h$ on the complement, hence as a section with that allowance: restriction is injective modulo every precision by flatness and geometric integrality, or by the local Laurent expansion. Its quotient by $p^h$ gives a differential modulo $p$ in this lattice. It lifts integrally by $H^1(B,\Omega(D))=0$ on the special fiber for the positive pole divisor $D$, and cohomology and base change. This constructs (3) on the formal complement.

For $T\ne O$ in the lifted set choose a function $f_T$ with divisor $n_0(T-O)$, defined over $\operatorname{Frac}(W)$. Such a function exists by the elliptic group law and descent of the Riemann–Roch line. Normalize its vertical divisor to zero. Thus
$$
                      R_T=n_0^{-1}d\log f_T
$$
is an integral differential with simple poles and residues $1,-1$ at $T,O$. The horizontal sections remain disjoint modulo $p$, and at each of them $f_T$ is a unit times the requisite integral power of a local parameter. At the other points it is a unit up to a scalar.

For an integral differential $\xi$ with these poles of order $\le J$, first remove its residues with the $R_T$. Their sum is zero by the residue theorem. At each $T$, including $O$, write $x_T=x(P-T),\ y_T=y(P-T)$. For each integer $i\ge2$, precisely one of $x_T^k$ and $x_T^k y_T$ has pole order $i$ (use $k\ge1$ in the first and $k\ge0$ in the second). Its leading coefficient in the translated parameter is a unit and it has no poles elsewhere. In descending order $i=J-1,\ldots,2$, subtract a multiple of its differential to remove pole order $i+1$. At each step all the centers can be treated simultaneously with their disjoint poles. The only new denominator needed at this step is $i$, so all accumulated denominators divide $(J-1)!$; use $1$ at $J\le1$. The remaining double pole at $T$ is removed by a multiple of $x_T\omega$, whose leading coefficient is a unit and residue zero. For $T\ne O$ the chord formula gives
$$
        (x_T-x)\omega=-d_P m(P,-T).
$$
This rational slope is integral away from its polar sections, with poles only at $O,T$; the formula extends across a coincident nonvertical chord by its tangent value. It follows that
$$
       \xi=k\omega+dG+s\,x\omega+\sum_{T\ne O}r_T R_T.           \tag{4}
$$
After multiplication by $(J-1)!$, the coefficients, the function on the complement, and its polar parts of order $\le\max(J,2)$ are integral. The remaining holomorphic term in (4) is integral with this same denominator because $\omega$ generates the invariant differentials on the good model.

Apply (4) digit by digit in (3). For $J\le C(h+1)$ the lost valuation is at most $J/(p-1)$. For sufficiently large $p$ it is zero at $h=0$ and at most $h$ for every $h\ge1$, with $h-v_p((J-1)!)$ growing at least linearly in $h$. Thus (4) for $\gamma$ has $k,s,r_T\in W$ and an **integral overconvergent** $G$. Explicitly, on a slightly enlarged good tube allow the translated parameter at each missing point to have absolute value at least $|p|^\epsilon$ in its annulus. An integral function of pole order $J$ there is bounded by $|p|^{-\epsilon J}$, using its integral Laurent expansion at that point and the integral model elsewhere. Take $\epsilon>0$ with $\epsilon C$ smaller than the preceding linear rate. This proves geometric convergence there of the reduced function series, and the identical estimate for bounded-degree polar parts proves overconvergence of (3). In particular on each good residue disk the expansion of $G$ is in $W[[t]]$.

The coefficient $k$ is the original scalar. Indeed $L_B(\omega)=1$ and $L_B(x\omega)=0$ since the latter residue uses $Z\,dZ$, with $dZ=x\omega$ in R2103. The same functional kills $dG$: integration by parts gives the total residue of the global differential $Gx\omega$ on the formal complement, which is zero, either by the residue theorem digitwise above or by bounded residue continuity. It kills $R_T$ as well. The constant term at $O$ of $R_T/dt$ is $Z(T)$ by the leading normalized expansion of $f_T$ in the torsion construction of R2103, while its simple pole at $T$ contributes the opposite value to the functional. Finally $L_B(\gamma)=L_Y(H_0\,dq/q)=S_p\Lambda_p^*$ by the trace rule for residues and R2107 (4). This identifies $k$ in (4).

## Two traces and the bounded local primitive

The norm of $f_T$ down $[\pi]$ has divisor $n_0([\pi]T-O)$. Hence $U_BR_T=R_{[\pi]T}$, exactly, by the logarithmic derivative of the norm. The torsion lift $[\pi]^2T=T$ because the reduction of $[\pi]$ is Frobenius and reduction on this prime-to-$p$ subgroup is injective. Thus $U_B^2-1$ annihilates the whole residue contribution in (4). It acts on $\omega$ by $u^2-1$ since $[\pi]^*\omega=\pi\omega$ and the degree is $p$.

The term $dG$ has an integral primitive on every remaining disk, also after $U_B^2$. Indeed above one of these disks there is one source residue disk, reducing to its inverse Frobenius image. The finite trace on their completed integral function rings preserves integrality and commutes in characteristic zero with differentiation. One can see finiteness locally from the reduction of the target parameter to a unit times the $p$-th power of the source parameter and Weierstrass division. The same argument applies twice. On all these good disks $x\omega$ has the integral primitive $Z$ translated to its prime-to-$p$ torsion center by R2103 (2); $O$ was removed. Consequently, on the selected disk,
$$
                \beta=(u^2-1)S_p\Lambda_p^*\omega+dG_Q,
                            \qquad G_Q\in W[[t]].                  \tag{5}
$$
The normalized invariant differential has constant coefficient one in this translated parameter. Its coefficients are those at $O$, over $\mathbf Z_p$. Modulo $p$, Cartier has $\operatorname{Cart}\omega=a\omega$ and hence $e_j\equiv a^j\bmod p$. The indicated coefficient of $dG_Q$ is divisible by $p^j$, proving (2). Integration in (5) proves the assertions about boundedness and precise unbounded coefficients, by [the exact equivalence for the original usual primary](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md).

## Fixed centers and the translation over the full open

Fix any finite set of algebraic points $Q$ away from $O$ and the cusp images. The entire fiber of each on the fixed fine cover consists of noncuspidal points $z$. Choose a finite Galois field containing all the marked points and the full three-torsion of the elliptic curves they represent. Impose complete splitting there as well as the original ray. At every sufficiently large such $p$ all these curves are over $\mathbf F_p$ with full rational three-torsion. Supersingularity would give $a_p=0$ by the Hasse bound, whereas $3\nmid p+1$ on this ray. After fixed exclusions the geometric points in the fibers of the reductions are exactly the reductions of the fixed points in the fibers, by finiteness and base change, also for a ramified fiber. Thus all the prescribed centers are good on one positive-density set. Torsion points of fixed order give their own canonical lifts. Translation between two integral centers in the same disk preserves the integrality of a bounded primitive; the given algebraic point itself may also be used for a nontorsion center.

One also obtains a single statement with the center an indeterminate on the original ray. Let $V$ be the complement of the torsion sections lifting $S$ in $B/W$ and let $\mathcal A$ be its $p$-adically completed ring of functions. In the formal group at $O$ use
$$
         x(T)=z^{-2},\qquad y(T)=-z^{-3}(1+Dz^6)^{1/2},
       \qquad \omega_T=dz/(1+Dz^6)^{1/2},\qquad D=2025 .
$$
Put $k_p=(u^2-1)S_p\Lambda_p^*$. For the variable center $P$ on $V$, relative to this first factor, one has
$$
          \beta(P+T)= k_p\frac{dz}{(1+Dz^6)^{1/2}} +d_z H(P,z),
                         \qquad H(P,z)\in\mathcal A[[z]].           \tag{7}
$$
To see this note first that $U_B(x\omega)=\pi x\omega$ exactly. In the identity $\sum_{D'\in B[\pi]}x(P+D')=\pi^2x([\pi]P)$ both sides have the same double principal parts in translated invariant logarithm parameters. There are no simple terms, and the constant difference vanishes by the nontrivial cubic rotation character. Differential trace gives the assertion. Thus (4) gives globally
$$
       \beta=k_p\omega+(\pi^2-1)s x\omega+
                          d\big((\operatorname{Tr}_{[\pi]^2}-1)G\big).
$$
The traced function is integral on the formal open since inverse Frobenius preserves $S$. Integral functions there have translated expansions in $\mathcal A[[z]]$, by completing the addition map along $z=0$ for algebraic functions and then passing to the limit modulo each $p^h$. The term $x(P+T)\omega_T$ has relative primitive $Z(T)-m(P,T)$ by the chord differential identity of R2103. Both terms have the same leading $-1/z$, and the inverse denominator in the remaining chord expansion uses $(1-x(P)z^2)^{-1}$. Thus the primitive belongs to $\mathcal A[[z]]$, proving (7).

The coefficient of $z^{p^j-1}$ divided by that of $\omega_T$ is therefore the **constant regular function** $k_p$ on $V/W_j$. It extends to that constant on the entire proper curve $B/W_j$, including all rational points. At a removed point this is the extension of the reduced function; convergence of the original differential at that point is not needed. In the selected algebraic parameter the primitive of the fixed differential has coefficient $(-D/4)^m\binom{2m}{m}/(6m+1)$ at $n=6m+1$ and zero at the other indices. Thus at every good integral center the exponent of $p$ in the denominator of the coefficient at $n=6m+1$ of the primitive of $\beta$ with zero constant is exactly
$$
       \max\big(0,v_p(n)-v_p(\Lambda_p^*)-v_p\tbinom{2m}{m}\big).    \tag{8}
$$
At other indices the coefficient is integral. In particular for $n=p^j$ doubling the digits of $(p^j-1)/6$ in base $p$ produces no carry, giving the unit coefficient used in (7).

## A fixed rational differential operator for the original form

The weight support yields a further restriction on the whole actual differential in (1). Let $\zeta$ be the primitive third root associated with $q\mapsto\zeta q$. The shift $\tau:z_0\mapsto z_0+1/3$ on the upper half plane normalizes $\Gamma_0(N)$, since $9\mid N$ and $a\equiv d\bmod3$ in every matrix of that subgroup. It defines an automorphism over $\mathbf Q(\zeta)$ by its operation at the cusp and the expansion principle, and fixes the cusp at infinity. It preserves the ordinary locus at good $p$: it arises from a fixed rational matrix of determinant one, giving a prime-to-$p$ isogeny correspondence (or spread out its modular description). The newform of $B$ has coefficients supported on $1\bmod3$ by the CM norm condition and the trivial bad Euler factor at three. Hence $Y\circ\tau=[\zeta]\circ Y$, since their pullbacks of $\omega$ agree and both take infinity to $O$. Here $[\zeta](x,y)=(\zeta x,y)$. The traced physical form $H_0$ is likewise supported on $1\bmod3$: a contributing summand of the diamond trace requires $s^2(Na+Nb)\equiv1\bmod720$ with $s$ an old unit. The expansion principle at infinity therefore gives $\tau^*(H_0\,dq/q)=\zeta H_0\,dq/q$. Trace down to $B$ and commutation with $[\pi]$ prove **for the input itself** that $[\zeta]^*\beta=\zeta\beta$. The set $S$ is stable under $[\zeta]$ by the same modular equivariance.

Apply the integral projector $\frac13\sum_{i=0}^2\zeta^{-i}[\zeta]^{i*}$ to the displayed decomposition of $\beta$. It preserves $\omega$ and kills $x\omega$. The projected function is integral overconvergent on the same formal open, since trace under the fixed finite isogeny preserves overconvergence (restrict its target neighborhood until its inverse image lies in a given strict source neighborhood, by reduction of the finite map). Thus $\beta=k_p\omega+dG_\zeta$ globally there, with $G_\zeta$ in character $\zeta$. Remove also the two branch points $x=0$, and write $G_\zeta=xF_p(y)$ and $\beta=xb_p(y)dy$. Both quotients are invariant; the cyclic cover is finite étale on this open and taking invariants, or averaging over the three automorphisms, descends the integral overconvergent functions to the $y$-line. In particular the actual normalized input satisfies
$$
       b_p(y)=\frac{k_p}{3(y^2-D)}
                     +F_p'(y)+\frac{2y}{3(y^2-D)}F_p(y).             \tag{9}
$$
Indeed $x^3=y^2-D$ and $\omega=x\,dy/(3(y^2-D))$. This is the same rank-one rational differential operator at every prime, with regular singular points $45,-45,\infty$. The inhomogeneous term $b_p$ still comes from the physical $p$-adic input; the fixed operator and the translation identity by themselves do not prove a nonzero $k_p$.

## The first digit on the entire special fiber

For the reduction $\eta=\gamma\bmod p$ of R2103 (10) the pole bound improves to **simple**. Write $\bar r_T$ for its residue. Therefore
$$
   \eta-\sum_{T\ne O}\bar r_T\bar R_T
       =\frac{6a^2c}{a^2-1}\,\overline{\Lambda_p^*}\,\omega
                 \quad\text{on }B/\mathbf F_{p^2}.                 \tag{6}
$$
In fact the left side is holomorphic. Cartier fixes the logarithmic differentials $d\log\bar f_T$ and its square fixes their scalars in $\mathbf F_{p^2}$. R2103 (10) gives the asserted coefficient after multiplication by $a^2-1$. In this identity $c$ is the fixed normalization of that result. Thus the first digit can also be tested at any ordinary point of the differential where the displayed terms are regular, with no formal series of degree $p$. The all-precision local test still requires proof that the primitive in (5) is unbounded for infinitely many different $p$.
