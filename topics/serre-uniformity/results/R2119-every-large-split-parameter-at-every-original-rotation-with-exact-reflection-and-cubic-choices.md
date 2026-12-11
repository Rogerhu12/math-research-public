# Every large principal-series parameter at every original rotation, with exact reflection and cubic choices

**Proved.** Use the notation and markings of [the full ternary theorem](R2119-almost-linearly-many-non-cm-types-at-every-prescribed-rotation-on-the-original-ternary-marking.md). Let $B=U\rtimes S$ be a Borel in $G$, with $S$ the split torus of order $p-1$. Prescribe a character $\alpha$ of $S$ of order $r$, a rotation character $\nu$ of order $m$, and any of the specified ternary labels (either nontrivial cubic character or either sign of a given transposition). Write
$$
                     h(v)=v/2^{\omega(v)}.
$$
If $h(r)h(m)>C$ for an absolute constant $C$, the actual joint point has a nonzero projection on **the particular finite type**
$$
                \pi_\alpha=\operatorname{Ind}_B^G\alpha
                              \qquad (r>2).
$$
This occurs at some coefficient embedding of a weight-two form of trivial character and exact level $9\cdot4^e p^2$, and survives $T_5$. One can require the form to be non-CM except possibly when $r=4$. Here $e=0,1$ allows also the nontrivial binary sign as before. For $r=1,2$ the assertion holds with the Steinberg constituent of the indicated induction. The levels in these two cases are $9\cdot4^e p$ and $9\cdot4^e p^2$, respectively.

For $r>2$ one can replace the rotation label by any one-dimensional character $\rho$ of the actual $N$, provided $h(r)>C$ and
$$
                    \rho(w)=\alpha(-1),
                 \qquad \{1,w\}=B\cap N.                         \tag{1}
$$
The condition is necessary. In particular the entire regular principal series with sufficiently large parameter order and with $\alpha(-1)=1$ contributes at the original invariant $N$-label, one hit for each chosen ternary label. There is no unspecified subset of orders and no averaging over the inducing parameters.

## Proof

Write $a_v(C_0)$ for the short group-ring element in §3 of the full ternary theorem selecting order $v$ on a cyclic group $C_0$. Use the polynomial
$$
                 A_0=\left(\sum_{u\in U}u\right)
                         a_r(S)a_m(T).
$$
The multiplication map $U\times S\times T\to G$ is bijective, since $T$ acts simply transitively on the $p+1$ points of the projective line. Thus two independent character selectors can be used on opposite sides of this product, despite noncommutation in $G$. For the $N$ version replace $a_m(T)$ by $\sum_{g\in N}\rho(g)g$.

Include $2-z-z^{-1}$, the desired binary factor if used, and for a transposition sign include $1+\epsilon s$ at three as in the cited proof. In the cubic version at most one of $r,m$ is divisible by three. If $3\mid m$ include on the right the correlating sum of order three from that proof. If $3\mid r$ insert after $a_r(S)$ and before the rotation or $N$ selector the factor
$$
                   \sum_{j=0}^2 (d^{r/3}z^\beta)^j,
                     \qquad \alpha(d^{r/3})\xi(z)^\beta=1
$$
where $d$ generates $S$ and $\beta=\pm1$. These are all the correlations needed: $\gcd(r,m)\mid2$, so the unit groups of the two orders admit all pairs of exponents simultaneously by the Chinese remainder theorem. The labels in this expansion constitute exactly one orbit under rational coefficient conjugation, including the cubic choice when present.

Call the product $A_1$. It is nonzero as a formal element. Indeed in the rotation case use the bijection above to regard the coefficients as a function on a product and take the Fourier transform in $S,T$ and the cubic subgroup (or project to the standard transposition line). The requested coefficient is nonzero. In the $N$ case each $g\in G$ has two factorizations in $B N$. For any of the split characters $\alpha'$ occurring, the left Borel projector with character $\alpha'$ multiplied by the signed sum on $N$ has equal contributions from the two factorizations under (1). This follows since the diagonal ratio of $w$ is $-1$ and $\alpha'(-1)=\alpha(-1)$. They cancel in the opposite case; equivalently, restriction of $\operatorname{Ind}_B^G\alpha$ to $N$ is $\operatorname{Ind}_{\langle w\rangle}^N(\alpha|_{\langle w\rangle})$ by transitivity. This proves both the nonzero assertion and necessity.

Finally
$$
           \|A_1\|_1\ll p^3/(h(r)h(m))
$$
with $h(m)$ taken to be one for $N$. Inequality (3) of the full ternary theorem thus proves that $T_5 A_1[x]$ is nonzero after rationalization. Expand the factors into character idempotents, maintaining their order. At least one product has nonzero image. The orbit assertion gives this for the prescribed product, by conjugating coefficients. Its left Borel idempotent can only see irreducible constituents of $\operatorname{Ind}_B^G\alpha$ by Frobenius reciprocity. Its right factors act directly on the original point. Inserting the commuting central projector for this induction between the Borel selector and the original rotation selector therefore proves the required hit. For $r\le2$ the one-dimensional constituent is impossible since a character of $G$ restricts to one of order at most two on $T$, whereas $m>2$ here. This leaves precisely the stated Steinberg constituent.

For the exact level assertions use the same local type description as in the full ternary theorem. For $r=1$ the possible old contribution is from level $9$ or $36$; for $r=2$ apply first the quadratic twist of discriminant $p^*=(-1/p)p$ to obtain the same alternatives. Indeed the finite Steinberg type can also occur in the old vectors of an unramified principal series, and the quadratic determinant twist interchanges the two Steinberg types. The space at level $9$ is zero and the space at level $36$ is one-dimensional with CM by $\mathbf Q(\sqrt{-3})$ (by the genus formula and the CM curve $y^2=x^3+1$ of conductor $36$). The old part and its quadratic twist are both killed by $T_5$. The remaining Steinberg and ramified twist of Steinberg give the stated levels and cannot have CM. For regular principal series, §5 of the full ternary theorem excludes CM except for inertia of order dividing four at $p$, hence except for $r=4$.

Since $h(v)\to\infty$, the missed pairs of orders lie in an absolute finite set. Even with $m=1$ the result gives an individual prescription of every sufficiently large regular split parameter. What is forced is existence of a Hecke constituent in each such type, without any prescription of the eigenvalues away from the marking levels.
