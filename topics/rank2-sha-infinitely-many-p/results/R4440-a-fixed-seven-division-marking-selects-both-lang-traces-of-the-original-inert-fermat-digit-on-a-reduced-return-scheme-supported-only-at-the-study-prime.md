# R4440 — A fixed seven-division marking selects both Lang traces of the original inert Fermat digit on a reduced return scheme supported only at the study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-fixed-seven-division-marking-selects-both-lang-traces-of-the-original-inert-fermat-digit-on-a-reduced-return-scheme-supported-only-at-the-study-prime.md)。以下保留全部证明正文。

# A fixed seven-division marking selects both Lang traces of the original inert Fermat digit on a reduced return scheme supported only at the study prime

Let $A=X_0(27):y^2=x^3-432$, $K=\mathbf Q(\sqrt{-3})$, and $\mathcal O=\mathcal O_K$. Give $A$ the differential $\omega=dx/(2y)$ and the CM convention $[w]^*\omega=w\omega$. Write $(7)=\mathfrak l\overline{\mathfrak l}$ for the factorization of the ideal $(7)$, choose a nonzero $T\in A[\mathfrak l]$, let $c$ be complex conjugation, and fix $F=K(A[7])$. Then $cT$ generates the other summand. Invert a fixed finite set $S$ containing $2,3,7$ and the primes ramified in $F$. The normalization, the source, the target and both old labels below are fixed as the study prime varies.

For every inert rational prime $p>7$ outside $S$, put $n=p+1$. Consider the degree-$n$ endomorphisms of $A$ over $\mathcal O_F[S^{-1}]$ subject to the two integral equalities
$$
                    \phi^*\omega=\omega,\qquad \phi(T)=T-cT.                 \tag{1}
$$
The scheme $Z_n$ cut out by (1) is canonically isomorphic over the base to $\operatorname{Spec}(\mathcal O_F/p)$. At each $v\mid p$ its unique point and its complementary endomorphism are
$$
                    \phi=1-u_v\pi,\qquad 2-\phi=1+u_v\pi,                  \tag{2}
$$
where $\pi$ is the $p$-power Frobenius endomorphism of the displayed rational model and $u_v\in\mu_6$ is characterized by $[u_v]\pi T=cT$ in the fibre at $v$. Both maps have degree $n$. All assertions include the places over proper divisors of $n$ in the ambient base.

For $q=19,37$, let $\overline F_{q,p}$ be the genuine unit-disc reduction of the normalized $[n]$-trace of the three old degeneracies of the inert signed differential. Use the [original beta and Lang formula, (1)–(4)](../notes/2026-12-14-one-fixed-positive-beta-functional-on-the-unit-disc-recovers-the-entire-inert-fermat-derivative-and-its-first-digit-is-a-three-isogeny-difference-on-one-frobenius-line.md) and its normalization of $B'_q(0)$ and $\lambda$. On $Z_n$ take the difference of the two finite étale traces, omitting the respective identity sections, of the actual function
$$
 G(P)=\frac{\overline F_{q,p}(x(P)^3/432)-\overline F_{q,p}(0)}{x(P)}.
$$
At $x=0$ the expression is evaluated by polynomial continuation and equals zero. Denote the resulting element of $\mathcal O_F/p$ by $D_{q,p}$. Write $d=x(T)/y(T)$ and $\bar d=x(cT)/y(cT)$, enlarging $S$ by their fixed exceptional primes. There is a single scalar in $\mathcal O_K/p$ at all places of $F$ above $p$:
$$
        \frac{D_{q,p}}{d\bar d}
         =\frac{L_{q,p}}{(d^6)^{(p+1)/6}},
 \qquad L_{q,p}=
  \sum_{\ker(1-\pi)\setminus\{O\}}G-
  \sum_{\ker(1+\pi)\setminus\{O\}}G .                                   \tag{3}
$$
Here $d^6\in K^\times$ and the displayed denominator is a unit at $p$. In particular the weight on the selected return at every $v$ is fixed up to an explicitly determined sixth root of unity. The beta formula identifies $L_{q,p}$ up to its stated nonzero scalar with $p\lambda\bmod p$. If, for infinitely many different $p$, at least one of the two traces is nonzero, the [original signed criterion](../notes/2026-12-14-one-fixed-norm-one-sequence-for-each-original-fermat-cubic-and-the-all-depth-inert-supercongruences-equivalent-to-vanishing-of-its-rubin-quadratic-coefficient.md) and the finite-family principle give one fixed rank-two Fermat cubic with its entire usual primary group finite at infinitely many primes. Formula (3) concerns the first digit. A zero first digit allows a nonzero derivative at higher precision.

## The return scheme

For representability, grade the scheme of morphisms of $A$ to itself by the degree of the graph for the product of the standard projective polarizations. Graphs of degree-$n$ maps of these fixed curves have one Hilbert polynomial. The graph open in that Hilbert scheme, with the zero section mapped to the zero section, represents the degree-$n$ homomorphisms. Equivalently impose the group law on the graph open. The resulting scheme has finite type. It is unramified by rigidity: infinitesimal differences of two lifts with the same reduction are sections of the pullback of the target tangent line, a trivial line on the proper source; their value at the origin is zero. This argument applies at all geometric fibres. Conditions (1) are closed.

