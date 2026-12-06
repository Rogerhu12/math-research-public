# Auxiliary primes detecting the fixed generalized Jacobian point on the $137$ curve

This supplies the arithmetic side of a proposed identification with the single-value $137$ Brandt product. The Kummer and density assertions below are unconditional. Identifying the Brandt product with the indicated generalized-Jacobian reduction, even just on the specified character ray, is a separate hypothesis. The computations at finite auxiliary primes do not prove that hypothesis.

Let $E=E_{137}$, $K=\mathbf Q(i)$, and take the actual points

$$

 P=(-3136/25,\;77112/125),\qquad P'=(-38025/289,\;2151240/4913).

$$

Put $B=[i]P'$, and let $J$ be the generalized Jacobian of $E$ for the reduced modulus $(B)+(-B)$. Over $\mathbf Q$ its torus is the norm-one torus of $K/\mathbf Q$; over $K$ it is $\mathbf G_m$, with orientation specified by the quotient of the values at $B,-B$. Its extension class under the principal polarization is $R=B-(-B)=[2i]P'$, up to the corresponding simultaneous sign. Let $v$ be the lift of $P$ given by the degree-zero divisor $(P)-(O)$, multiplied in the torus by the fixed scalar $\bar\Gamma/\Gamma$, $\Gamma=1073+840i$. The argument below holds for every fixed lift of $P$. In particular it retains, and does not determine by fitting, this specified scalar.

**Arithmetic assertion.** For every sufficiently large study prime $p$, including both splitting types in $K$, a positive-density family of degree-one auxiliary primes over rational $Q$ satisfies

$$

 Q\equiv1\bmod 8p,\quad (Q/137)=1,\quad
 \operatorname{Frob}_Q|_{E[p]}=-1,\quad
 Z_Q=[N_Q]\bar v\ \notin(\mathbf F_Q^\times)^p,\qquad
 N_Q=\#E(\mathbf F_Q).
 \tag{1}

$$

Here $Z_Q$ is taken in the split torus in the reduced $J$ using a place of $K$ above $Q$. The opposite orientation gives its inverse and the same nonpower assertion. In the divisor model $Z_Q$ is the quotient of Miller evaluations for $N_Q((P)-(O))$, multiplied by $(\bar\Gamma/\Gamma)^{N_Q}$, in the consistent torus convention. Finitely many bad reductions or collisions with the modulus can always be omitted. Positive density is for each fixed $p$, with no uniform lower bound in $p$ required.

**Independence and the two translation coordinates.** At $3,7$ the curve has good reduction and group sizes $4,8$ respectively, by trace zero. Torsion over $\mathbf Q$ is therefore exactly its full rational two-torsion. On this Weierstrass model the usual two-coordinate descent map is $S\mapsto(x(S),x(S)-137)$ in squareclasses, with the omitted factor at a two-torsion point supplied by the other two factors of the cubic. Its values at $P,P'$ are $(-1,-1),(-1,-2)$. Neither these nor their product belongs to the image of rational torsion:

$$

 (1,1),\quad(-1,-137),\quad(137,2),\quad(-137,-274).

$$

Consequently $P,P'$ are independent in the rational Mordell–Weil group modulo torsion. Independence over $\mathbf Z[i]$ follows by adding and subtracting any proposed relation and its complex conjugate. The same holds for $P,R$.

Work over $k=K(\zeta_8,\sqrt{137})$, fixed and Galois over $\mathbf Q$. The Mordell–Weil group $E(k)$ is finitely generated. The saturation of the $\mathcal O_K$-span of $P,R$ in $E(k)/{\rm tors}$ has finite index over their span. For all sufficiently large $p$ their images are thus independent over $\mathcal O_K/p$ in $E(k)/p$. This includes the two idempotent components when $p$ splits.

