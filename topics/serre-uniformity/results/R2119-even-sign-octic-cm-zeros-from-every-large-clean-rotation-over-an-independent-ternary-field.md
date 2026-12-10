# Even-sign octic CM zeros from every large clean rotation over an independent ternary field

**Proved.** Let $E/\mathbf Q$ be non-CM, $J=j(E)$ and $p>37$ an exceptional prime with $p\equiv1\bmod4$. Put
$$
 k=\mathbf Q(\sqrt{-3p}),\quad M=\mathbf Q(\sqrt{-3}),\quad
 F=M(\sqrt[3]J),\quad n=p+1,\quad n_0=n/(n,6).
$$
Let $K$ be the actual nonsplit quotient, $T=\operatorname{Gal}(L/K)$ the rotations of its projective field $L$, $L_0=L^{T[6]}$. Call a character $\nu$ of $T$ clean if trivial on $T[6]$. It then has **odd** order and is unramified outside $p$ over $K$ by [the ring class quotient theorem](R2119-simultaneous-depth-all-cm-rotations-and-one-curve-relative-rank-including-integral-invariants.md). Let $\psi$ run through the $h(-3p)$ inducing characters of [the three-pairing system](R2119-the-other-congruence-class-via-a-single-cm-orbit-on-the-three-pairing-cover.md), in algebraic weight-one normalization, and $f=f_\psi$ through their weight-two forms. Write $\alpha_B=\alpha\circ N_{B/B_0}$ for pullback of a character of $B_0$ to an extension $B$. Assume for the vanishing conclusions that
$$
               \log^+|J|\ge \delta h(J)                             \tag{1}
$$
for fixed $\delta>0$; in particular integral invariants are included. Suppose $\nu$ is clean of order at least $p^{1/2+\epsilon}$, for fixed $\epsilon>0$ and sufficiently large $p$.

**Independent ternary field.** If $J$ is a noncube and $K\ne M$, put $B=kKM$ (degree eight), and take **either** nontrivial character $\gamma$ of $F/M$. Then
$$
 W_B(\psi_B\nu_B\gamma_B)=+1,\qquad
   \operatorname{ord}_{s=1} L_B(\psi_B\nu_B\gamma_B,s)\ge 2.          \tag{2}
$$
This is one Hecke series of an octic CM field per choice. The estimate holds even at arbitrary wild ternary ramification and with no bound on any external conductor. Thus a family of
$h(-3p)(n_0-O_\epsilon(p^{1/2+2\epsilon}))$
indexed pairs of ideal-class twists and rotations all give these even-sign zeros. This counts indices, allowing the natural symmetries of induced series.

**Other cases.** If $J$ is a cube, $L_{kK}(\psi_{kK}\nu_{kK},s)$ vanishes at one. Its sign is $+1$ exactly when $3$ ramifies in $K$. If $K=M$ and $J$ is a noncube, both $L_{kM}(\psi_{kM}\nu_{kM}\gamma_{kM},s)$ vanish at one, with sign $+1$ exactly when $J\in\mathbf Q_3^{\times3}$. Each positive sign again gives order at least two.

All the root-number formulas themselves are independent of (1). Conversely a nonzero central value at any of the specified characters forces the real-cusp bound $\log^+|J|\ll_{\epsilon,\eta}p^{1/2+\eta}$ for every $\eta>0$, and $\log\operatorname{den}(J)\ll_\eta p^{1+\eta}$. These implications apply to the original characters, including the given cubic field.

## 1. The CM extensions and the actual Selmer classes

In (2) let $C=KM$ and let $R=C^+$ be the real quadratic subfield. Then $k$ is disjoint from $C$ by ramification at $p$. The base change $f_R$ is the cuspidal parallel weight-two CM form induced from $\psi_{kR}$, with trivial central character. Indeed the inducing infinity types remain different after pullback. Restricting the induced representation to $C$ gives induction from $B=kC$. With $\theta=\nu_C\gamma_C$, induction and restriction give
$$
 L((f_R)_C,\theta,s)
  =L_B(\psi_B\nu_B\gamma_B,s)
  =L(f\otimes\operatorname{Ind}_K^{\mathbf Q}\nu
             \otimes\operatorname{Ind}_M^{\mathbf Q}\gamma,s).       \tag{3}
