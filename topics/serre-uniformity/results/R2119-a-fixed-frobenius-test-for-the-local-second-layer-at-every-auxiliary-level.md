# A fixed Frobenius test for the local second layer at every auxiliary level

Fix $p>67$. Let $t,u$ range over primes $i\ne p$ with $i\not\equiv\pm1\bmod p$ and $q_p(i)=(i^{p-1}-1)/p\ne0\bmod p$. Use the actual rank-two fundamental lattices $T_i$ and their common residual module
$$
         0\longrightarrow C=\mathbf F_p e\longrightarrow M
                               \longrightarrow\mu_p\longrightarrow0
$$
as in [the fixed-field theorem](R2119-exact-fixed-field-variation-of-a-common-actual-selmer-subspace.md), with a fixed perfect alternating pairing on $M$. Its rational line and quotient are fixed once for all. Write
$$
      A=\operatorname{ad}^0 M,\qquad A^*(1)=\operatorname{Sym}^2 M .
$$
The identification uses $(v w)(x)=\langle xv,w\rangle$ for $x\in A$, a symmetric expression in $v,w$ by trace zero.

**Theorem.** There is a fixed finite Galois extension $K_p/\mathbf Q$ unramified away from $p$ at finite places such that equal arithmetic Frobenius conjugacy classes of $t,u$ imply a strict isomorphism
$$
                 T_t/p^2\simeq T_u/p^2
                     \quad\text{on }G_{\mathbf Q_p}.
$$
Strict means that it induces the prescribed identification on $M$. It identifies the two local Kummer conditions at height two over every finite extension of $\mathbf Q_p$.

## 1. A small space of possible local differences

Write $\rho_i$ in lift bases with the same reduction, and
$$
            x(g)=(\rho_t(g)\rho_u(g)^{-1}-1)/p\bmod p .
$$
This is a cocycle in $A$, well-defined up to coboundary. Its lower-left projection to $\mu_p$ represents
$$
                    \Lambda_p\left([t]/q_p(t)-[u]/q_p(u)\right) \tag{1}
$$
for a fixed nonzero $\Lambda_p$, by [the second-layer theorem](R2119-rigidity-of-the-second-galois-layer-across-non-wieferich-auxiliary-levels.md). In particular that projection is a coboundary on $G_{\mathbf Q_p}$. Remove it there by a strict change of basis, so the resulting local cocycle is upper triangular with diagonal $h,-h$. The additive character $h$ is independent of the triangularization, since the lower-left module has no invariants and upper triangular coboundaries have zero diagonal.

We claim that $h$ is unramified. Over $U=\mathbf Q_p(p^{1/(p+1)})$ identify the integral residual models by [the finite flat uniqueness theorem](R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height.md). Take the Baer difference of the actual finite flat extensions of $\mathcal M$ by itself at height two. The lifting-and-multiplication map is the difference of two identities, so this extension is killed by $p$. Generically it is the extension with cocycle $x$: in the fiber product of the two lifts with common reduction, quotient by the diagonal copy in the kernels, and take the difference of lifted coordinates divided by $p$.

Pull back to $\mathcal C$ on the quotient side and divide by $\mathcal C$ on the kernel side. The result is an extension by $\mathcal C^D$, generically split by (1). Its generic section extends integrally: take its finite flat closure. This has connected special fiber as a closed subgroup of the connected extension. The map to $\mathcal C$ is a generic isomorphism, hence integral by the order-$p$ argument in Section 5 of the finite flat theorem (both parameters have valuation $p-1$). The section is unique generically because $\mu_p(U)=0$ in additive notation.

Before dividing by $\mathcal C$, take the inverse image of this section. This is a finite flat extension of $\mathcal C$ by $\mathcal C$ with generic character $h|_{G_U}$, as is seen in the triangular coordinates. The fiber over the integral section extending $e$ is a $\mathcal C$-torsor. Its generic character has conductor exponent at most $p$: the discriminant bound of [the isogeny calculation](R2119-exact-local-isogeny-selmer-conditions-and-the-moving-ray-class-group.md) gives $(p-1)(b_U+1)\le p(p-1)$ in the ramified case. A ramified additive character of $\mathbf Q_p$ has positive break one by local class field theory, so its restriction to $U$ would have break $p+1$ by tame base change. This is impossible.

Moreover $h=0$ implies $x$ is locally a coboundary. The remaining upper-entry cocycle is in $H^1(\mathbf Q_p,\mathbf F_p(-1))$, of dimension one by the local Euler characteristic formula. The residual extension is already nonzero there and is killed in the adjoint module by the coboundary of a trace-zero diagonal matrix (the coefficient is $\pm2$). This proves the implication.

## 2. Detecting the remaining unramified character

Let $G_{\mathbf Q,p}$ allow ramification only at $p$ and infinity. There is a cocycle
$$
      Z\in Z^1(G_{\mathbf Q,p},C\otimes M)
              \subset Z^1(G_{\mathbf Q,p},\operatorname{Sym}^2 M)
$$
lifting $[p]$ under $e\otimes M\to\mu_p$. Indeed the kernel is the trivial module and $H^2(G_{\mathbf Q,p},\mathbf F_p)=0$ by global Euler characteristic and Kronecker–Weber: the zeroth and first dimensions are both one. Take $K_p$ to be cut out by the action on $M$, the affine cocycle $Z$ and the cyclotomic character modulo $p^2$. These are finite data and unramified outside $p$.

The cup-evaluation $x\cup Z$ has global reciprocity sum zero. At $p$, in upper triangular coordinates it is $h\cup[p]$ since evaluation at $e w$ uses $xe=h e$. Its invariant detects $h(\mathrm{Frob}_p)$ up to sign. Away from $p,t,u$ both inputs are unramified. Assume $t\ne u$. At each $i=t,u$ split the residual basis by the two Frobenius eigenspaces, retaining $e$ and the fixed quotient coordinate. The unramified class of $Z$ there is represented entirely by its $C^2$ component, since $i\ne1\bmod p$. That component pairs with precisely the lower entry of $x$. By local reciprocity its invariant is the value of that unramified coordinate on arithmetic Frobenius times the valuation of (1), up to one common nonzero normalization. The coefficients are opposite if the Frobenius classes agree in $K_p$, because this also gives $q_p(t)=q_p(u)$. The two unramified coordinates coincide: conjugate the chosen Frobenius lifts to agree on the finite data, noting that the projection onto the trivial eigenline discards all coboundaries. Thus the two terms cancel. We obtain $h=0$, and Section 1 gives strict local isomorphism.

## 3. Integral local conditions

The generic isomorphism extends over $\mathcal O_U$ by the same finite flat uniqueness theorem at height two. The supporting abelian varieties have good reduction there. Their local Kummer images at this height equal the flat cohomology images for the kernels, by Lang's theorem, smooth lifting and the Hecke idempotents. This equality persists under further local base change. For any initial local field descend from its compositum with $U$ by restriction and corestriction, as in the fixed-field theorem, since the degree divides $2(p+1)$. This proves the final assertion.

The global classes in (1) are still distinct for distinct primes. The theorem removes their local ambiguity at $p$ inside each prescribed finite Frobenius class.
