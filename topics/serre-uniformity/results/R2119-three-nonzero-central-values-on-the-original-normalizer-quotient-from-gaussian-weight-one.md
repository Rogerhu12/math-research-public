# Three nonzero central values on the original normalizer quotient from Gaussian weight one

**Proved.** Let $E/\mathbf Q$ be non-CM and let $p>37$ be an exceptional prime. Write $C$ for the original nonsplit Cartan, $N$ for its normalizer, $x$ for the original marked point, $k=\mathbf Q(i)$, $c_k$ for its nonidentity automorphism, and $T=\ker(N:(\mathbf Z[i]/p)^\times\to\mathbf F_p^\times)$. An auxiliary dyadic principal level below is fixed absolutely. Differential evaluation refers to the pullback to the original full marking.

**Theorem.** For all sufficiently large exceptional $p$, there exist a primitive finite Gaussian character $\nu$ and a weight-two cuspidal system $f$ of trivial central character such that

- the order $m$ of $\nu_p|_T$ is $\gg\log p$. Alternatively its order may be required to contain any specified prime power dividing $|T|/4$ and exceeding two;
- the odd conductor divides $p^2$, and the dyadic conductor is absolutely bounded. An $N$-invariant differential belonging to $f$ is nonzero at $x$;
- with $\eta=\nu/\nu^{c_k}$, the three central values $L(f,1)$, $L(f\otimes\chi_{-4},1)$, and $L(1/2,\operatorname{BC}_k\pi_f\otimes\eta)$ are all nonzero. The last uses unitary normalization. The angular order of $\eta_p|_T$ is $m/(m,2)$;
- if $p\equiv3\bmod4$, the odd conductor of this very $f$ can be required to equal $p^2$.

