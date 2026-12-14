# R4155 — The entire nonsplit Cartan Fermat block is a two-branch Hecke order and its canonical divided eigenfunction has unit full-fibre trace

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-entire-nonsplit-cartan-fermat-block-is-a-two-branch-hecke-order-and-its-canonical-divided-eigenfunction-has-unit-full-fibre-trace.md)。以下保留全部证明正文。

# The entire nonsplit Cartan Fermat block is a two-branch Hecke order and its canonical divided eigenfunction has unit full-fibre trace

Let $p$ be a sufficiently large prime inert in $K=\mathbf Q(\sqrt{-3})$. Use the definite algebra ramified at $3,\infty$, the fixed conductor-$27$ type and its toric test line at $3$, and spherical level away from $3,p$. At $p$ take the inverse image of the nonsplit Cartan in the maximal compact. The residual projective group and Cartan are $G=\operatorname{PGL}_2(\mathbf F_p)$ and $T=\mathbf F_{p^2}^{\times}/\mathbf F_p^\times$. Localize the integral scalar weight-two functions at the good-prime residual system of $f_0=\theta(D)$, with the marking of the [original first orbit](../notes/2026-12-14-the-true-first-inert-fermat-orbit-on-the-fixed-definite-algebra-its-real-square-root-and-two-or-four-old-points-per-color.md).

The localized scalar module has a basis $\phi,V$ over $\mathbf Z_p$. Here $\phi$ is the spherical old form normalized to one at the passive CM point and $\phi_1=\phi+pV$ is the actual marked first-orbit form with the same normalization. In the two characteristic-zero eigensystems the algebra of good Hecke operators is exactly
$$
      \{(x,y)\in\mathbf Z_p^2:x\equiv y\bmod p\}.
$$
With the original real color phases the genuine slopes of both curves are evaluations on the same integral function,
$$
          U_{19,p}/p=D_{19}(V),\qquad U_{37,p}/p=D_{37}(V).
$$
There is an unconditional unit evaluation on $V$ with the full fibre over the passive old point. Indeed the entire fibre trace to the old scalar module is $-(p-1)\phi$.

## The characteristic-zero block at the full nonsplit Cartan level

Use the fixed finite type projector at $3$ and its $K_3^\times$ projector from the [marked-type isolation](../notes/2026-12-14-one-order-three-inertia-element-isolates-the-marked-first-orbit-definite-line-by-a-single-hecke-operator-at-all-precisions.md). Their denominators and the orders of the old finite stabilizers are units for large $p$. At maximal level at $p$ the scalar space has dimension one. The selected $3$-type forces conductor $27$, excludes automorphic characters of the quaternion algebra, and $S_2(\Gamma_0(27))$ has dimension one. At first principal level the action of $G$ is integral. For a fixed finite coefficient lattice taking definite forms is exact under reduction by averaging over the fixed old stabilizers. Thus the possible residual good-prime systems of a characteristic-zero finite $G$-type occur among the systems of its simple residual coefficient weights.

Any nonsplit Cartan invariant is fixed by the first principal subgroup. The irreducible smooth $\mathrm{GL}_2(\mathbf Q_p)$ representations with such invariants have unramified or tamely ramified principal series, special, or depth-zero supercuspidal type. Equivalently the finite principal invariants decompose under $\mathrm{GL}_2(\mathbf F_p)$: a cuspidal finite type inflates to a depth-zero supercuspidal type, while an irreducible finite type with a unipotent invariant belongs to a Borel principal block. One-dimensional local representations are excluded in the global cuspidal representation. A special representation, including its tame twists, has reducible local $p$-adic Galois representation in weight two. After twisting it is the semistable special extension of two characters. Thus its residual semisimplification at $p$ differs from the locally irreducible $F_1[p]$.

For a regular principal finite type with characters $x^a,x^b$ on the diagonal, put $r\equiv a-b\bmod(p-1)$ with $1\le r\le p-2$. The symmetric-power degrees of its two residual factors are $r,p-1-r$. Central triviality forces these degrees even, hence between $1$ and $p-3$. For the cuspidal finite type attached to $\theta^k$, $\theta(x)=\operatorname{Teich}(x/\bar x)$ on the nonsplit Cartan, it suffices to take $1\le k\le(p-1)/2$ up to inversion. The midpoint quadratic character is nonregular. The factors are
$$
  \det^{1-k}\operatorname{Sym}^{2k-2},\qquad
                    \det^k\operatorname{Sym}^{p-1-2k}.
