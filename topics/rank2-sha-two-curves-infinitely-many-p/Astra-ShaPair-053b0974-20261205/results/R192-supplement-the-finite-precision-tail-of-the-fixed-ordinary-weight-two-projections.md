# Computing the two fixed weight-two projections at every finite precision

We use the full split study ray, the two columns $i=A,B$, the primitive Gaussian tangent $D$, the single dominant $f=f_0^*$, and its chosen fixed tame translate $\breve f$ of R192. Put $\mathcal C_i=L_0e_{\rm ord}(\breve h_iD)$. This is the normalized ordinary projection used there. The comparison between its *order* and that of the original marked Mellin germ is the comparison of R192. No valuation of its marked comparison constant is used here. At $p$ fix the specified embedding of $K=\mathbf Q(i)$, write $\epsilon$ for the nebentype of $f$, write $\alpha,\beta$ for its unit and nonunit roots, and let $U=U_p$, $V=V_p$ in Fourier normalization. We give a finite formula for $\mathcal C_i\bmod p^a$ for every $a\ge1$, away from a fixed finite set of primes of the ray.

Fix once and for all a principal tame refinement for the three actual tensors. Use one Tate cusp on each geometric determinant component, indexed by $c$; all comparisons at $p$ use the ordinary multiplicative level there. The full split ray may absorb the finitely many fields and denominators of these data. Use the cusp-width normalized indices $a_{c,j}$. There are fixed algebraic coefficients $\ell_{c,j}$, for $j\le B_0$ independent of $p,a$, for which
$$
 \boxed{\quad
 \mathcal C_i \equiv
 \alpha^{-M}\sum_{c}\sum_{j=1}^{B_0}\ell_{c,j}\,a_{c,j}
 \left(
 \frac{(U-\beta)(U^2-\epsilon(p))}
      {(\alpha-\beta)(\alpha^2-\epsilon(p))}
 U^M(\breve h_i D)\right)\pmod {p^a},\qquad M=2a+1 .
 \quad}                                                          \tag{1}
$$
The same coefficients apply to both columns since their dominant vector is identical. If one keeps their two equal tame translates in different charts, use the corresponding transported coefficients. Every Fourier coefficient in (1) is a finite sum of the original logarithmic terms of R192, divided by $2\log_p(1+p)$. The number of indices required from the actual inputs $\breve h_i D$ is bounded independently of $p,a$, and the greatest index is at most $B_0p^{2a+4}$. More precisely the indices in each chart are $jp^{2a+1+b}$, with $1\le j\le B_0,\ 0\le b\le3$. The number of terms inside a coefficient, and the arguments of its logarithms, are allowed to grow.

## Classical approximations of fixed weight

In the given $p$-adic embedding put $k=a+1$. On $(\mathbf Z/p^k)^\times$ define
$$
 W_a(y)=\text{the representative in } [0,p^a-1]\text{ of }
            {\log_p(y)\over2\log_p(1+p)}\pmod {p^a}.
$$
A change by $1+p^k$ changes the quotient by $p^a\mathbf Z_p$. At a nonunit axis assign weight zero. The value on $\bar z/z$ is independent of a Gaussian associate of $z$, since the character of the Teichmüller subgroup is trivial. In particular the selected integer representative is unchanged by multiplication by $-1$. Form the genuine theta series
$$
 D_{[a]}(q)=\sum_{(\mathfrak a,p\,{\rm cond}(\eta))=1}
       \eta(\mathfrak a)W_a(\bar z_{\mathfrak a}/z_{\mathfrak a})
       q^{N\mathfrak a},\qquad (z_{\mathfrak a})=\mathfrak a.          \tag{2}
$$
The standard expansion here is at the ordinary distinguished Tate cusp. Its coefficients are integral and agree with $D$ modulo $p^a$.

To check classicality, take finite multiplicative Fourier inversion of $W_a$ over characteristic zero. All characters occurring are trivial on the Teichmüller subgroup, and hence on the ratios of Gaussian units. The factors $\tau(\bar z/z)$ are Hecke characters on $K$: the class number is one, their value on principal representatives is well defined, and their two local characters over $p$ are inverses. They restrict trivially to rational scalars. For each such character the Hecke theta series of $\eta\tau$ has weight one and $p$-part of its level at most $p^{2k}$, since its conductor divides $p^k\mathcal O_K$ at $p$. The old ratio $\eta^c/\eta$ is ramified over 137, so none of the twists is conjugation invariant and each theta series is cuspidal. A nontrivial $\tau$ is ramified at both study places; for $\tau=1$ delete both Euler axes using $G^{[p]}=(1-a_p(G)V+\epsilon_G(p)V^2)G$, of $p$-level at most $p^2$. This realizes (2) as a classical cusp form of weight one with trivial $p$-part of its nebentype and fixed tame vector. The factors $1/|(\mathbf Z/p^k)^\times|$ from this characteristic-zero proof of modularity are never used in a reduction argument.

