# Simultaneous central zeros at every matched wild supercuspidal system

**Theorem (proved).** Use the actual pair, depth $n\ge1$, $L=p^{2n}$, $a=1,2$, $\theta=\psi(\delta|_{G_K})^{a-1}$ and $f$ of [the rational detection theorem](R2119-every-matched-wild-type-detects-a-true-pole-on-the-original-rational-quotient.md). If $\operatorname{ord}(\theta^2)>2$, then
$$
                 j(E)\notin\mathbf Z
       \quad\Longrightarrow\quad
                 L(f/K,\theta,1)=0
$$
for **every** matched $f$ at $(aL)^2$. Here the value is primitive. One may in particular use every primitive $\lambda$ whose prime-to-$p$ part has order $>4$. The statement includes exact matching of the two local angular characters at $p$, even when this produces a nontrivial local Euler factor.

More generally let $f$ have the same matched $p$-type and level $L^2$, $4L^2$ with binary sign, or $2L^2$ with Steinberg type. In the third case assume $\theta$ unramified at two and two inert in $K$. In all cases allow any ring character $\theta$ of $K$, $\operatorname{ord}(\theta^2)>2$. For a finite Galois extension $F/\mathbf Q$ containing its field over $K$,
$$
 L(f/K,\theta,1)\ne0
  \ \Longrightarrow\
 e_f(A_f(F)\otimes\mathbf C)^{\theta^{\pm1}}=0.                  \tag{1}
$$
Both sides concern the same joint embedding. This second assertion needs no actual curve.

## 1. The local checks

We use the [joint dihedral comparison, §§2–3](R2119-the-dihedral-selmer-comparison-for-each-coupled-binary-sign-system.md), spelling out the changes to its hypotheses. In the second assertion $K$ is still imaginary quadratic with $p$ inert. The weight-one dihedral newform $g$ for $\rho=\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\theta$ has central character the quadratic character of $K$. The degree-two representation is irreducible and its reflections have eigenvalues $1,-1$.

At $p$, the two distinct inverse inertia characters of $f$ have wild order $p^{2n-1}$ by [the compact induction computation, §4](R2119-the-matched-character-at-twice-the-cartan-depth-and-every-primitive-cusp-digit.md). A quadratic self-twist has to fix these characters individually since their wild restrictions differ. Thus it is unramified there. At two a ramified quadratic character is nontrivial on wild inertia while the spherical, Steinberg and sign types all have trivial wild inertia. This excludes ramification at two even for an inner twist to another embedding. Spherical places elsewhere also exclude ramification. There is no nontrivial quadratic self-twist unramified at all finite places, so $f$ is non-CM. The abelian field cut out by its inner twists is unramified away from $p$ since the central character is trivial and hence all inner twists are quadratic. This field cannot contain $K$.

The local Dirichlet-series factor used for interpolation at $p$ is one, by $a_{p^r}(f)=0$ for $r\ge1$ and omission of the correcting Dirichlet factor at the level primes. The primitive tensor factor need not be one. Its Weil representation has monodromy zero, and on inertia invariants all arithmetic eigenvalues in the motivic Euler polynomial have complex absolute value $\sqrt p$. Indeed the $f$-parameter is induced from an unramified quadratic extension with the weight-two determinant, and Frobenius interchanges the two inertia lines. The finite Artin factor preserves this absolute value, including on an invariant subspace. Each omitted polynomial term $1-\alpha p^{-1}$ is therefore nonzero. This also handles cancellation of just one pair of characters. At two in the sign case the identical argument applies by the depth-zero parameter. In the Steinberg case $g$ is unramified at two, so this is singly bad. At all remaining bad primes the primitive and interpolated factors agree by the singly bad computation in [the cubic comparison, §1](R2119-rank-zero-with-common-ramification-in-the-actual-cubic-principal-series.md). Thus a nonzero primitive value gives the required nonzero imprimitive value.

## 2. Selmer implication and application

Over the inner-twist field the image of $\rho$ contains a reflection and all squared rotations, the latter by commutators. Since $\operatorname{ord}(\theta^2)>2$, some such rotation has distinct eigenvalues. The restriction thus remains absolutely irreducible modulo all but finitely many coefficient places. These are precisely the finite-image tests of the joint comparison. In particular the order of the restriction of $\theta$ to units at $p$ plays no role in this step. By the product-image result used there (Studnia, 2026, [Propositions 1.5 and 2.1](https://doi.org/10.1007/s40993-026-00718-1)), one can use the same ordinary-prime choice at an auxiliary prime away from both levels, with reflection Frobenius for $g$. The proof of §3 there now applies verbatim: at a first good place use the identity and a reflection for Chebotarev, then the Deligne norm bound for ordinarity at a place of the joint field. For this latter place the product has the irreducible tensor representation, the unipotent and reflection pair for a free rank-one quotient, and the pair $(-I,1)$ acting as minus the identity. The two ordinary Artin roots are distinct. Apply Kings–Loeffler–Zerbes, [*Rankin–Eisenstein classes and explicit reciprocity laws* (2017), Theorem 11.6.6(ii) and Proposition 11.7.2](https://www.intlpress.com/site/pub/files/_fulltext/journals/cjm/2017/0005/0001/CJM-2017-0005-0001-a001.pdf), with the comparison's scalar extension and finite descent. The Kummer injection for the new quotient gives (1).

For the actual $\theta$ the rational idèle condition follows from the doubled-depth theorem and from the quadratic sign being restricted from $\mathbf Q$ (on rational idèles the norm is a square). Its square is $\psi^2$. The prime-to-$p$ part of $\psi$ has precisely the tame order of $\lambda$, since the residual image of $G_K$ is the whole nonsplit Cartan. Thus the stated order condition holds for the indicated choices. Take $F=\mathbf Q(E[2L])$ in (1). The nonzero eigenspace supplied separately at each matched system by the rational detection theorem proves simultaneous vanishing.
