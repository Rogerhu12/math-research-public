# Integrality from all split-pair types on the ramified binary cubic branch

**Theorem (proved).** Let $E/\mathbf Q$ be an actual non-CM nonsplit normalizer point at $p>37$ with $3\mid p+1$, and let its Cartan field $K$ be inert at two. Assume $\mathbf Q(E[2])$ has group $S_3$ and quadratic field $K$. Over $K$ take either binary cubic character $\beta$ and either cubic rotation character $\psi$ of the $p$-lines. Suppose
$$
        \theta=\beta\psi \quad\text{ramifies at }p
                            \quad\text{and is unramified at two}.
$$
Write its primitive ring conductor as $pc$ and put $M=|\operatorname{disc}K|c^2$. This conductor description follows from [R66 §3](R66-cubic-conductor-nonvanishing-and-tate-primes.md), applied to the product (at $p$ its ramification is tame). If $N$ of [the ramified period theorem](R2119-many-nonzero-periods-in-every-regular-principal-series-at-the-ramified-prime.md) is at least three, then
$$
                                    j(E)\in\mathbf Z.                 \tag{1}
$$
In particular this applies for $M\le c_0p/\log^2p$ with $c_0$ sufficiently small and absolute. No integrality or restriction on pole depth is assumed.

## 1. Actual integral divisors

Use $X=X_0(2p^2)$, viewing a point as one binary line $A$ and an **ordered** pair of distinct $p$-lines $C,C'$ on a middle elliptic curve. The degree-$p^2$ isogeny is $E/C\to E\to E/C'$ with first arrow dual to the quotient. The binary line on the source is the image of $A$. The composite kernel is cyclic since the lines differ. This is the usual split Cartan description and recovers the middle curve and the two lines by factoring the cyclic isogeny.

Let $T$ denote the projective nonsplit Cartan of the original marking. For each nonidentity $d\in T$ take
$$
           Z_d=\sum_{A,C}u_A v_C [(E,A,C,d C)] .
$$
Here $u_{\sigma A}=\beta(\sigma)u_A$, $v_{\sigma C}=\psi(\sigma)v_C$ for $\sigma\in G_K$, as in the [binary denominator theorem, §2](R2119-binary-and-rotation-cubic-cancellation-with-all-true-pole-multiplicities.md). All weights are formal cube roots of unity, and $T$ acts simply transitively on the $p$-lines. This enumerates every orbit of ordered distinct pairs. The action over $K$ on points alone transforms $Z_d$ by $\theta^{-1}$. Its two integral components are degree zero and defined over the $S_3$-field $L$ of $\theta$. For a newform $F$ of [the common-ramification theorem](R2119-rank-zero-with-common-ramification-in-the-actual-cubic-principal-series.md) with nonzero central value, **both components** have torsion image in $A_F$, by that theorem. The same is true after subtracting each limiting cusp, by Manin–Drinfeld, though these cusps need not be defined over $L$.

## 2. The first coefficient on the full marking

At any putative pole $\ell$, the Tate argument gives $\ell\equiv\pm1\bmod p$, $\ell>p+1$, and $p\mid-v_\ell(j)$. The projective inertia is trivial at $p$-level, hence $K$ is unramified at $\ell$. The binary sign is therefore unramified, which on the Tate curve forces the pole order even. Choose the common full marking parameter $t=q_E^{1/(2p)}$, of integral positive valuation, with any necessary finite extension for the markings.

We detail how to compare all the forms in a single physical coordinate. On the full (including all pairing components) marking curve, pull back the normalized differential of $F$ by all the maps of §1 before weighting. These are the finite translates of the vector fixed by a binary Borel and the diagonal split torus at $p$. They span the tensor
$$
                  \mathrm{St}_2\boxtimes V_\alpha,\qquad
                  V_\alpha=\operatorname{Ind}(\alpha,\alpha^{-1})
$$
for the two finite projective groups. Indeed the local Steinberg at two has binary principal-congruence invariants equal to the degree-zero permutation module on the three lines. At $p$, after transporting the new vector by the middle isogeny, the level is the inverse image of the split torus. The principal-congruence invariants are the finite induction by restriction to the maximal compact and reduction of the inducing characters. The split-torus invariant line has dimension one: the two coordinate axes give no invariants for $\alpha\ne1$, and the other projective points are a free orbit. Thus the indicated vector generates the tensor. These are the ordinary local newvector and split-pair conventions, also used in [the mixed full-level calculation, proof A](R2058-integrality-and-four-residual-families-on-the-original-mixed-six-division-plane.md). Equivalently take the finite permutation module on the markings and its map sending each basis vector to the corresponding pulled-back differential. Each displayed tensor occurs once by the just computed invariant dimensions.

