# A rational hyperelliptic curve through the actual graph at all Cartan depths

**Theorem (proved).** Let $E/\mathbf Q$ be non-CM and let $K$ be an actual Cartan sign field, with character $\varepsilon$. Put $E'=E^\varepsilon$. Let $n>1$ divide the product of the true Cartan powers above $37$ having that sign, as in the [conductor theorem](R2119-a-single-rational-abelian-surface-and-the-global-uniformity-question.md). For all sufficiently large $n$ there exist

* an isomorphism $U:E[n]\to E'[n]$ of rational finite group schemes, and
* a smooth hyperelliptic curve $C/\mathbf Q$ with a rational Weierstrass point $O_C$ and a morphism
$$
             j:C\longrightarrow A=(E\times E')/\Gamma(U)
$$
  defined over $\mathbf Q$, birational onto its image, sending $O_C$ to zero and carrying the hyperelliptic involution to negation.

For every $\nu>0$ the construction gives $4\le g(C)\ll_\nu n^{1/4+\nu}$. For each $p\mid n$ the map
$$
                   H_1(C(\mathbf C),\mathbf F_p)
                         \longrightarrow H_1(A(\mathbf C),\mathbf F_p)        \tag{1}
$$
is onto. In particular the pullback of the whole graph isogeny to $C$ is geometrically connected. The argument does not require $j(E)$ integral or a bound on any discriminant. It gives the curve directly over $\mathbf Q$ and avoids needing rational descent of a genus-two principal polarization.

## 1. A small rational polarization

Choose a positive odd multiple $d=3(2N+1)$ of three such that
$$
                 (d/p)=-1\quad(p\mid n),\qquad d<n,
                         \qquad d\ll_\nu n^{1/2+\nu}.              \tag{2}
$$
Here is the elementary character-sum justification. Put $R=\operatorname{rad}(n)$ and $w=\omega(R)$. On odd integers $b\le X$ prime to $R$ expand
$2^{-w}\prod_{p\mid R}(1-(3b/p))$. The main term after removing the common factor $2^{-w}$ is $X\varphi(R)/(2R)+O(2^w)$. The nontrivial character terms for divisors $m>1$ of $R$ are bounded individually by $O(2^{w+1}\sqrt m\log(2m))$ by inclusion-exclusion away from $m$, the odd condition, and the Pólya–Vinogradov inequality for the primitive product of the quadratic characters modulo $m$. Thus $X=n^{1/2+\nu}$ works for each fixed $0<\nu<1/2$ and sufficiently large $n$, since $4^w$ and $R/\varphi(R)$ are $n^{o(1)}$. Choose the smallest such $3b$; in particular fixing one $\nu<1/2$ gives $d<n$ beyond an absolute threshold. If every $(3/p)=-1$, one may simply take $d=3$.

Under the twisting identification over $K$, choose at each $p^a\parallel n$ a trace-zero unit $u_p$ in the actual unramified Cartan algebra, with $u_p^2=\delta_p$ a nonsquare unit modulo $p$. As in the conductor theorem it gives a rational isomorphism to the corresponding torsion of $E'$, of multiplier $-\delta_p$. Scale it by $t_p$ with
$$
                            d\,t_p^2\delta_p=1\bmod p^a .
$$
This is possible by (2) and Hensel lifting. Combine the maps to give $U$. The graph is isotropic for the polarization $\operatorname{diag}(n,nd)$ on $E\times E'$: the commutator there is $e_n$ on the first coordinate times $e_n^d$ on the second and the graph has order $n^2$. Thus this polarization descends under $\pi:E\times E'\to A$ to a rational polarization of line-bundle Euler characteristic $d$ and self-intersection $2d$.

## 2. The symmetric line bundle and rational jet conditions

Choose on the product the symmetric line bundle of the two origin divisors with multiplicities $n,nd$. It is the pullback of a rational symmetric representative $\mathcal L$ of the descended polarization. Indeed over the algebraic closure one can first take a symmetric representative of the descended class, then correct by a unique element of $\operatorname{Pic}^0(A)[2]$, since the difference of symmetric representatives is two-torsion and $\pi$ has odd degree. Uniqueness gives Galois invariance; the rational origin, or rigidification there, gives a rational line bundle.

Normalize the negation linearization at zero to $+1$. Identify $A[2]$ with the product via $\pi$ and use the canonical rational identification between the two binary modules. On either elliptic factor the normalized sign for an odd multiple of the origin is $+1$ at zero and $-1$ on the three other points. This follows from the simple zero of the defining section for the origin and tensor powers. The product signs are therefore positive at the origin and at the nine pairs with both entries nonzero, negative at the six nonzero axis points. By the fixed-point formula for negation, the trace on $H^0(\mathcal L)$ is $(10-6)/4=1$, since the bundle is ample, higher cohomology vanishes and the tangent determinant of $1-[-1]$ is four. Riemann–Roch gives $h^0=d$, so the odd space has dimension $(d-1)/2=3N+1$.

By the three-squares theorem write
$$
                       N=k(k+1)+l^2+m^2,\qquad k,l,m\ge0.
$$
Indeed $4N+1$ is a sum of three squares with exactly one odd term, of the form $(2k+1)^2$. In the odd space require the following multiplicities at the indicated points:
$$
\begin{array}{c|c|c}
\text{points}&\text{number}&\text{lower multiplicity}\\ \hline
 (0,0)&1&1\\
 (x,x),\ x\ne0&3&2k+1\\
 (x,y),\ xy\ne0,\ x\ne y&6&1\\
 (x,0),\ x\ne0&3&2l\\
 (0,y),\ y\ne0&3&2m .
\end{array}                                                       \tag{3}
$$
In the third row $xy\ne0$ just means neither coordinate is zero. Near a fixed point choose odd local parameters and a local frame with the indicated negation eigenvalue, by averaging. The local function of an odd section has only odd terms at positive signs and even terms at negative signs. The number of odd monomials in two variables of degree below $2k+1$ is $k(k+1)$; the even count below $2l$ is $l^2$. The extra conditions cost at most $3N$ dimensions. The subspace is rational since all indicated sets are Galois stable. Take a nonzero rational section and call its divisor $D$.

## 3. Geometric integrality and the quotient curve

In geometric product coordinates, identify $E'$ with $E$. The pullback of **any** geometric divisor class on $A$ gives a symmetric integral matrix on $E^2$ since $E$ has no CM. Every entry is divisible by $n$. Indeed its associated homomorphism kills $\Gamma(U)$, so each row $(b,c)$ satisfies $bI+cU=0$ on $E[n]$. At every $p^a\parallel n$, the two elements $1,t_p u_p$ form a basis of the unramified quadratic algebra, proving the divisibility.

Every effective component has nonnegative diagonal entries by nefness on the abelian surface. If the first entry is zero then the component is a translate of $\pi(E\times0)$: the intersection with this elliptic curve is zero, so projection to its elliptic quotient must be constant on the component. But the inverse image of such a translate is $n^2$ distinct translates of $E\times0$, since the graph projects isomorphically onto $E'[n]$. Its second entry would be $n^2>nd$. This is impossible in the sum for $D$. Thus every component contributes at least $n$ to the first entry. The total first entry is exactly $n$, proving geometric irreducibility and multiplicity one.

Blow up $A$ at its sixteen two-torsion points and divide by the lifted involution, obtaining the smooth Kummer K3 surface. If $\mu_T$ are the actual multiplicities of $D$, the image $R_0$ of its strict transform has
$$
               R_0^2=\tfrac12(2d-\sum_T\mu_T^2)\le -2 .
$$
Indeed the strict transform is the full pullback of this integral curve with generic multiplicity one; it is not an exceptional curve. The sum of the squares of the lower bounds in (3) is
$$
                 1+6+3(2k+1)^2+12l^2+12m^2=2d+4.
$$
Adjunction on the K3 surface forces equality, so all multiplicities are exact and $R_0$ is smooth of genus zero. The intersection with the exceptional image above zero is one, by pullback or the projection formula. Hence $R_0$ has a rational point and is $\mathbf P^1_{\mathbf Q}$.

The normalization $C$ of $D$ is a double cover of this rational curve. It branches at the image above zero, giving the claimed rational Weierstrass point. In fact pulling back the branch curves of the Kummer double cover gives intersection multiplicities on $R_0$ of total degree $\sum_T\mu_T$, with an odd number of odd contributions over each positively signed point by (3). There are therefore at least ten branch points and at most $10+6(k+l+m)$. Riemann–Hurwitz gives
$$
                      4\le g(C)\le4+3(k+l+m)\ll\sqrt d.
$$
This proves the genus bound and the asserted compatibility with negation. It uses no assumption that the imposed multiple points were ordinary.

## 4. Full first homology at the original primes

Suppose (1) fails at $p\mid n$. There would be a connected cyclic étale isogeny $B\to A$ of degree $p$ over $\mathbf C$ pulling back trivially to $C$, by taking an index-$p$ sublattice containing the image of the integral homology. The inverse image of $D$ would then be the sum of $p$ translates of one integral component: this holds over the smooth dense open by the splitting and hence for divisor cycles. These translates are algebraically equivalent. Consequently the pulled-back class is divisible by $p$ in $\operatorname{NS}(B)$, so its self-intersection $2dp$ is divisible by $p^2$. This contradicts $p\nmid2d$. This proves (1). Reduction modulo every prime of $n$ now gives surjectivity to the finite abelian quotient of homology defining $\pi$, hence connectedness. The argument works for each actual level without controlling the size of that level.
