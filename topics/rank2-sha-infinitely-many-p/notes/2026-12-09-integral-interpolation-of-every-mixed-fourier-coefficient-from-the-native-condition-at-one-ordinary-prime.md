# Integral interpolation of every mixed Fourier coefficient from the native condition at one ordinary prime

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $\Lambda=\Omega\mathcal O_K$. Take the original conductor-$90$ function $G$, $D=d/dz$ in the Néron differential, and $J=-y/x$ from [the single native Fourier coefficient](2026-12-09-a-single-cyclotomic-fourier-coefficient-detecting-the-fourth-order-ordinary-condition-on-the-curve-with-coefficient-225.md). Put $f=DG$, retain $\chi=\eta^{-1}$, and set $J(O)=0$ in finite sums. This is its constant Laurent term; away from $O$ the values used below are the actual values of the rational function. The poles of $J$ are confined to $E[\delta]$ where $\delta^2=-3$, and those of $G$ lie on the original old grid.

Choose any collection $\mathcal S$ of good rational split primes larger than the fixed exceptions of the ordinary criterion. Choose one prime element $\pi_\ell$ of norm $\ell$ over each $\ell\in\mathcal S$, in the original CM Frobenius normalization. For $N$ with prime factors in $\mathcal S$ put $\lambda_N=\prod\pi_\ell^{v_\ell(N)}$. The additive group $E[\lambda_N]$ is cyclic of order $N$. Choose compatible generators $P_N$ of these groups and primitive $N$-th roots $\zeta_N$, requiring $[N'/N]P_{N'}=P_N$ and $\zeta_{N'}^{N'/N}=\zeta_N$ when $N\mid N'$. Such systems exist by CRT and the surjective maps on primitive generators. Set
$$
 \beta_{g,N}(a)=N^{-1}\sum_{b\bmod N}\zeta_N^{-ab}g([b]P_N),\qquad
 R_N(u)=\sum_{\substack{a_0,\ldots,a_4\bmod N\\ \prod a_i=u}}
                \beta_{f,N}(a_0)\prod_{i=1}^4\beta_{J,N}(a_i).
                                                                    \tag{1}