Let $L=k(E[p])$ and $C=\operatorname{Gal}(L/k)$. For such $p$ its action is the full $(\mathcal O_K/p)^\times$. Here is a local verification avoiding any uniform Kummer assertion. Endomorphisms are defined over $k$ and $E[p]$ is free of rank one over $\mathcal O_K/p$, so the image is contained in this Cartan. At split $p$, at each of the two $K$-places, the good ordinary connected line has full tame cyclotomic inertia and the complementary étale line is unramified; the roles interchange at the other place. The base extension $k/K$ is unramified there. This gives independently both factors of the split Cartan. At inert $p$, all nonzero $p$-torsion is formal of height two. Over the unramified base the Weierstrass preparation for $[p](t)/t$ is Eisenstein of degree $p^2-1$: the constant has valuation one, and modulo $p$ the first surviving term has degree $p^2-1$ with unit coefficient. The orbit of a nonzero torsion point under inertia therefore has size $p^2-1$. This gives the full nonsplit Cartan. In either case $C$ has order prime to $p$, its $\mathbf F_p$-span is $\mathcal O_K/p$, and it contains $-1$.

Choose $p$-division points of $P,R$. Over $L$ let $H\subset E[p]^2$ be the group of the two joint Kummer translations. This $\mathbf F_p$-subspace is stable under all scalars $C$, hence under $\mathcal O_K/p$. A proper such submodule is killed by a nonzero linear row $(a,b)$ with coefficients in $\mathcal O_K/p$, as is seen over each of its field factors. The restriction to $L$ of the Kummer class of $aP+bR$, for any lifts of $a,b$, would then be zero. Inflation–restriction and $H^1(C,E[p])=0$ imply that the class is already zero over $k$. This contradicts the just-proved independence. Thus $H=E[p]^2$.

**The central translation for the actual lift.** For clarity we give the finite-level argument, since replacing $J$ by the direct product $E\times\mathbf G_m$ would alter the result. Write a point of $J[p]$ in a chosen splitting as $(t,x)$ with $t\in\mu_p$, $x\in E[p]$. On $\operatorname{Gal}(\bar k/L)$ the action on $J[p]$ is a shear $t\mapsto t+b_\sigma(x)$ in additive coordinates, where $b_\sigma$ is the character of $E[p]$ corresponding under Cartier duality to the Kummer translation of $R$, up to common sign. One direct verification follows. Choose $S$ with $pS=R$. The extension $J_S$ pushes out along the $p$-power map of its torus to $J_R$; denote the map by $\pi$. For $x\in E[p]$ and any lift $y\in J_S$, the element $\pi(y)-[p]y$ in $J_R$, with the second term in the identified torus, is independent of $y$ and gives a splitting. Changing $S$ by $T\in E^\vee[p]$ changes the splitting by the character of $E[p]$ dual to $T$. Indeed the connecting map sends a character $\chi:E[p]\to\mathbf G_m$ to the pushout of $E\xrightarrow{p}E$ by $\chi$. Applying $\operatorname{Hom}(-,\mathbf G_m)$ identifies this map with an isomorphism onto the $p$-torsion of $\operatorname{Ext}^1(E,\mathbf G_m)=E^\vee$, since $\operatorname{Hom}(E,\mathbf G_m)=0$. In this pushout a lift of $x$ is represented by $(z,1)$, $pz=x$. Under further pushout by $p$ it becomes $(x,1)$, whereas its multiple by $p$ is $\chi(x)$ in the torus, in one of the two simultaneous sign conventions. Hence the change is precisely $\chi^{\pm1}$. This also proves the asserted Galois action by applying the construction to $\sigma S-S$.

Adjoin $J[p]$ and the entire fibre $[p]^{-1}v$ to $k$, a finite Galois extension. On the resulting filtered module with pieces $\mu_p,E[p],\mathbf F_p$, each $\sigma$ over $L$ acts in upper unitriangular coordinates

$$

 \begin{pmatrix}1&b_\sigma&c_\sigma\\0&1&a_\sigma\\0&0&1\end{pmatrix}.

$$