$$
These identities include ramified factors, by induction in stages from the compositum of the three disjoint quadratic fields. For the cube case use $R=\mathbf Q,C=K,\theta=\nu$ and omit the ternary induction. For $K=M$ with a noncube use $R=\mathbf Q,C=M,\theta=\nu\gamma$ and just one induction from $M$ on the right.

The finite-order character $\theta$ is trivial on the ideles of $R$. In the biquadratic case the norm to $K$ of a scalar idele from $R$ is its norm to $\mathbf Q$, and likewise for $M$. Each original dihedral character kills rational ideles by transfer. The same applies in the two simpler cases. The order of $\theta$ is odd, since $n_0$ is odd, and the CM quadratic extension $kR/R$ is not contained in the field cut out by $\theta$ over $C$: $kR\ne C$ and this field has odd degree over $C$.

By [the joint-label theorem, §§1–3](R2119-simultaneous-ternary-labels-at-every-large-rotation-and-the-rank-in-each-large-ring-subextension.md), for every coefficient embedding the points on the actual modular quotient give a nonzero $\theta$-component over $C$ (inversion is immaterial as both orientations occur). In detail, restriction to $G_C$ acts on the marking through the two cyclic groups and the corresponding joint projector is nonzero. In the cube case take the trivial eigenvalue of the transposition if $M\not\subset L$, giving descent to $L$, or just restrict to $G_K$ if $K=M$. The same argument only needs this particular joint label, regardless of (1). If the two characters are arithmetically linked when $K=M$, restriction is by their product. There is no assertion of independence in that case.

To spell out the vanishing implication, take a good auxiliary prime $\ell>3$ split completely in a normal field containing the base and inducing fields, all coefficient and character value fields, and the finite field for $\theta$. Kummer and finite-group descent as in [the arithmetic marking theorem, §5](R2119-every-individual-form-over-the-original-projective-field-with-inertia-forcing-and-no-auxiliary-attachment.md) give nonzero finite Selmer for the $\ell$-adic representation of $f_R$ over $C$ twisted by $\theta$ or its inverse. Here this representation is just the restriction of the one for $f$; this also follows directly from the induction of the $\ell$-adic Hecke avatars. The point may be taken in a larger finite Galois extension: the isotypic component descends to the field of $\theta$ after tensoring with the coefficient field.

Apply J. Nekovář, [*Level raising and anticyclotomic Selmer groups for Hilbert modular forms of weight two* (2012), Theorem A, §0.9](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf). In addition to the CM exclusion above, the auxiliary element in (A1)–(A3) can be chosen directly. Start with an element over $R$ fixing $kR$ and nontrivial on $C$. On the two CM lines its eigenvalues in Tate normalization are $\ell$-adic units in $\mathbf Q_\ell$ by the splitting choices (include the inducing value field). The inertia groups over the two conjugate primes of $kR$ above a split place of $R$ over $\ell$ supply independently all pairs $(u,1),(1,u)$ of units: the characters there are unramified times the cyclotomic character and unramified, in opposite orders. They fix $C$. Multiplying the original element by these inertia elements makes the first eigenvalue one and the second a unit of infinite order. Condition (A1) is automatic for trivial central character. The theorem gives the claimed central zero by contraposition. The same argument shows that a nonzero value entails a missing joint label, so the last two height bounds follow from the joint-label theorem (using its exponent for the denominator with an arbitrarily small tolerance below $\epsilon$).

## 2. Local signs

Use unitary normalization for the local representations and the standard rational additive character. Write $\rho$ for the finite-image representation on the right in (3), either the tensor of the two inductions or the single induction in the other cases. It is orthogonal of even dimension. Its determinant is trivial in (3), and is $\chi_C$ in the single quadratic case (here $C=K$ or $M$). At all finite primes outside $3p$ the local representation of $f$ is a sum of two inverse unramified characters. The same inverse-pair description, now with possibly ramified characters, holds at $p$ by the quartic principal series computation of the three-pairing theorem. For either inverse pair $\mu,\mu^{-1}$ the local sign is
$$
             \det(\rho\otimes\mu)(-1)=\det\rho(-1)