$$
Orthogonality gives exact pushforward of $\beta_{g,N'}$ to $\beta_{g,N}$, on the entire residue ring. Multiplication commutes with reduction, so (1) is an exact projective system on all residue classes. This uses no auxiliary Euler inversion. Changing either generator at a fixed level reindexes every factor by a unit and the final index by its fifth power; in particular integrality of all indices is independent of the generators.

Fix $p\in\mathcal S$, use the place at $\pi_p$, and write $h_p$ for the original trivial-tame order in that marking. Then
$$
 h_p\ge4\quad\Longrightarrow\quad
       R_N(u)\ \text{is integral at the marked place for every }N,u.
                                                                    \tag{2}
$$
All primes in $\mathcal S$ satisfying the fixed hypothesis enjoy (2) simultaneously on this same system. Thus (1) defines a bounded $\mathbf C_p$-valued measure on $\prod_{\ell\in\mathcal S}\mathbf Z_\ell$ for each such marked embedding. There is no coprimality requirement between $p$ and any of the integers $\ell-1$. The number, depths, ray classes and mutual residue orders of the auxiliary primes need not be bounded.

## The native products with fewer polar factors

At $N=p^m$, denote the arrays of $f,J$ by $D_m,J_m$ respectively, and multiply arrays by convolution for multiplication of residues. At $p$ each finite smoothed array is the original Amice specialization. For $0\le j\le4$ one has
$$
                  h_p\ge4\quad\Longrightarrow\quad
                  D_m J_m^j\text{ is integral on all }\mathbf Z/p^m .
                                                                    \tag{3}
$$
Here the zeroth convolution power is the point mass at the multiplicative identity. On units the pseudomeasure of $J$ has one simple polar factor in a single tame branch. This is the pole at the inverse cyclotomic character after the multiplication-by-$x$ operation in (5) of the single-coefficient comparison. On this same branch $D_m$ comes from a measure with zero of order $h_p$, and its other branches are bounded integral. More explicitly, before multiplying by $x$ the product is the unit measure of $G$ times the $j$-th power of the genuine Bernoulli–Hurwitz pseudomeasure, up to the one Igusa unit from $D$. Its denominator divides $(Y-1)^j$ in the trivial branch, its numerator is integral, and an integral power series vanishing to order at least $j$ has an integral quotient by that distinguished power. The finite specialization agrees by the unique finite inverse of $1-c[c]$ applied to each smoothing $J-cJ\circ[c]$. This proves (3) on units for every $j$. A reindexing of the $p$-tower generators permutes the units in each product.

For nonunit classes one needs the true isogeny laws. For $\theta$ prime to $90$, the unweighted sum over $E[\theta]$ of $g(z+T)$ is $\kappa_g(\theta)g(\theta z)$, where
$$
             \kappa_f(\theta)=\chi(\theta)^{-1}\theta^2,\qquad
             \kappa_J(\theta)=\theta.                               \tag{4}
$$
For $G$ sum the completed zeta translates and permute their entire character, then differentiate. For $J$ use $J(z)=\tfrac32 Z(z)-\tfrac{\delta}{2}Z(\delta z)$ and the same distribution for $Z$. At a grid point meeting $O$ use the additive constant term on both sides; the symmetric kernel and oddness give the finite identity there also.

Write $\pi=\pi_p$. Separating the last $p$ lifts in $\beta_{g,p^m}(p a)$ gives
$$
 \beta_{g,p^m}(p a)=\frac{\kappa_g(\pi)}p\,
        \beta_{g,p^{m-1}}(\bar\pi\,a).
                                                                    \tag{5}
$$
Indeed $[\pi]P_{p^m}=[\bar\pi]^{-1}P_{p^{m-1}}$, and changing the point variable in the finite Fourier sum changes the index by $\bar\pi$. Here and below CM units in a $p$-level index use the chosen embedding into $\mathbf Z_p$. The two factors $\kappa_g(\pi)/p$ have marked valuations one for $f$ and zero for $J$. For output $p^t u\ne0$ fix the valuations $t_i$ of the inputs. They sum to $t<m$. Apply (5) in each factor and push the resulting unit variables from modulus $p^{m-t_i}$ to $p^{m-t}$. The result is a reindexed unit coefficient of $D_{m-t}J_{m-t}^j$ times integral factors. Summing over the finitely many valuation lists proves integrality on every nonzero cell. The total mass is zero since $DG(O)=0$ and $J(O)=0$. Subtracting the nonzero cells therefore gives the zero cell as well.

## Every auxiliary coordinate before unit restriction

Let $N=p^m Q$, $(p,Q)=1$, and suppose first $m>0$. Write the point variable uniquely as $b=b_p Q+b_Qp^m$ with $b_p\bmod p^m$, $b_Q\bmod Q$. Thus $[b]P_N=[b_p]P_{p^m}+[b_Q]P_Q$ and the Fourier phases separate with the coherent primitive roots. Fixing an auxiliary Fourier index $a\bmod Q$ gives a $p$-array. For $f$ call it $D_a$, and for $J$ write it as
$$
                J_a=Q^{-1}J_m+B_a.                                  \tag{6}
$$
All $D_a$ and $B_a$ are finite specializations of bounded integral $p$-adic measures. For $D_a$ this follows from translations by every $[b_Q]P_Q$, including zero: these translates of the formal origin disc avoid the marked $90$-division poles after good reduction. For $B_a$ precisely the term $b_Q=0$ was removed in (6). Every other $[b_Q]P_Q$ reduces to its exact prime-to-$p$ order dividing $Q$, coprime to $90$. Its translate avoids *all* of $E[\delta]$. The translated rational functions are consequently integral on the whole formal disc, and composing with the integral Igusa coordinate gives bounded integral Amice measures. These statements about finite arrays also hold for an arbitrary compatible point/root pair by a common unit change of the $p$-indices. Neither the factor $1/Q$ nor any finite Fourier phase costs $p$-adic precision. A nontrivial multiplicative character of the auxiliary unit group kills the $Q^{-1}J_m$ term in each of the four factors independently.

For a divisor $e\mid Q$ one has a particularly useful formula for the sum of $D_a$ over multiples of $e$. For $d\mid Q$ let $\lambda_d=\prod_{\ell\mid d}\pi_\ell^{v_\ell(d)}$, and let $[\lambda_d]$ denote multiplicative pushforward on $p$-indices. Then
$$
             \sum_{a\bmod Q,\ e\mid a}D_a
                       =e^{-1}\kappa_f(\lambda_e)[\lambda_e]D_m .
                                                                    \tag{7}
$$
The auxiliary Fourier sum first imposes $b_Q\equiv0\bmod Q/e$; these points traverse precisely $E[\lambda_e]$. Formula (4) gives (7), including its index change. By inclusion-exclusion, summing $D_a$ with $\gcd(a,Q)=d$ is an integral linear combination of the operators in (7) applied to $D_m$. The coefficients $1/e$ are $p$-units. Operators in (7) commute with multiplicative convolution in the precise sense $([\lambda]D_m)J_m^j=[\lambda](D_mJ_m^j)$.

Fix *any* output auxiliary residue $y\bmod Q$ and expand the four factors (6) in (1). The term using only the $B_a$ is integral. In a term with $j\ge1$ factors $Q^{-1}J_m$, sum one of their unused auxiliary indices $w$ last. For each fixed list of the other four auxiliary indices with product $c$, the number of choices is
$$
                   \#\{w\bmod Q: cw=y\}
                    =d\,\mathbf 1_{d\mid y},\qquad d=\gcd(c,Q).
                                                                    \tag{8}
$$
It is an ordinary integer. With the other three nondistinguished indices fixed, its dependence on the first-slot index $a_0$ is only through $\gcd(a_0,Q)$. Sum $D_{a_0}$ on each such stratum by (7). The $p$-factor now consists of a reindexing of (3) convolved with bounded $B_a$'s and multiplied by integers and $Q^{-j}$. This is integral at *every* $p$-index. Equations (6)–(8) prove (2), including zero divisors of the auxiliary residue ring. For $m=0$ the whole Fourier sum has unit denominator at $p$ and each evaluation at a prime-to-$p$ point is already integral, with the old anchor convention. This also proves the claimed uniform bound as $m,Q$ vary.

## The precise auxiliary Euler factors and the surviving pole

Write $U_Q=(\mathbf Z/Q)^\times$, $h=|U_Q|$. At a unit output $y$ every input auxiliary index is a unit. The term with $j\ge1$ factors $Q^{-1}J_m$ equals
$$
   {4\choose j}Q^{-j}h^{\,j-1}
       \big(E_f(Q)D_m\big)\,J_m^j
                   \left(\sum_{a\in U_Q}B_a\right)^{4-j},\qquad
   E_g(Q)=\prod_{\ell\mid Q}
       \left(1-\frac{\kappa_g(\pi_\ell)}{\ell}[\pi_\ell]\right).
                                                                    \tag{9}
$$
One free unit variable is solved uniquely in the product constraint and the remaining $j-1$ constant variables are unrestricted. The sum of the first-slot columns is (7) with ordinary Möbius inclusion-exclusion. Hence (9) is independent of $y$. With all unit outputs summed the exact formula is
$$
       \sum_{y\in U_Q}R_{p^m Q}(\,\cdot\,,y)
                    = E_f(Q) E_J(Q)^4\,D_m J_m^4 .                 \tag{10}
$$
To see this, remove the product constraint and apply (4) and the same inclusion-exclusion in all five slots. Keeping *all* auxiliary residues instead of the unit group gives $D_mJ_m^4$ with no factor, in agreement with (1). Although projecting back from multiplicative characters would divide by $h$, (8) and (9) never make that division, even when $p\mid h$.

For fixed $Q$ and unit $y$, boundedness on the marked $p$-unit rows of this single slice as $m$ tends to infinity is equivalent to $h_p\ge4$. Indeed differences between any two slices are bounded integral by (9), without any condition on $h_p$, since only the all-$B$ term depends on $y$. Sum them using (10). At the possible polar character $x\mapsto x^{-1}$ the factors in $E_f(Q)E_J(Q)^4$ are
$$
         1-\chi(\pi_\ell)^{-1}/\bar\pi_\ell,\qquad
                      (1-1/\ell)^4 .
$$
All are nonzero. Thus (10) has exactly the same pole order as the native row, including when some factors have positive $p$-valuation. Division by the *fixed* $h$ here tests boundedness, not integrality. The finite-quotient pole computation in the single-coefficient comparison proves unboundedness for a genuine pole. Equivalently a bounded compatible system on the $p$-units would define a measure whose product by the smoothing denominator agrees with that pseudomeasure; uniqueness over the fraction field then precludes a pole. This proves the equivalence and keeps (2) in its stronger integral form in the vanishing case.

This is a joint arithmetic distribution on the profinite product of the selected local index rings. The proof controls every mixed coordinate at each original marked prime under its own native hypothesis. A complex distribution on the elliptic torus with those isogeny recurrences would require an additional archimedean limiting and compatibility argument. The finite proof above imposes no uniform variation bound for that complex limit and does not give infinitude of the primes with finite usual primary group.