Here are the precise coefficient comparisons needed for (1). On the tame adelic model choose determinant representatives with $p$-component the identity, and each cusp with the standard $p$-multiplicative Tate marking. The original component at the data of $G$ can equivalently be used on every component by its tame diamond: choose determinant representatives ${\rm diag}(u,1)$ with $u$ a tame integral unit. They represent all components after passing to a full principal tame level, and act through the original newvector stabilizer of $G$ and $D_{[a]}$ (their $p$-component is one). On each such chart their character is the same fixed tame scalar. The ordinary family comparing to $D$ has that same stabilizer action, by its cusp expansions and tame level. Thus coefficientwise congruence modulo $p^a$ holds on every selected component chart, not merely after summing the components. Equivalently in the theta description this changes only its finite prime-to-$p$ test. A fixed tame translate in the companion $\breve h_i$ gives fixed Fourier expansions in the same charts, with algebraic coefficients integral away from a fixed finite set: the coefficients of a classical tame form have bounded denominators at all its finitely many cusps and the operator has fixed algebraic normalization. No $p$-denominator from $\breve h_i$ occurs for large $p$. Consequently the required componentwise congruences hold for every coefficient of the products $F_{[a],i}=\breve h_iD_{[a]}$ and $F_i=\breve h_iD$. There is no assertion of integrality at other $p$-level cusps of $D_{[a]}$, where finite character Fourier transforms can have denominators. The proof only uses these ordinary distinguished charts, at which $U$ extracts $a_{c,jp}$. The tame correspondence fixes their labels because $p\equiv1$ modulo the chosen tame level; fixed denominators or cusp widths can be absorbed into that level.

## Lowering to tame level times $p$