In characteristic zero and in every ordinary geometric fibre the full endomorphism ring is $\mathcal O$: it contains this maximal order and an ordinary geometric endomorphism algebra is commutative quadratic. Such endomorphisms preserve $A[\mathfrak l]$. Since the distinct seven-division lines stay disjoint outside seven, (1) has no solution on these fibres.

In any supersingular geometric fibre of characteristic $s$ outside $S$, set $\psi=\phi-1$. The old labels force $\psi(T)=-cT\ne O$, and (1) implies that the differential of $\psi$ vanishes. Thus $\psi$ is an inseparable isogeny. Its degree is divisible by $s$, and its dual also has zero differential: factor $\psi$ through relative Frobenius and use that Verschiebung on a supersingular elliptic curve is inseparable. From $\psi+\psi^\vee=[\operatorname{tr}\psi]$ it follows that $s$ divides $\operatorname{tr}\psi$. Consequently
$$
                       n=\deg(1+\psi)=1+\operatorname{tr}\psi+\deg\psi
                         \equiv1\pmod s.
$$
Because $n-1=p$, the only possible remaining residue characteristic is $p$.

At $p$ the degree norm gives $\deg\psi\le(\sqrt{p+1}+1)^2<2p$. Nonzero inseparability now gives $\deg\psi=p$. The rational model identifies its relative Frobenius target with itself, so $\psi=-[u]\pi$ for a sixth root of unity $u$. Frobenius exchanges the two seven-division eigenspaces because $p$ is inert in $K$. The six units of $\mathcal O$ induce all six automorphisms of the one-dimensional nonzero $\overline{\mathfrak l}$-line, with no repetitions. Exactly one $u$ has $[u]\pi T=cT$, and it is defined over the residue field of $v$. Conversely $(u\pi)^2=-p$, since $\pi u=\bar u\pi$, $u\bar u=1$, and the inert trace of $A$ is zero. Thus both maps in (2) have degree $p+1$, and (1) holds for the indicated map.

No flatness over the number ring is asserted; the return scheme is vertical. The scheme has finitely many points, all closed over $p$. Its Noetherian local rings are Artinian. In such a local ring the universal $\psi$ is a degree-$p$ isogeny: a homomorphism of elliptic schemes that is an isogeny on every geometric fibre is finite locally free, and its degree is then the rank on the residue fibre. Duality gives $\psi^\vee\psi=[p]$ over the local ring itself. Differentiating, using $d\psi=0$ exactly, gives $p=0$ in the local ring. Rigidity now implies that its maximal ideal is zero: $F$ is unramified above $p$ and the residue field was explicitly identified with the base residue field, so relative cotangent space zero gives $\mathfrak m/(\mathfrak m^2+p)=0$, and $p$ already vanishes. The residue field is exactly the base residue field by the explicit rational point. This proves the scheme statement. In particular no unramified or ramified thickening is being used to produce a second digit.

## The two actual traces

In the fibre at $v$, for $u\in\mu_6$ let $L(u)$ be the $G$-trace on $\ker(1-u\pi)$ minus the $G$-trace on $\ker(1+u\pi)$, omitting the origins. Multiplication by $w\in\mu_6$ conjugates $u\pi$ to $w^2u\pi$, and $G([w]P)=w^2G(P)$ because $x([w]P)=w^{-2}x(P)$. Therefore
$$
                         L(w^2u)=w^2L(u),\qquad L(-u)=-L(u).
$$
As $\mu_6=\mu_3\times\{1,-1\}$, this proves $L(u)=uL(1)$ on all six choices. The map $[\sqrt{-3}]$ identifies $\ker(1-\pi)$ with $\ker(1+\pi)$: it interchanges the signs, its nonzero kernel points $(0,\pm12\sqrt{-3})$ do not lie in the positive kernel, and both groups have $p+1$ points. Thus $L(1)$ is exactly the oriented sum of the beta formula.

The nonzero points of $A[\mathfrak l]$ form one $\mu_6$-orbit, and $(x/y)([w]P)=w(x/y)(P)$. This proves $d^6\in K^\times$. It also shows $u_v=\bar d/d^p$ on the marked fibre, since Frobenius on its coordinates takes the $p$-th power. Dividing $u_v L(1)$ by $d\bar d$ proves (3) simultaneously at every $v\mid p$.

The closed scheme has arithmetic degree $[F:\mathbf Q]\log p$ outside the fixed set. This counts the unique marked intersection at each place of the **fixed** field $F$. Each horizontal cyclic subgroup of order $p+1$ has its own generally larger field of definition; the intersection count gives no simultaneous divisibility at all places of all such horizontal fields. The geometry supplies the exact marked return and its multiplicity. A constraint on the original two function traces as $p$ varies is still required.