$$
by epsilon-factor duality and even dimension. At infinity tensoring the weight-two discrete-series parameter by the sign character does not change it, and the sign is $(-1)^{\dim\rho}=1$.

At three write $\pi=f_3$ for the unitary local parameter. It is the tame depth-zero supercuspidal type induced from the unramified quadratic extension with residue character of order four trivial on rational residue units and uniformizer value $-1$. It is unchanged by every local quadratic twist. Indeed an unramified quadratic pulls back trivially to the unramified quadratic extension, and a ramified quadratic pulls back on residue units to the order-two character of $\mathbf F_9^\times$, changing the inducing character to its conjugate, with the same value on the uniformizer. Equivalently one may use the ramified quadratic description in the three-pairing theorem.

Since $\nu$ is clean, at three it is unramified over $K$. If three splits in $K$, the local induction is a pair of inverse unramified characters. If three is nonsplit, the unramified local value at a prime of $K$ equals its inverse by anticyclotomicity and is therefore one by odd order. The induction is then $1\oplus\chi_{K,3}$. For the tensor in (3) set $\rho_3'=(\operatorname{Ind}_M^{\mathbf Q}\gamma)_3$. The self-dual representation $\pi\otimes\rho_3'$ has determinant one. In the split case the two inverse twists give local sign $+1$ by duality. In the nonsplit case the two factors agree by quadratic self-twist of $\pi$, and their signs multiply to one by the same duality. This proves (2) since $\det\rho=1$ everywhere else.

For a cube the identical argument at three with $\rho_3'$ omitted gives sign $+1$ there. The other finite primes give
$$
        \prod_{v<\infty,\ v\ne3}\chi_{K,v}(-1)
                   =-\chi_{K,3}(-1),
$$
equal to $+1$ precisely in the ramified case, since the ramified quadratic unit character at three sends $-1$ to $-1$.

Finally let $K=M$ and $J$ be a noncube. Away from three the finite signs are one. At three the clean character is trivial locally on $M$ as just shown. If $J$ is a cube over $\mathbf Q_3$ the local cubic character is trivial and the preceding cube calculation applies. Otherwise it is nontrivial over $M_3$, since an irreducible rational local cubic cannot have a root over a quadratic extension. It is ramified: conjugation in the ramified quadratic field inverts it but fixes unramified characters. Its conductor exponent is therefore at least two. Write $\pi|_{M_3}=\beta\oplus\beta^{-1}$. Indeed the quadratic self-twist by $\chi_{M,3}$ implies reducibility on its index-two kernel by Clifford theory; the determinant gives inverse characters and triviality on wild inertia gives tame $\beta$.

The induction constant squared is $\chi_{M,3}(-1)=-1$. In the two factors over $M_3$ the tame twists of $\gamma_3$ cancel from the product of epsilon factors. Indeed in the conductor-$a$ Gauss sums with $a\ge2$, summation over the last unit layer $1+\mathfrak p^{a-1}$ selects a single nonzero residue class of the summation variable. The two tame characters there and the two uniformizer factors are inverse. This argument uses the trace additive character with its corresponding different exponent. The remaining square of the epsilon factor of $\gamma_3$ equals one: conjugation preserves the additive character and takes $\gamma_3$ to its inverse, and $\gamma_3(-1)=1$. The local sign is thus $-1$. These computations use the usual local induction and duality formulas (J. Tate, *Number theoretic background*, Corvallis proceedings, 1979). They prove all the signs.

All the completed series used here are entire at the center and self-dual in unitary normalization, by the inducing description and conjugate anticyclotomic characters. A zero in sign $+1$ has even order. The number of omitted small-order characters is bounded by $\tau(n_0)p^{1/2+\epsilon}$, as asserted. The simultaneous vanishing of these variable-conductor character families is a necessary condition and has not been ruled out in general.
