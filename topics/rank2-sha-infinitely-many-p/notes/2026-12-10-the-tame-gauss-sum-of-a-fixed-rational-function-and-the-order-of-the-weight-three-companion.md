# The tame Gauss sum of a fixed rational function and the order of the weight-three companion

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, $\omega_E=dx/(2y)$, and $D=d/\omega_E$. Use the ordinary marking $p=\mathfrak p\bar{\mathfrak p}$ and the local hypotheses of [the weight-three comparison](2026-12-10-the-full-ordinary-group-in-a-fixed-weight-three-selmer-group-over-the-linear-division-field.md). In particular $p>7$ is good and nonanomalous. Write $\pi=\psi(\mathfrak p)$, where $\psi$ is the CM character, and write the same letter for its $\mathfrak p$-adic realization. Let $\alpha=\psi\bmod p$, $\varepsilon=[\alpha]$ be its Teichmüller lift and $\eta=\psi^2/\varepsilon$. Fix an auxiliary ideal $\mathfrak b$ prime to $6\mathfrak f$, where $\mathfrak f$ is the conductor. Discard primes dividing $N\mathfrak b$ or $N_{K/\mathbf Q}(N\mathfrak b-\psi(\mathfrak b))$. The latter integer is nonzero since $\mathfrak b$ is proper and $|\psi(\mathfrak b)|=\sqrt{N\mathfrak b}$. One can take $\mathfrak b=(11)$ and omit the primes of $132$ as well as $11$.

Use the fixed conductor-orbit elliptic function $\Lambda=\Lambda_{E,\mathfrak b}$ of Rubin, Definition 7.16, for a fixed generator of the conductor-torsion module. It is the product of the smoothed functions $\Theta_{E,\mathfrak b}$ translated by the full orbit of primitive old marks specified there. With the fixed conductor $(90)$ these are the original $648$ marks. Set
$$
 W=D(D\Lambda/\Lambda)\in K(E).
$$
Its poles have order at most two and lie in a fixed finite set of nonzero torsion points. In particular $W$ is regular at $O$. Choose a primitive point $P\in E[\mathfrak p]$, a primitive $p$-th root of unity $\zeta$ at the marked embedding, and put
$$
 S_j=\sum_{t\in\mathbf F_p^\times}[t]^jW([t]P),\qquad
 G_j=\sum_{t\in\mathbf F_p^\times}[t]^j\zeta^t .
$$
Here $[t]^j$ in the coefficient is a Teichmüller power. The point $[t]P$ uses the ordinary integer action modulo $p$. Valuations are independent of the two choices, which change the sums by roots of unity. The weight-three Selmer group has the exact order
$$
 \log_p\#\operatorname{Sel}_{\mathrm{BK}}
       (K,(\mathbf Q_p/\mathbf Z_p)(\eta))
   =v_p(S_1)-\frac{p-2}{p-1}.                                    \tag{1}
$$
In particular $S_1\ne0$. The original whole usual group satisfies
$$
 2+\dim_{\mathbf F_p}\mathrm{Sha}(E/\mathbf Q)[p]
  \ \le\ v_p(S_1)-\frac{p-2}{p-1}.                                \tag{2}
$$
Thus the local depth on the right is read from algebraic values of one fixed rational function of differential order two. The bound involves the $p$-rank on the left even when the full $p$-primary group is infinite.

## The class-field module and the primitive local functional

Let $K_\infty=K(E[\mathfrak p^\infty])$, $\Delta=\mathbf F_p^\times$, $\Gamma=1+p\mathbf Z_p$, $\mathcal R=\mathbf Z_p[[\Gamma]]$, and let $e$ be the $\varepsilon$-projector. Let $X$ be the Galois group over $K_\infty$ of its maximal abelian pro-$p$ extension unramified outside $\mathfrak p$. Let $U,C$ denote the inverse limits under norm of the completed local units at $\mathfrak p$ and the elliptic units in this tower. Rubin, Propositions 11.3 and 11.6 and Theorem 12.9, gives
$$
 eX\text{ torsion with no finite submodule},\quad
 eC=\mathcal R\,e\boldsymbol u_{\mathfrak b},\quad
 \operatorname{char}(eX)=\operatorname{char}(eU/eC).
$$
The displayed smoothing condition is the generator condition in Proposition 11.6. With a compatible choice of division points, $\boldsymbol u_{\mathfrak b}$ has Coleman series $\Lambda$ by Definition 8.1 and Proposition 8.2. Changing the division generator acts on the projected and specialized unit by a $p$-adic unit.

Put $B_\eta=(\mathbf Q_p/\mathbf Z_p)(\eta)$. Restriction gives
$$
   \operatorname{Sel}_{\mathrm{BK}}(K,B_\eta)
     =\operatorname{Hom}_{\Delta\times\Gamma}(X,B_\eta).