All expansions are integral at $\ell$. For example the newform differential extends over the smooth model of $X$ there by integrality at infinity: any negative vertical order on this geometrically irreducible good fibre would contradict the $q$-expansion at infinity after removing that order. The prime-to-$\ell$ marking and quotient maps extend at the cusps, or one can use the Tate charts. The coefficient at index one of the pulled-back differential, in units of $dt/t$, defines a linear functional $\Lambda$ on the permutation module factoring through the displayed type. It is primitive: take $A=\langle q_E^{1/2}\rangle$, $C=\langle q_E^{1/p}\rangle$ and $C'=\mu_p$. The source of the cyclic isogeny has parameter $q_E^{1/p}$ and its $p^2$ kernel is multiplicative. Applying $W_2$ gives parameter $t$, binary line $\mu_2$, and multiplicative $p^2$ kernel. Since $F|W_2=\pm F$ the leading coefficient is a unit.

Here and below one may extend scalars to contain all character values. The order of the finite group $6p(p^2-1)$ is prime to $\ell$. Thus the central idempotent of the displayed type is integral, the type is still absolutely irreducible in the residue field and its multiplicity stays one. These also follow by the finite group matrix-unit orthogonality identities with the group order inverted. The functional modulo $\ell$ is nonzero on precisely that summand. Translation of the full coordinate by the upper unipotent groups at two and $p$ acts on the first coefficient by the nontrivial additive characters, determined by the fixed marking at this pole. On each local type the corresponding functional is unique up to scalar. On the binary module it is the difference on the two finite lines and is nonzero on the vector of weights $u_A$, since the difference of distinct cube roots has norm three.

## 3. Selection of the torus line and Fourier inversion

For each $\alpha^2\ne1$ choose a form supplied by the ramified period theorem. The weighted primitive from the appropriate limiting cusps vanishes by §1 and the local abelian logarithm on the quotient. Every index $n\ge2$ of the primitive divided by $t$ has valuation at least $(n-1)v_\ell(t)-v_\ell(n)>0$. It follows that the reduction of $\Lambda$ vanishes on **every** weighted vector of §1. In the ordered-pair permutation module those vectors on the $p$-side span the image of the cubic projector of $T$: each orbit is free and occurs once in the list indexed by $d$. Projection to $V_\alpha$ therefore spans its cubic line, also after reduction, since the permutation module surjects onto the type and $|T|=p+1$ is invertible. This avoids an assumption about nonvanishing of any preselected split-pair projection.

In an affine choice of basis send the distinguished direction to $1$ in $\mathbf F_{p^2}$, and write the finite directions as $r+\tau$, $\tau^2=u$ nonsquare. This uses a common affine change of coordinate, since the initial second basis vector has the form $a+b\tau$, $b\ne0$. It translates and rescales the additive character once for all $\alpha$. In the homogeneous model of the ramified period theorem the torus line has finite coordinates
$$
                         \alpha(r^2-u)\kappa(r+\tau)
$$
for a fixed cubic $\kappa$ trivial on rational scalars, with inverse convention fixed by the chosen weights. The nontrivial unipotent functional is the additive Fourier sum on the finite directions, since the unipotent translates these coordinates regularly and fixes infinity. The preceding paragraph gives, at the **same** prime and some fixed primitive $\zeta$ of order $p$,
$$
               \sum_r \alpha(r^2-u)\kappa(r+\tau)\zeta^r=0
                         \pmod{\mathfrak l}
                      \quad\text{for all }\alpha^2\ne1 .             \tag{2}
$$
The two inverse models of a principal series may both be used, since the statement is vanishing on its intrinsic cubic line. The additive character is determined by the same unipotent subgroup, independently of the choice of homogeneous model.

Put $B(s)=\sum_{r^2=u+s}\kappa(r+\tau)\zeta^r$ for $s\ne0$. Fourier inversion on $\mathbf F_p^\times$ in the residue field gives $B(s)=b_0+b_1(\frac{s}{p})$. For each sign of $s$ there is a choice with $u+s$ nonsquare: expanding the two quadratic indicators gives at least $(p-1)/4-2$ such choices by the quadratic sum for $s(s+u)$. Thus both constants vanish. But $B(-u)=\kappa(\tau)=1$ since $\tau^2$ is scalar. This contradiction proves (1). The argument transfers no characteristic-zero rank assertion directly to modular linear independence at $\ell$.