The column $a_\sigma$ is the Kummer translation of $P$. The preceding paragraph identifies $b_\sigma$ with the translation of $R$ under a perfect duality; both are visible in this finite extension. Their joint image is full by the preceding calculation. The commutator has sole off-diagonal entry $b_\sigma(a_\tau)-b_\tau(a_\sigma)$ in the corner. Choosing independent pure row and column gives every element of $\mu_p$ in this corner. These automorphisms fix $J[p]$ and translate the division fibre of $v$ by the whole central $\mu_p$. This argument applies without modification after multiplying the initial lift by the fixed torus scalar.

Choose any lift $\gamma$ of $-1\in C$. It acts trivially on $\mu_p$ by the determinant pairing. In the elliptic fibre $p^{-1}P$ it has a unique fixed point since $-1-1$ is invertible on $E[p]$. Above that point the $p$ lifts in $[p]^{-1}v$ form one $\mu_p$-torsor on which $\gamma$ acts by translation. Multiply $\gamma$ by a central element so this translation is nonzero. The resulting automorphism has no fixed point in the true division fibre. Chebotarev over $k$ gives positive density for its conjugacy class after deleting the finite bad set. Degree $>1$ prime ideals of $k$ have Dirichlet density zero, so there are positive density degree-one places above rational primes; passing to their underlying rational primes loses at most the fixed degree $[k:\mathbf Q]$. Since $k/\mathbf Q$ is Galois these rational primes split completely in $k$. This gives $Q\equiv1\bmod8$, $(Q/137)=1$. The determinant on $E[p]$ gives $Q\equiv1\bmod p$ and $N_Q\equiv\det(1-(-1))=4\bmod p$.

By finite étale specialization the reduction of $v$ admits no $p$-division in $J(\mathbf F_Q)$. The split-torus extension gives an exact sequence of rational points over $\mathbf F_Q$, by Hilbert 90. Since $p\nmid N_Q$, multiplication by $N_Q$ preserves nontriviality modulo $p$, and the inclusion $\mathbf F_Q^\times\hookrightarrow J(\mathbf F_Q)$ induces an isomorphism modulo $p$. Thus $Z_Q$ is a nonpower as asserted.

**Conditional consequence for the original curve.** Suppose that, for all sufficiently large $Q$ in the $+137$ character ray above, the fourth power of the actual active coordinate $\mathcal B_{137,\mathrm{im}}(Q)$ of the original Brandt product equals $Z_Q^{\xi_Q}$, with $\xi_Q\in\{1,-1\}$, in the consistent Gaussian chart. Equality on a set meeting (1) for every sufficiently large $p$ also suffices. At the primes (1), the active coordinate is then a non-$p$-th power in $\mathbf F_Q^\times/\mu_4$. The degree-one moment of its characteristic-zero integral Brandt element is nonzero modulo $p$. If $p$ splits in $K$, at least one coefficient place gives a unit because the nonzero imaginary coordinate precludes simultaneous vanishing at both places. If $p$ is inert the sole coefficient place gives a unit. The square's quadratic coefficient is therefore a unit at such a place. The registered full usual Fitting bound for the square forces $s=2$ and no nontrivial finite elementary divisor: a free rank $s>2$ or one more factor $(I,p^t)$ would put the reduction in $I^3$. Hence under the identification hypothesis

$$

              \Sha(E_{137}/\mathbf Q)[p^\infty]=0
              \qquad\text{for every sufficiently large }p .

$$

No assertion about the finite exceptional set follows from this argument. No equality between the Brandt sum and $Z_Q$ is used in the unconditional construction of (1).

The exact proposed identity, fixed points, correction factor and reproducible finite computations are specified in the [numerical note](../notes/the-original-137-angular-product-and-a-fixed-generalized-jacobian.md). The unconditional original-resolvent comparison used in the last paragraph is [R108](R108-one-value-brandt-pair-for-the-original-137-resolvent.md), with the integral phase and the inactive-coordinate cancellation in its [Brandt certificate](R108-supplement-the-primitive-gaussian-brandt-vector-and-exact-calibration.md). The full usual Fitting factors are retained from [R107](R107-inert-study-primes-and-the-full-auxiliary-progression-for-the-original-resolvent.md). None of these results asserts the proposed Miller equality.