$$
Indeed, $\eta$ factors through the division tower, with tame character $\varepsilon$. Inflation and transgression vanish by a central scalar of nontrivial residual character. Away from $\mathfrak p$ the local condition is unramified. At the conductor primes the nontrivial prime-to-$p$ inertia character on $B_\eta$ is the original one on $T_{\mathfrak p}E$; the tame inertia in the division tower has order prime to $p$. Thus no extra $p$-ramification can disappear on restriction there. At $\bar{\mathfrak p}$ the tower and the representation are unramified. The unramified subgroup for the divisible coefficient is zero because Frobenius minus one is a nonzero isogeny. The local finite space at $\mathfrak p$ is full for the rational representation by its positive cyclotomic weight two and the absence of invariants for it and its Tate dual. It remains full for the divisible quotient since the residual Tate-dual invariants vanish by nonanomalousness: the residual character of $B_\eta$ is $\alpha$. These are also the local comparisons in the weight-three source. Kato's Theorem 14.2 and the integral comparison there give finiteness of this Selmer group and the exact identity for its $p$-torsion with the original finite Selmer group. Rubin's Proposition 12.7, with $\gamma-\eta(\gamma)$ in place of $\gamma-\psi(\gamma)$ in its proof, therefore computes its order by the specialization of $\operatorname{char}(eX)$. The kernel of $\gamma-\eta(\gamma)$ is finite and hence zero.

The module $eU$ is free of rank one over $\mathcal R$. For clarity, the $e$-component of the local multiplicative inverse limit is already its unit component, since the valuation quotient has trivial $\Delta$-action. Specialization at $\Gamma=1$ gives $eU_1$ at $K_{1,\mathfrak p}=K_{\mathfrak p}(E[\mathfrak p])$. Indeed, the local $H^2_{\mathrm{Iw}}(\mathbf Z_p(1))$ is $\mathbf Z_p$ with trivial $\Delta$-action by local invariant and corestriction, so it gives no specialization term. The completion does not contain $\mu_p$, by Rubin's Lemma 10.9 under nonanomalousness. Thus $eU_1$ is $\mathbf Z_p$-free of rank one, as follows from the local logarithm over $\mathbf Q_p$ and the normal basis theorem. Nakayama and the rank-one assertion in Rubin's Proposition 11.4 give freeness. Rubin's Lemma 6.8 and norm compatibility give surjectivity of $\delta_\infty:eU\to T_{\mathfrak p}E$: choose finite preimages at arbitrary upper levels of a compatible Tate generator and use compactness. Wiles's formula, Rubin's Theorem 12.3, now shows that for a basis $u$ of $eU$ its Coleman series $f_u$ satisfies $D\log f_u(0)\in\mathbf Z_p^\times$. The derivative here is $(Df_u)/f_u$; the factor $\pi-1$ in that formula is a unit.

Over the completed maximal unramified integer ring $\mathcal O^{\rm nr}$, choose a height-one formal isomorphism $\Phi:\widehat{\mathbf G}_m\longrightarrow\widehat E$ carrying $\zeta-1$ to $P$. Write $\Phi^*\omega_E=c\,dY/(1+Y)$ with $c$ a unit. Attach to each $u$ the bounded integral Amice measure $\mu_u$ with transform $(D\log f_u)(\Phi(Y))$. Its linear functional
$$
 \mathcal M(u)=\int_{\mathbf Z_p^\times}x/[x\bmod p]\,d\mu_u(x)
$$
has group character $\eta$. In fact $g$ on a Coleman series is substitution by $[\psi(g)]$ on $\widehat E$. Applying $D\log$ contributes $\psi(g)$; the remaining integral contributes $\psi(g)/\varepsilon(g)$. Additivity follows from the logarithmic derivative. Modulo $p$, the integral on units is the mass on units. The norm identity $\prod_{P'\in E[\mathfrak p]}f_u(Z+P')=f_u([\pi]Z)$ and logarithmic differentiation give
$$
 \mathcal M(u)\equiv (1-\pi/p)D\log f_u(0)\pmod{p\mathcal O^{\rm nr}} .
$$
Indeed $p^{-1}\sum_{t\bmod p}(D\log f_u)(\Phi(\zeta^t-1))$ is the mass on $p\mathbf Z_p$. The multiplier $1-\pi/p=1-1/\bar\pi$ is a unit by nonanomalousness. The local basis has unit image. It follows that the valuation of $\mathcal M(\boldsymbol u_{\mathfrak b})$ is exactly the valuation of the specialized characteristic generator, with no local index remaining.