There is also a two-input conclusion with exact odd conductor $p^2$ for **both** residue classes of $p$. For $m\to\infty$, two Gaussian characters $\nu,\nu'$ with the same automorphic central character and a possibly different $N$-invariant system $f'$ of the same weight, central character and dyadic bound have
$$
 L(1/2,\operatorname{BC}_k\pi_{f'}\otimes\nu/\nu')\,
 L(1/2,\operatorname{BC}_k\pi_{f'}\otimes\nu/(\nu')^{c_k})\ne0 .
$$
The selected $f'$-differential is nonzero at $x$. For any fixed $\delta>0$, both twisting characters have angular order at least $m^{1-\delta}$ for all sufficiently large $m$.

## The original geometric Cartan fixes the Gaussian weights

Use the real period basis $1,\tau$, with $s=2\Re\tau\in\{0,1\}$ and reflection $c=\left(\begin{smallmatrix}1&s\\0&-1\end{smallmatrix}\right)$. The [original graph calculation](R2119-large-angular-order-and-nonzero-primitive-gaussian-weight-one-values-at-every-original-cartan-graph.md) gives
$$
 h=\begin{pmatrix}t&rv\\v&t+sv\end{pmatrix}\in C,\qquad
 B^t=B,\qquad B^2+sB-rI=0 .
$$
The symmetric $B$'s have irreducible characteristic polynomial. For $u\in SO_2(\mathbf F_p)=T$ every $B_u=u^tBu$ again comes from an actual graph quotient. Its ten even theta constants at $(\tau I+B_u)/p$ are binary Gaussian theta functions with finite $p$-weight $w_{B_u}(X)=\psi(X^tB_uX/2)$; lift $B_u\equiv0\bmod8$ to fix all binary dyadic weights. The character $\psi$ absorbs the same scalar as the norm term.

In the two-variable finite Schrödinger model $w_B$ is the Gaussian line of the Lagrangian $L_B=\{(BX,X)\}$. The stabilizer acts on this line by the Legendre symbol of the determinant of its action on $L_B$. Indeed for the delta function at zero the Siegel unipotent radical acts by a quadratic phase equal to one at zero and the Levi acts by variable change times that quadratic determinant character. The Fourier transform and a symmetric shear transport the delta line to the Gaussian and conjugate the stabilizer. The diagonal $SL_2$ action on the binary variables is the usual finite theta action, determined by the finite Fourier transform and multiplication by $\psi(\|X\|^2/2)$. To fix the matrix convention, changing the marked row $(1,\tau)$ by $M=(a,b;c,d)$ changes the modular argument by $(d\tau+b)/(c\tau+a)$; the connected right slash by $g$ acts on a chirp matrix through the fractional action of the anti-involution $g\mapsto(d_g,b_g;c_g,a_g)$, as one sees on translation and inversion. These two changes cancel: the action on the Lagrangian graph uses $M$ itself (or its inverse for the opposite deck convention).

For the displayed $h$, the second entry after acting on $L_B$ is $(vB+(t+sv)I)X$; multiplying this by $B$ gives the first entry. Its determinant is
$$
 (t+sv)^2-sv(t+sv)-rv^2=t(t+sv)-rv^2=\det h .
$$
Hence $H=C\cap SL_2(\mathbf F_p)$ fixes each of the connected theta vectors exactly. The finite theta model is at principal level $p$ at $p$ and at a fixed principal level at two; equivalently the conductor-two Gaussian newvectors occur at the change of argument $1/p$ up to dyadic factors described in the original calculation.

## Selecting the input on the arithmetic Cartan

For the actual numerical values $b_j(u)$ of the ten theta constants, any element in the common kernel of the **ratios** of characters in their numerical Fourier supports takes each ten-tuple to a common scalar multiple. The original graph calculation bounds this kernel by $\mu_4$, by the theta-null determination of the polarized surface and the classification of the marked graphs. The least common multiple of their Fourier orders is divisible by $|T|/4$. Since $\log\operatorname{lcm}(1,\dots,M)=O(M)$, a nonzero Fourier coefficient has order as in the first assertion; the prime-power alternative follows similarly. Choose such a coefficient of order $m>2$. The connected modular form $F_\gamma=\sum_{u\in T}\overline{\gamma(u)}\,\theta_{B_u,j}$ is nonzero at $x$ after summands are combined. Its primitive constituents are Gaussian with angular label $\gamma$ or its inverse, hence cuspidal. Determinant twists preserve this angular class.

Extend $F_\gamma$ by zero from the chosen determinant component at full level. Equivalently multiply an adelic extension by the indicator of the component, a finite linear combination of determinant twists. Average over $C$ at $p$: precisely $H$ returns to that component, because $\det:C/H\to\mathbf F_p^\times$ is an isomorphism. Its vectors were fixed by $H$, so the average is still nonzero at $x$. Split next by the sign of $N/C$ and by primitive global cuspidal eigensystem, commuting projections. Some $g\in\pi=\mathrm{AI}_k^{\mathbf Q}\nu$ is still nonzero at $x$, fixed by $C$, and of definite normalizer sign. Its local central character at $p$ is trivial on units.

Use conjugate reflection to obtain a holomorphic $g^\sharp\in\pi^\vee$. In connected coordinates this is $\overline{g(s-\bar z)}$ with the full marking reflected accordingly. Conjugation on the $p$-deck group is by $c$, the actual complex conjugation of the original marking, and the dyadic marking is also reflected. Thus $g^\sharp(x)=\overline{g(x)}$ in a compatible frame; its sign at $p$ is unchanged. The holomorphic weight-two cusp product $gg^\sharp$ is $N$-invariant, of trivial central character, and nonzero at $x$. Some weight-two Hecke-isotypic projection $P_f(gg^\sharp)$ is nonzero there. Its Petersson inner product with the original product is its squared norm. The $K(p)$-fixed trivial-central-character constituents have conductor exponent at most two by the depth-zero classification. The fixed dyadic level bounds the exponent at two, and all other primes are spherical.

## Exact odd conductor with the same dual pair at inert $p$

For $p\equiv3\bmod4$, $V=\pi_p^{K(p)}$ is the finite cuspidal of $G=GL_2(\mathbf F_p)$ attached to a regular torus character $\theta$ trivial on scalars. Restricted to the original nonsplit Cartan, it contains every character trivial on scalars once, except $\theta,\theta^p$. This is immediate by restricting its finite character, equal to $-\theta(z)-\theta(z^p)$ on regular elliptic elements and to $p-1$ on scalars. In particular the lines for $1,\epsilon=(\det/p)|_C$ both occur. The signs of $c$ on them are opposite. In fact $ct$, $t\in C$, has trace zero and square $\det t$. Such a matrix is elliptic precisely for $\epsilon(t)=-1$. The finite cuspidal character vanishes on split regular elements, and on this elliptic subset its value is the same nonzero $-2\theta(z)$: its two roots are $z,-z$, and the choices of $z$ differ by scalars. Taking the two Cartan-weighted averages gives opposite signs.

The one-dimensional $C$-fixed line allows us to freeze the entire outside vector of $g$, and write $w(v)=g_v(x)$ on $V$, with $w(v_1)\ne0$. Use a finite-group invariant unitary inner product. The antilinear reflected family $J(v)=g_v^\sharp$ intertwines through $c$ and has value $\overline{w(v)}$; $J(cv)$ therefore realizes the ordinary contragredient family and evaluates to $\overline{w(cv)}$. A rank-one projector onto a unit vector $v$ in $V\otimes V^\vee$ has product evaluation $w(v)\overline{w(cv)}$. The $N$-invariant traceless tensor $X=P_1-P_\epsilon$, using the two orthogonal line projectors, has value
$$
 \sigma\bigl(|w(v_1)|^2+|w(v_\epsilon)|^2\bigr)\ne0
$$
where $\sigma$ is the first line's sign. Its tracelessness kills the unique trivial constituent of $\operatorname{End}V$. The finite Steinberg has no $C$-invariants: $1\oplus\mathrm{St}$ is the permutation representation on $\mathbf P^1(\mathbf F_p)$, on which $C$ is transitive. An exponent-zero or exponent-one weight-two representation with trivial central character has only $1,\mathrm{St}$ as possible finite principal-level types (unramified principal series or unramified twist of Steinberg). Thus the product image of $X$ has no such contribution. Its nonzero evaluation selects an exact-exponent-two $N$-invariant $f$-differential nonzero at $x$. At least one of the individual products in $X$ has nonzero Petersson pairing with the selected projection.

## Exact odd conductor for two distinct conjugates, at either residue class of $p$

Choose $g$ in the first construction over $\overline{\mathbf Q}$ by the algebraic Fourier expansion principle and the algebraic Hecke and deck projections. Take an algebraic Hodge frame for Galois conjugation. The finite Gaussian character values belong to $F=\mathbf Q(\mu_{2^A(p^2-1)})$ for fixed $A$: the Gaussian ring has class number one, the dyadic modulus is fixed and the $p$-part is tame. Enlarge $A$ for the bounded dyadic central-character values. The intersection of $F$ with the field $L$ of the original full marking has bounded degree, as in the [Gaussian conjugacy calculation](R2119-large-angular-order-and-nonzero-primitive-gaussian-weight-one-values-at-every-original-cartan-graph.md). Indeed the original bounded dyadic attachment enlarges $\mathbf Q(E[p])$ by bounded degree. In the latter field the image contains an outside reflection $c$. For $t$ in its Cartan subgroup, $[c,t]=t^{p-1}$. This power map has kernel contained in $\mathbf F_p^\times$, so the abelianization of the image has order at most $2(p-1)$. The determinant already accounts for the degree $p-1$ field $\mathbf Q(\mu_p)$, disjoint from $F$. This proves the bound. Requiring the fixed dyadic central character and the fixed bounded auxiliary coefficients to be preserved costs only a bounded further index.

The automorphisms fixing this data and $x$ act on the angular roots through a subgroup of bounded index in $(\mathbf Z/m)^\times$. They preserve the nonzero value in an algebraic frame, the actual Cartan invariance, and the rational normalizer sign. This uses the arithmetic deck action on the union of all determinant components. They send the Gaussian system to its coefficient conjugate; exchanging the two embeddings of $k$ only interchanges the two possible labels. The global Dirichlet central character has fixed dyadic conductor, since its $p$-part is unramified. Thus it remains the same. If $g'$ is the conjugate form and $a$ is the automorphism on order-$m$ roots, the unordered pair of angular orders of the two quotient characters is
$$
 m/(m,a-1),\qquad m/(m,a+1).
$$
The count of residues giving either order at most $m^{1-\delta}$ is at most $2\sum_{d\mid m,\,d\le m^{1-\delta}}\varphi(d)\le 2m^{1-\delta}\tau(m)$. The permitted subgroup has size $\gg\varphi(m)$, so a permissible $a$ outside this set exists. In particular $a\ne\pm1\bmod m$.

The product $g(g')^\sharp$ is nonzero at $x$, $N$-invariant, and of trivial central character. At $p$ its finite types belong to $V\otimes(V')^\vee$ with $V,V'$ irreducible and inequivalent. At an inert prime this follows from the regular cuspidal parameter up to Frobenius. At a split prime the finite principal series has reciprocal inducing characters on units. They are distinct since their ratio is the nontrivial angular character. An isomorphism of the two finite principal series would identify the inducing characters up to interchange, contrary to $a\ne\pm1\bmod m$. There is no trivial finite type by Schur's lemma and no $N$-fixed Steinberg vector by the previous transitivity argument. Consequently the weight-two spectral projection nonzero at $x$ has exact odd conductor $p^2$.

## From the period to central values

In both constructions the nonzero Petersson pairing is, up to a nonzero normalization, a split-quaternion diagonal period for $\pi,\pi'^\vee,\pi_f^\vee$, where $\pi'=\pi$ in the dual-pair construction. All forms and the Petersson projection are taken on the full adelic quotient, including all determinant components. A sum of products having nonzero pairing gives at least one nonzero trilinear period by multilinearity. At infinity the holomorphic weight-one vectors multiply to weight two and pair with the antiholomorphic contragredient weight-two vector. The weight-one limits here are globally cuspidal. The central characters multiply to one. The main theorem of Harris–Kudla, *On a conjecture of Jacquet*, therefore gives nonvanishing of the central triple product from this nonzero period. This direction for arbitrary cuspidal representations avoids a separate explicit Ichino local integral at the weight-one limit.

The system $f$ is self-dual. For the mutually dual Gaussian inputs the tensor product is
$$
 \mathrm{AI}(\nu)\otimes\mathrm{AI}(\nu^{-1})
   =1\oplus\chi_{-4}\oplus\mathrm{AI}(\nu/\nu^{c_k}).
$$
The factorization gives the first three asserted values. For distinct inputs the corresponding two summands are $\mathrm{AI}(\nu/\nu')$ and $\mathrm{AI}(\nu/(\nu')^{c_k})$; both are genuinely angular by construction. Rankin–Selberg formalism gives the asserted product of two central values. All factors are holomorphic at the center.

