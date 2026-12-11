# Exactly one relation on each higher sphere of multiplicative projections

Use the setup of [maximal fixed-distance rank](R2119-maximal-fixed-distance-rank-for-arbitrary-exceptional-pairs-and-failure-of-joint-saturation.md) for any actual exceptional pair. For a vertex $v$ of the $p$-isogeny tree let $\beta_v$ be the map on the auxiliary sibling spaces given by the multiplicative projection of the Kummer classes of any marking at $v$. Equivalently use the modular-unit ratios $u_r(C)/u_r(C')$ on the endpoints of the initial auxiliary paths. Write these classes modulo $p$-th powers additively. Use $\beta_0$ at the root, $\beta_{1,x}$ on first lines, and $H_j=H_{j,N}$.

**Theorem.** For each $W_l/p$ with $l_0\le l\le N$, in $H^1(H_{M+1},\mu_p)$ the maps at distance one are independent. At each distance $2\le m\le M$ the entire relation space on multiplicities is the line
$$
                           \sum_{|v|=m}\beta_v=0 .                            \tag{1}
$$
In particular the respective multiplicities are $n$ and $n p^{m-1}-1$. In the latter case $\beta_0$ is independent of that sphere. All assertions hold simultaneously for the specified auxiliary summands.

Here and below all sphere relations use the same transported sibling data. Summing the elementary isogeny-square identity over the $p+1$ lines, as in §3 of [the good-twist calculation](R2119-exact-rank-and-saturation-for-all-exceptional-prime-vertices-at-a-fixed-distance.md), gives
$$
                  \sum_{w\sim v}\beta_w=(p+1)\beta_v=\beta_v .               \tag{2}
$$
Thus $\sum_x\beta_{1,x}=\beta_0$, and over the descendants of a fixed $x$ at any distance $m\ge2$ the sum is
$$
                 \gamma_x=\beta_{1,x}-\beta_0 .
$$
Indeed at distance two one removes the reverse edge, and at further steps the subtracted previous terms each have multiplicity $p$. This gives (1). Restriction among the $H_j$ is injective on $H^1(-,\mu_p)$ because the upper field has no $\mu_p$, by the local indices in [rooted independence](R2119-independent-rooted-derivatives-over-every-projective-level-without-a-good-twist-assumption.md), §1. We can therefore test any global relation at the first field of definition of its terms.

## 1. The first sphere and the root

Use $K_0,K,L,t$ and the formal coordinates of §§1–2 of rooted independence. Use the paths $w_b$ there, chosen so the last ratio has nonzero logarithmic derivative in the marked Hasse parameter at the common special endpoint. At the root the marked Hasse parameter $x$ has $v_p(x)\ge1$. First, $\beta_0$ is nonzero. In fact if $x'$ corresponds to the path indexed by $b$, the comparison of degree-$p$ coefficients in the isomorphism of formal groups gives
$$
             t_0 x+t_1 p^p=p t_1+x't_0^p,
                   \qquad \overline{(x'-x)/p}=-b .
$$
Here one uses a Teichmüller eigen-coordinate, $t_0$ reduces to one, $t_1$ to $b$, and $x$ denotes the degree-$p$ coefficient of multiplication. This is the calculation of §3 of the good-twist calculation, which needs only $v_p(x)\ge1$ for the displayed residue. Consequently ratios of the sibling values for two paths give depth exactly $n$ over $K$ for distinct $b$. That is prime to $p$ and below the multiplicative threshold $pn/(p-1)$. On the other hand the individual root units are constant modulo $p$ in $\mathcal O_L$ since the marked source and targets are constant there.

Now view the first quotient unit as a function of the point generating the kernel, in
$$
               k[Z]/(Z^{p^2-1})
$$
on the fixed special endpoint, where $k$ is the enlarged residue field. Here are details justifying this evaluation even at a nonreduced torsion point. Lift the endpoint and its prime-to-$p$ markings over the unramified Witt ring. In the finite free primitive point algebra $W(k)[[Z]]/([p](Z)/Z)$, the zero point and the $p-1$ nonzero multiples of the universal point define a finite flat subgroup. In a formal coordinate its equation is the product of the corresponding linear factors, monic of degree $p$ and distinguished. The subgroup identities hold on the generic fiber and extend by flatness. The elliptic quotient with its prime-to-$p$ markings therefore exists over this algebra. Reduction modulo $p$ gives exactly the indicated ring by height two. Its value under specialization agrees with the reduction of the actual quotient: the marked source is constant modulo $p$, and the subgroup divisor defined by the same multiples commutes with base change.

Thus a single unit $F(Z)$ on this ring gives $\beta_{1,x}$ by evaluation at $Z_x+bZ_x^p$, with $Z_x=a_x t+O(t^2)$ as in rooted independence. It is invariant by $\mathbf F_p^\times$, so
$$
                 d\log F(Z)=\sum_{j\ge1}c_j Z^{j(p-1)-1}dZ .
$$
Here $c_1\ne0$. Indeed the quotient Hasse parameter has valuation exactly $1/n$ by §1 of [the first cyclic derivative](R2119-actual-cyclic-derivatives-with-maximal-additive-conductor-at-every-auxiliary-depth.md), and its leading term is detected by the chosen last pair. This gives a first nonconstant term of order $p-1$ in $t$ and hence also in $Z$.

If $\sum_x d_x\beta_{1,x}$ is a multiple of $\beta_0$, take these logarithmic differentials for every $w_b$. At $t^{j(p-1)-1}dt$, $1\le j\le p-1$, the coefficient has degree at most $j-1$ in $b$, with top term
$$
              b^{j-1}{p-2\choose j-1}c_1
                               \sum_x d_x a_x^{j(p-1)} .
$$
This follows from $d(Z_x+bZ_x^p)=dZ_x$ and the increase by $p-1$ for each $b$. These coefficients are all within the available precision. As all $b\in\mathbf F_{p^2}$ occur, the indicated moments vanish. The moment with $j=p$ is the $p$-th power of that with $j=1$. The $a_x^{p-1}$ are a common multiple of the $n$-th roots of unity. Hence the $d_x$ are constant by Fourier inversion. Since $\sum\beta_{1,x}=\beta_0\ne0$, this proves independence and also proves that the $\gamma_x$ have only their constant relation and span a space disjoint from $\beta_0$.

## 2. Reducing any extra relation to distance two

Choose $\tau$ and its elliptic leading matrix as in §1 of maximal fixed-distance rank. Write $T=\tau-1$, $s=p^{m-1}$, and choose one vertex over each $x$ on sphere $m\ge2$ with value $\beta_{m,x}$. Its $\tau$ orbit has size $s$. The source permutation space on this sphere is $n$ copies of $\mathbf F_p[T]/T^s$. Its $T$-kernel maps to the $\gamma_x$ by $T^{s-1}$, i.e. the sum over each orbit. Thus the only relation in the $T$-kernel is (1). Also any invariant image proportional to $\beta_0$ must come from the next possible term or the $T$-kernel. More precisely, allow a further fixed source basis element mapping to $\beta_0$. The kernel on invariants is still only (1) by §1. Any larger kernel would contain an element mapping under $T$ to (1), by nilpotence. Hence it suffices to rule out
$$
                     T^{s-2}\sum_x\beta_{m,x}
                              \in\langle \beta_0,\gamma_x:x\rangle .         \tag{3}
$$
The same argument applies to maps on the simple sibling module, since the auxiliary group is independent and its endomorphism field on this module is $\mathbf F_p$.

Take ancestors consistent with the chosen vertices. For $m>2$ summing over the subgroup of the cycle generated by $\tau^p$ on each orbit gives
$$
                T^{s-p}\beta_{m,x}=\beta_{2,x}-\beta_{1,x},
$$
by (2) with the initial edge at distance two fixed. Applying $T^{p-2}$ kills the second term. Thus (3) reduces to $m=2$, where the left side is $\theta=T^{p-2}\sum_x\beta_{2,x}$.

For $g$ in the first principal Galois subgroup with leading matrix $A_g$, put $\ell_x(g)=\det(P_x,A_gP_x)$ in the fixed pairing basis. On the $p$ children of $x$ it acts as $\tau^{\ell_x(g)/\ell_x(\tau)}$. Applying $g-1$ to (3) gives
$$
                        \sum_x \frac{\ell_x(g)}{\ell_x(\tau)}
                                                \gamma_x=0 .
$$
These ratios must all agree. Since a matrix fixing every line is scalar, this is impossible for every $g$ unless the first principal image modulo $p^2$ has dimension one.

## 3. The remaining cyclic extension

In this case $H_2/H_1$ is cyclic of degree $p$. Locally, enlarge the unramified base as above. The field $K_2=K(\mathbf P E[p^2])$ is cyclic of degree $p$ over $K$ with break $n$ by §1 of the first cyclic derivative, since even one first neighbor realizes that degree. The local group is the whole cyclic group, so $\tau$ acts locally as a generator. We will show that for some sibling test $\theta$ has exact multiplicative depth
$$
                                  p^2-1\quad\text{over }K_2 .                \tag{4}
$$
Every unit class from $K$ has a representative of depth at least $p^2+p-1$ there. Indeed the largest possible Kummer break for a unit over $K(\mu_p)$ is $n d_0+1$ with $d_0=(p-1)/2$ by the multiplicative break calculation of [the maximal-break theorem](R2119-a-maximal-break-additive-character-from-a-wild-cyclic-derivative.md), §1. Restriction over $K_2(\mu_p)$ has break at most $n d_0+p$ by the same Herbrand rule. The corresponding lower bound on unit depth over $K_2$ is
$$
             \frac{p^2 n}{p-1}-\frac{n d_0+p}{d_0}=p^2+p-1 .
$$
Here one removes Teichmüller factors and successive leading terms of $p$-divisible order below the threshold by $p$-th powers. At an order prime to $p$ the break formula is exact, and above the threshold the logarithm gives divisibility. The threshold is nonintegral for these fields. This proves the bound, including for the trivial restriction.

To prove (4), choose the same initial auxiliary paths as in §1. Let $u$ be the product of the actual unit representatives of $\beta_{2,x}$ for the selected vertices and this sibling input. Use integer normalization $v_2$ on $K_2$ in this paragraph, so $v_2(p)=pn$. We first show, removing a Teichmüller constant, that
$$
                                  v_2(u-1)\ge n .                           \tag{5}
$$
For each chosen second edge the outward degree-$p$ map has derivative of absolute valuation $1/(pn)$ and its dual has valuation $1-1/(pn)$. This follows by the first-quotient Hasse order $1/n$ and the Newton polygon for the transverse kernel, as in §1 of the first cyclic derivative. It also holds after the prime-to-$p$ path. Modulo order $pn-1$ the dual thus has zero differential on the entire elliptic curve in characteristic $p$. It factors through relative Frobenius and the remaining map is an isomorphism. Indeed on smooth curves the kernel of the relative differential on functions is the image of relative Frobenius, checked in étale coordinates even over this truncated base. The factor has degree one on fibers and is an isomorphism. The line data are carried to the previous ones since the isogeny followed by its dual acts by $p$ on $r$-torsion. Thus the $p$-th power of each unit agrees with the corresponding first unit modulo that order. By (2) before reduction of exponents, their product at distance one is the $(p+1)$-st power of the root unit, constant modulo $p$. Hence the $p$-th power of $u$ is constant through orders below $pn-1$. This proves (5) by the binomial expansion.

## 4. Exact order in the product

Take a uniformizer $v$ of $K_2$ and work with the marked Hasse coordinate on the final deformation disc normalized as in §2 of the good-twist calculation. With the reference auxiliary path write the second quotient coordinates as $x_{2,x}=a_{2,x}v+\cdots$. They have order one by the derivative calculation for the second quotient. Their $p$-th powers agree with the first quotient coordinates up to a common change of parameter with unit linear term at the special point, modulo order $pn-1$, by the Frobenius factorization above. The special identifications can be fixed coherently: the two successive special quotient maps are relative Frobenius maps, and the special dual in the comparison is Verschiebung, common to all $x$. Markings auxiliary to the deformation coordinates may be transported by these maps and then fixed. Thus the $p$-th powers of the leading coefficients are proportional to the first leading coefficients measured in $v^p$.

The first coefficients in turn are proportional to $a_x^{p-1}$ in §1: the detected first quotient ratio has exactly that dependence by evaluation of $F$, and its derivative in the quotient Hasse parameter is a common unit. In particular
$$
                          \sum_x a_{2,x}^{\,n}\ne0 ,
$$
since all the summands are equal nonzero elements and $n=p+1$. The choice among the $p$ children of each $x$ does not affect this calculation.

Vary the auxiliary paths by $b$. The relative special formal maps at the second quotients are the twice Frobenius-transformed maps at the root, since the prime-to-$p$ isogeny squares commute. Their parameter again ranges over all $\mathbf F_{p^2}$, with the same value for each $x$. Choose the special coordinate there by this transport. Write $c=b^p$. By the degree-$p$ and degree-$p^2$ comparison of §2 of the good-twist calculation, the Hasse coordinate changes modulo $v^{p+2}$ by
$$
                  X\longmapsto\frac{X}{1-cX}-2c^p X^{p+1}.
$$
That comparison uses only order one in $v$, the prescribed relative formal map and validity of the characteristic-$p$ truncation, all true here. Therefore the coefficient of $v^p dv$ in $d\log u$ is a polynomial of degree at most $p$ in $c$ with top coefficient
$$
                         -f(0)\sum_x a_{2,x}^{\,n}\ne0 ,
$$
where $f(X)dX$ is the last ratio differential at the second special endpoint. The chosen pair still has $f(0)\ne0$ by Frobenius transport. The top term comes from differentiating the degree-$p+1$ term of the displayed substitution, with every nonconstant term of $f$ giving lower degree in $c$. For some path the coefficient is nonzero. Together with (5) this gives exact order $n$ in $u-1$ after removal of the constant.

Finally $T$ acting multiplicatively increases an order prime to $p$ by exactly $n$, by the break. The $p-2$ applications in $\theta$ have input orders $n,2n,\ldots,(p-2)n$, all prime to $p$. The final order $(p-1)n=p^2-1$ is prime to $p$ and below the multiplicative threshold, so cannot be removed by $p$-th powers. This proves (4), contradicting (3) in the last case. Independence across all the sibling spaces follows by their pairwise inequivalent absolute irreducibility.

An additional consequence in the one-dimensional congruence case is that $\theta$ descends to $H^1(H_1,\mu_p)$ and its descent cannot be represented by a unit at every place over $p$ for the sibling test in §4. Indeed $T\theta=\sum_x\gamma_x=0$ and inflation-restriction gives unique descent since $\mu_p(H_2)=1$. A unit representative at the tested place would contradict (4). Changing the selected lifts changes $\theta$ by a combination of the $\gamma_x$, which does not change this obstruction.