$$
These finite-group reduction formulas can be checked by summing the symmetric-power characters on split and nonsplit regular elements and matching scalar dimensions. For the cuspidal formula write the character exponent as $2k-(p+1)k$ in the two-digit convention. See [Schein, *Reduction modulo p of cuspidal representations*](https://doi.org/10.1112/blms/bdn117).

Consider a symmetric-power factor of degree $0\le r'\le p-3$ with a determinant twist. Lift its coefficients at level prime to $p$ after determinant adjustment as in the marked-type calculation, by exactness of old stabilizer invariants and the finite Hecke lifting lemma. On norm-one inertia all determinant and cyclotomic twists are trivial. An ordinary system has only niveau-one inertia on semisimplification and cannot match. For a nonordinary system the two exponents on order-$p+1$ inertia are $\pm(r'+1)$, by the weight-$r'+2$ inertia formula. The old supersingular exponents there are $\pm1$. Only $r'=0$ can match. This excludes the regular principal types. The cuspidal possibilities with $r'=0$ are $k=1$ with the trivial weight, and $k=(p-1)/2$ with the quadratic determinant weight. For the latter a good weight-two supersingular system after the quadratic determinant twist has full niveau-two exponents $1+(p^2-1)/2$ and $p+(p^2-1)/2$. Neither equals $1$ or $p$ modulo $p^2-1$. An ordinary system remains locally reducible after twisting. The same computation excludes a scalar quadratic finite twist of a spherical principal series by untwisting the actual characteristic-zero form to good level at $p$. Equal inertial characters in a central-trivial principal series can only be trivial or quadratic. The inertia formulas here are those of [Edixhoven, *The weight in Serre's conjectures on modular forms*](https://doi.org/10.1007/BF01232041).

The unramified principal series has principal invariants the functions on $\mathbf P^1(\mathbf F_p)$, where $T$ acts transitively. Its Cartan invariant is the single old $\phi$. For the marked regular cuspidal type $k=1$ take a stable coefficient lattice $\Lambda$ over a sufficiently large unramified local integer ring $\mathcal O$, with residue field $k_0$. Write $S(-)_{\mathfrak m}$ for definite forms with the fixed type and toric line at $3$, localized at the good-prime maximal ideal of $f_0$. The two Jordan--Hölder factors of $\Lambda/\varpi$ are $1$ and $W=\det\operatorname{Sym}^{p-3}$, each once. Exactness at the old finite stabilizers followed by localization gives
$$
 \operatorname{rank}_{\mathcal O} S(\Lambda)_{\mathfrak m}
 =\dim_{k_0} S(1)_{\mathfrak m}+\dim_{k_0} S(W)_{\mathfrak m}=1+0.
$$
Indeed the $W$ factor has norm-one inertia exponents $\pm(p-2)$ in the nonordinary case, and reducible local semisimplification in the ordinary case. The trivial factor lifts to the one-dimensional old space by the same exactness. The genuine $\theta(\Psi_1)$ already occupies this entire one-dimensional multiplicity space. The finite type has a single $T$-invariant by the nonsplit torus character formula. Thus the localized scalar space has precisely two characteristic-zero lines. A further eigensystem congruent to arbitrary depth would increase one of these characteristic-zero multiplicities. The count includes principal characters of orders not dividing $p+1$ and is independent of the ramification comparison below.

## The actual lattice and its congruence ideal

The scalar eigenfunction $\phi_1$ is defined over $\mathbf Q_p$ after the passive normalization. Indeed the real coefficient field of the marked first-orbit form splits completely at $p$, the scalar multiplicity is one and passive evaluation is nonzero. Its normalized values are integral. The cyclic cuspidal lattice with generator fixed by $T$ has a trivial quotient, and evaluation with its $T$-fixed functional reduces precisely to that quotient. The unique integral type eigenline has image a unit multiple of the spherical old form by the marked-type isolation. Hence over the entire scalar set
$$
                       \phi_1\equiv\phi\pmod p .
$$
Even if a larger coefficient field was used for the finite type, the normalized scalar values belong to $\mathbf Q_p$, so equality in the residue field gives divisibility by $p$ in these values. Thus $V=(\phi_1-\phi)/p$ is an actual integral function with $V(O)=0$.

The two good eigencharacters have congruence depth exactly one. On principal ideals prime to $3p$ the relative character is $\Psi_1/D=\theta(\lambda)/(\lambda/\bar\lambda)$. Choose a residue at $3$ fixing the primary generator convention. At $p$ choose $\lambda\bmod p^2$ of the form $w(1+pb)$ with $w$ a Teichmüller unit whose old character value is distinct from its conjugate modulo $p$, and $b\bmod p$ outside $\mathbf F_p$. There are split rational primes $s$ with a generator in this ray class by prime ideal equidistribution over $K$; prime ideals of rational degree two have density zero. At such an $s$ the two conjugate head values of $D$ are distinct, and the relative characters on the two factors are inverse with first increments $p(\bar b-b)$ and $p(b-\bar b)$. Writing $a_s,a_s'$ for the two weight-two eigenvalues gives
$$
                             v_p(a_s'-a_s)=1 .                        \tag{1}
$$
For every good $s$ their reductions agree.

If $V$ reduced to a multiple of $\phi$, its value at $O$ would make that multiple zero. The eigenfunctions would agree modulo $p^2$ everywhere, contradicting (1) by applying $T_s$ at $O$. Thus $\phi,V$ are independent modulo $p$ in the entire scalar lattice. The characteristic-zero dimension computation and saturation give the asserted basis. In this basis
$$
              T_s\phi=a_s\phi,\qquad
              T_sV=a_s'V+\frac{a_s'-a_s}{p}\phi .
$$
The identity and any good $T_s$ as in (1) span the displayed two-branch order over $\mathbf Z_p$. The scalar lattice realizes its regular module, with cyclic generator $V$. Modulo $p$ that $T_s$ has a single nontrivial Jordan block.

## The full trace and the two localized color divisors

Normalize the trace by summing over all flags, including their stabilizer multiplicities, so trace of an old pullback multiplies it by $[G:T]=p(p-1)$. The cuspidal finite type of $\phi_1$ has no $G$-invariant. Consequently
$$
                 \operatorname{Tr}(V)=-(p-1)\phi                     \tag{2}
$$
exactly at each old point. In particular the full-fibre reading over $O$ on $V$ is a unit. Use the Brandt mass pairing with stabilizer denominators at both levels, in the convention that trace is adjoint to pullback, and write $c=(\phi,\phi)_{\rm old}$. This is a fixed positive rational unit for large $p$. The distinct eigenlines are orthogonal. We obtain
$$
 (\phi,\phi)_{\rm ns}=p(p-1)c,\qquad
 (\phi,V)_{\rm ns}=-(p-1)c,\qquad
 (\phi_1,\phi_1)_{\rm ns}\equiv-p(p-1)c\pmod {p^2}.
$$
Here $(V,V)_{\rm ns}$ is integral since the stabilizers have order prime to $p$. The individual passive-normalized new norm thus has valuation exactly one. The displayed off-diagonal and old diagonal entries also show that the full pairing on the localized lattice is unimodular.

Take $D_q$ to be the signed old color functional including its fixed cubic phase. Its old value is zero by $L(D\nu_q,1)=0$, and its new value is $U_{q,p}$ by the passive normalization. Thus $D_q(V)=U_{q,p}/p$ exactly. The orthogonal projection of its mass-dual divisor onto the new eigenline is
$$
            \frac{p}{(\phi_1,\phi_1)_{\rm ns}}\ D_q(V)\,\phi_1 .
$$
The first factor is a unit. On the localized scalar lattice the two color functionals both annihilate $\phi$, leaving only one direction in the integral dual. Modulo $p$ the trace over the passive fibre is a nonzero generator of that direction by (2). A unit reading for either actual $D_q$ on $V$ proves finiteness of the entire usual $p$-primary for the corresponding fixed curve. The unconditional reading over $O$ sums $p(p-1)$ flags. Its generation by either of the fixed small-support color divisors on this residual block remains to be established.

For comparison there is a ramification test on the first difference. Take two weight-two representations becoming crystalline Barsotti--Tate over the projective tame field $L/K_p$ of degree $p+1$. After choosing a congruence of their lattices modulo $\varpi^b$, take the lattice of congruent pairs inside the direct sum. In a basis given by one diagonal lift and the second summand multiplied by $\varpi^b$, its reduction modulo $\varpi$ is the residual self-extension with off-diagonal cocycle the difference divided by $\varpi^b$ (with the usual residual inverse on the right). Over $L$ the rational direct sum is crystalline of weights in $\{0,1\}$. The integral Barsotti--Tate correspondence realizes its stable lattice on a $p$-divisible group. Reduction modulo $\varpi$ is a killed-$p$ finite flat subquotient, also for ramified coefficients, by restriction of scalars and schematic closure of a stable subgroup in the $p$-torsion. Its Serre upper jumps over $L$ are bounded by Fontaine's $u\le(p+1)(1+1/(p-1))-1=p+1+2/(p-1)$. If the two lifts have the same fixed minimal old inertia and determinant, any off-diagonal adjoint component of this difference is a global relaxed class. A nonzero one would have break $p+2$ by the [full projective adjoint calculation](../notes/2026-12-14-the-global-off-diagonal-adjoint-line-of-the-original-inert-fermat-system-has-the-last-possible-break-in-the-full-projective-tame-field.md). On the wild subgroup the residual system is unramified, so projection onto this summand preserves the ramification bound. The off-diagonal component therefore vanishes. This applies directly to $\phi,\phi_1$, whose actual difference (1) is diagonal on $G_K$. This ramification check concerns lifts becoming crystalline over the stated $L$. The full scalar Cartan level was treated by the type calculation above.