For $e\ge2$ and a central character unramified at $p$, the ordinary-normalized Fourier operator $U$ sends classical forms of local group $K_0(p^e)$ to forms of local group $K_0(p^{e-1})$; it acts as the identity correspondence on the tame frame. For the elementary matrix check, take $b_v=\left(\begin{smallmatrix}1&v\\0&p\end{smallmatrix}\right)$. For $\left(\begin{smallmatrix}A&B\\C&D'\end{smallmatrix}\right)\in K_0(p^{e-1})$ with unit determinant, choose $v'\equiv(B+vD')/(A+vC)\bmod p$. The lower row of $b_v\left(\begin{smallmatrix}A&B\\C&D'\end{smallmatrix}\right)b_{v'}^{-1}$ is $(pC,D'-Cv')$, and its upper-right entry is integral. Thus this matrix is in $K_0(p^e)$ and $v\mapsto v'$ permutes the residue classes. The level-lowering claim follows from the coset sum. This calculation takes place entirely at $p$, so the full fine tame level and all of its components are preserved. It uses scalar-valued sections invariant under $K_0(p^e)$ at $p$, as supplied by (2) and the unramified local companion. After $M=2k-1$ applications the classical weight-two form $U^M F_{[a],i}$ is at the common tame level times $K_0(p)$.

Let $V_f$ denote the full $f$-isotypic space at the chosen tame level in the fixed central-character sector. At level times $K_0(p)$, the old part consists of the two degeneracies $H+VK$ of tame-level cusp forms. For $p>B_0$ this expression is unique: the first $B_0$ terms of $VK$ vanish in each selected chart, and the tame Sturm map is injective. On the $p$-new part $U^2=\epsilon(p)$ in weight two: a conductor-one local generic constituent with unramified central character is an unramified twist of Steinberg, whose new eigenvalue satisfies $a_p^2=\epsilon(p)p^{2-2}$. Work in the central-character sector of the input; equivalently take the fixed tame central projection first. The tame test vectors cause no extra eigenvalues. Define
$$
 R_p(U)={(U-\beta)(U^2-\epsilon(p))\over
                    (\alpha-\beta)(\alpha^2-\epsilon(p))}.
$$
It kills every $p$-new vector, kills the nonordinary stabilization on the $f$-old part, and is the identity on $s_p(V_f)$, where $s_pH=H-\beta VH$. It preserves the old isotypic spaces for all remaining cuspidal representations and need not kill them. Indeed $\alpha-\beta$ is a $p$-unit by ordinarity. On the specified full split ray $\epsilon(p)=1$ and $a_p(f)=\pi+\bar\pi$ in the chosen primary CM frame (the finite factors are all one). This integer is even and has absolute value $\le2\sqrt p$. If $\alpha^2-1$ vanished in the residue field, then $a_p(f)\equiv\pm1\bmod p$. For large $p$ this would give $a_p(f)=\pm1$, which is impossible. All displayed coefficients therefore act integrally in the selected charts, outside a fixed finite exceptional set.

## The exact normalization of the marked row

On $V_f$ take the fixed classical functional
$$
  L^{\rm tame}(H)={(\breve f,H)_N\over(f,f)_N}
$$
with the same ordering, embedding, component sum and tame Haar convention as R192. Darmon–Rotger, Lemma 2.19, equation (2.52), gives exactly
$$
 L_0(s_p H)
 = { (s_p\breve f,s_pH)_{N,p}\over(s_pf,s_pf)_{N,p}}
 =L^{\rm tame}(H).                                             \tag{3}
$$
The same equality on a fine adelic level follows by factoring the common local pairing: each vector on the $p$-line in numerator and denominator is the normalized $\alpha$-stabilization of the same unramified newvector there. This does not alter the tame translate or the sum over components. The ratio in (3) has no omitted study-prime factor. $L^{\rm tame}$ is algebraic (equivalently the fixed pairings in the old subspace are normalized matrix coefficients as in the proof of (2.52)). Extend $L^{\rm tame}$ by Petersson pairing with that same vector on the whole tame cuspidal space. It kills the systems outside $V_f$ by the orthogonality of different cuspidal representations, and is algebraic there too: the tame isotypic projector is defined over a fixed number field by semisimplicity and multiplicity one. Applying algebraic linear algebra to the finite, injective Sturm coefficient map on the entire tame space realizes the functional by fixed $\ell_{c,j}$, $j\le B_0$, whose denominators are again fixed. On $s_p(V_f)$ those same low coefficients compute $L_0$: for $p>B_0$ and $j\le B_0$, the $j$-th coefficient of $VH$ is zero in all the indicated cusps. Write $\ell$ for this finite coefficient row also when applied to an arbitrary input series. On an arbitrary old vector $H+VK$ it reads $L^{\rm tame}(H)$; hence for every other old system it is zero, also after any polynomial in $U$, since $U$ preserves that system. Thus on the whole classical level-$K_0(p)$ space $\ell R_p(U)U^b=\alpha^b\ell R_p(U)$ for every $b\ge0$. This proves the needed row identity without a tame Hecke projector whose coefficients would have to be tracked.

By ordinary classical control $e_{\rm ord}F_i$ is in the classical weight-two space at level $K_0(p)$. Hence $\mathcal C_i=\ell R_p(U)e_{\rm ord}F_i$. In the chosen charts all the operations up to this row commute with coefficientwise reduction modulo $p^a$. For fixed $p,a$, take integers $n$ with $n!\ge M$. The congruences above and the exact $\alpha$-line at level $K_0(p)$ give
$$
 \ell R_p(U)U^{n!}F_i
 \equiv \ell R_p(U)U^{n!}F_{[a],i}
 =\alpha^{n!-M}\ell R_p(U)U^M F_{[a],i}
 \equiv\alpha^{n!-M}\ell R_p(U)U^M F_i \pmod{p^a}.
$$
As $n$ goes to infinity the left converges by the ordinary projector, and $\alpha^{n!}$ tends to one because $\alpha$ is a unit in a finite extension of $\mathbf Q_p$. This proves (1). The displayed cubic in $U$ costs at most three further powers of $p$, giving at most four indices per chosen low coefficient. This proves the stated index bound. The procedure calculates a normalized ordinary row at finite precision. It does not identify the comparison scalar between that row and the original Mellin derivative modulo $p^a$.

## Prime-by-prime logarithm truncation

There is also an exact formal Fourier expansion
$$
 2\log_p(1+p)D
 =\sum_{\mathfrak l\nmid p\,{\rm cond}\eta}
    \log_p(\bar\lambda/\lambda)
    \sum_{b\ge1}\eta(\mathfrak l)^b V_{(N\mathfrak l)^b}G^{[p]},
     \qquad(\lambda)=\mathfrak l .                              \tag{4}
$$
For each index this is a finite identity: any ideal of that norm appears once for each $1\le b\le v_{\mathfrak l}(\mathfrak a)$, which recovers its full logarithm. The terms at inert and ramified dyadic primes have zero logarithm. Every *finite* collection of the terms in (4), with both $\mathfrak l,b$ finite, consists of tame old translates in the same representation of $G$, with its original $p$-depletion. For both $i=A,B$ the full trilinear central value of $f,G,h_i$ vanishes, by the actual untwisted rank-two factor of R192. Ichino therefore annihilates each such vector in the global trilinear with the actual $h_i,f$, on the common enlarged level with the ordinary $p$-test. Equivalently use the normalized Haar trace back to the original tame vector. This is an individual zero before any logarithms are summed. The varying tame levels of (4) do not justify termwise application of the original fixed-tame-level ordinary functional to the unbounded sum. The congruence in (1) instead uses genuine $p$-level theta approximants at the *fixed* tame level. Neither the primewise formal expansion nor the finite-precision calculation proves a finite characteristic-zero expression in logarithms, or horizontal nonvanishing.

Sources. R192, the original fixed weight-two projection. [Darmon–Rotger, Lemma 2.19, (2.52)](https://www.numdam.org/item/10.24033/asens.2227.pdf). The modularity/level here are the standard Hecke theta construction for a finite-order character of an imaginary quadratic field and the weight-two squarefree newform relation.