Multiplicative Fourier inversion gives $\sum_{t\ne0}[t]\zeta^{tx}=G_1/[x\bmod p]$ for $x$ a unit and zero for $x\in p\mathbf Z_p$. Applying it to $x\,d\mu_{\boldsymbol u_{\mathfrak b}}$ gives $\mathcal M(\boldsymbol u_{\mathfrak b})=c S_1/G_1$. The same calculation with $[t]^j$ shows $S_j/G_j$ is integral for any $0<j<p-1$, whether or not the associated local functional is primitive. One has $v_p(G_j)=(p-1-j)/(p-1)$. To see this, expand $\zeta^t=(1+(\zeta-1))^t$ with $1\le t\le p-1$. The first coefficient not divisible by $p$ occurs at degree $p-1-j$, by summing the polynomials $t^j\binom{t}{k}$ over $\mathbf F_p^\times$. Earlier $p$-divisible terms have strictly greater valuation. This proves (1) and (2).

## An average bound on the primitive orbit at the same marked prime

Put $d=p-1$, let $J=\operatorname{Gal}(K(\mu_d)/K)\subset(\mathbf Z/d)^\times$, use representatives $1\le j<d$, and write $m=|J|$. The following bound is uniform as $p$ runs through the specified split primes:
$$
 {1\over m}\sum_{j\in J}v_p(S_j/G_j)
 \ \le\ \frac32+O\!\left({\log\log p\over\log p}
                             +{2^{\omega(d)}\over\varphi(d)}\right). \tag{3}
$$
All summands are finite and nonnegative. For the proof, $V=K(E[\mathfrak p])$ is totally ramified above $\mathfrak p$ of degree $d$, whereas $K(\mu_d)$ is unramified there. Thus they are disjoint over $K$. In the compositum the $V/K$-automorphisms multiply each $S_j$ by roots of unity, and the $K(\mu_d)/K$-automorphisms carry $S_1$ to all the $S_j$. Nonvanishing of $S_1$ proves theirs.

There is a fixed integer $A>0$ such that $AW(P')$ is integral at every finite place for all the nonzero points $P'\in E[\mathfrak p]$ considered here after omitting finitely many $p$. To see this, take a fixed number field over which $E$ has good reduction everywhere and all poles of $W$ are rational. After clearing finitely many vertical denominators, $AW$ is an integral section with poles confined to the closures of its horizontal pole divisor. Away from residue characteristic $p$, $P'$ reduces to a point of exact order $p$, whereas all poles have orders dividing a fixed integer prime to $p$. At residue characteristic $p$, a specialization of $P'$ has order $1$ or $p$, while every pole has nontrivial prime-to-$p$ reduction. This proves the assertion; global potential good reduction can equivalently be used place by place at the finitely many bad places.

At any archimedean embedding the points range over the lattice of one of the two split isogenies. Its spacing is comparable to $p^{-1/2}$. Distances to any fixed old pole are bounded below by $c_0p^{-1/2}$ because multiplication by its fixed torsion order sends the difference into the same division lattice. In each annulus of radii comparable to $k/\sqrt p,(k+1)/\sqrt p$ there are $O(k+1)$ lattice points. The double-pole bound now gives $\sum_{t\ne0}|W([t]P)|\ll p\log p$, uniformly for both complex embeddings and every choice of division generator. All coefficient roots of unity have archimedean absolute value one.

Apply the product formula to the nonzero algebraic integer $AS_1$ in the compositum of degree $2dm$ over $\mathbf Q$. Above $\mathfrak p$ the coefficient field splits completely and the $m$ valuations, each counted with local degree $d$, are $v_p(S_j)$ after excluding $p\mid A$. All other finite valuations are nonnegative. We obtain $\sum_j v_p(S_j)\le 2m(1+O(\log\log p/\log p))$. Because $K=\mathbf Q(\mu_3)$ and $3\mid d$, the orbit consists of the invertible $j\equiv1\bmod3$. Inclusion-exclusion over primes dividing $d$ other than $3$, followed by summation on progressions modulo $3$, gives $\sum_{j\in J}(j/d-1/2)=O(2^{\omega(d)})$. In particular the average Gauss valuation is $1/2+O(2^{\omega(d)}/\varphi(d))$. This proves (3).

For example, among these primitive characters the proportion with normalized valuation at least four is at most $3/8+o(1)$. Equation (2) singles out $j=1$. A bound for that one summand along infinitely many study primes remains necessary to apply (2) to the original curve. The arithmetic role of $j=1$ comes from $\psi^2/\varepsilon\equiv\psi\bmod p$ and the local-index calculation above.

[Rubin, *Elliptic Curves with Complex Multiplication and the Conjecture of Birch and Swinnerton-Dyer*, §§6–8, 10–12](https://swc-math.github.io/notes/files/99RubinCM.pdf).