## What the discriminant-place descent would have to add

In the same-input exact-$p^2$ conclusion, $f$ must be ramified at two. If it were spherical there, its quadratic-twist sign would satisfy
$$
 w(f\otimes\chi_{-4})=\chi_{-4}(-p^2)w(f)=-w(f).
$$
The same obstruction holds for the character of any imaginary quadratic $K$ of discriminant coprime to $p$ when $f$ has level $p^2$, irrespective of the normalizer sign at $p$. Forcing a nonzero reflected pair on a spherical discriminant-place quotient would give a contradiction, but the present argument preserves the bounded dyadic marking. Averaging a product at a marked point over a compact deck group pairs values with their reflected values. In the ordinary contragredient identification the Hermitian form has the reflection inserted. Its positive and negative eigenspaces can cancel, as in the explicit formula $w(v)\overline{w(cv)}$ above. Mere nonvanishing at a single marking does not establish spherical nonvanishing.

The Gaussian field in this construction comes from the rational norm class of $X^2+Y^2$ on the binary theta lattice of the graph polarisation. Changing the period basis or the original Cartan graph preserves that rational discriminant square class. To implement the same-input argument for the actual varying Cartan field $K$, one needs a different polarisation or attachment supplying that norm form and a new nonvanishing argument at every prime of $D_K$. The two-conjugate construction circumvents the trivial-plus-quadratic factor and yields a different nonvanishing statement; it does not remove a discriminant place by itself.

## References

- M. Harris and S. S. Kudla, [*On a conjecture of Jacquet*](https://arxiv.org/abs/math/0111238), main theorem.
- A. Ichino, [*Trilinear forms and the central values of triple product $L$-functions*](https://doi.org/10.1215/00127094-2008-052), Duke Math. J. 145 (2008), 281–307.
- [Original graph polarisations](R2119-all-principal-polarisations-on-the-original-cartan-graph-quotient-and-its-rational-forms.md), [theta-null marking](R2119-cubic-cross-ratios-and-forced-reduction-divisors-for-the-original-cartan-polarisations.md), [angular support](R2119-large-angular-order-and-nonzero-primitive-gaussian-weight-one-values-at-every-original-cartan-graph.md), and [primitive odd conductor](R2119-exact-odd-conductor-and-a-quadratic-logarithmic-count-of-original-marked-gaussian-weight-one-values.md).
