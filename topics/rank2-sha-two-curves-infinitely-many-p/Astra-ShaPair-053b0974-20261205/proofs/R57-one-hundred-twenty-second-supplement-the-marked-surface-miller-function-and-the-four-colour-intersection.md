# The marked surface Miller function and the intersection with the four-colour divisor

Use the ray and the fixed data of [R57.121](R57-one-hundred-twenty-first-supplement-the-frobenius-and-separable-graph-readings-at-the-original-pair.md). Write $k=\mathbf F_q$, $E:y^2=x^3-219^2x$, $P=(-144,1980)$ and $Q=(507,10296)$. The Gaussian generator is $\pi=a+bi$, $q=\pi\bar\pi$, and $\Phi=-\pi$ acts on $E$ by raising geometric coordinates to the $q$-th power. In particular $P,Q,iQ$ are $k$-rational. Exclude the fixed bad primes for the curve, the marks and their differences. Put $s=q-1-2b$. The function $f_q$ of R57.94 has divisor
$$
 (q-1)[Q]-2b[iQ]-s[O],\qquad C_q=f_q(P)/f_q(-P).
$$
Indeed $(q-1)-2bi=(\bar\pi-1)(\pi+1)$ kills $Q$. The functions below use the same orientation for $C_q$.

Write $\mathcal M(t,X)$ for the entire norm of R57.121 on $E_t\times E_X$, and retain its $u(z)$, $n$, $V$ and $L_q^3=\mathcal B_q^8 V^{-12a}$. Let $A_q=u(2Q)^{8n}$. For the graph $X=P+\sigma(t-Q)$ the unit value of the restricted function at $t=Q$ is $A_qL_q^{-8}$ for separable $\sigma$, and $A_q$ for $\sigma=0$ or an isogeny of inseparability degree $q$. In the last case here one can take $\Phi$ followed by an automorphism. R57.121 obtains these values on the normalization of its degree-sixteen cover, with both branches and their multiplicities. On the graph $X=-P+\sigma(t-Q)$ the value is the inverse of the corresponding value for $-\sigma$ at $P$, since $\mathcal M(t,-X)=\mathcal M(t,X)^{-1}$.

## The divisor on the entire surface

Let $\sigma$ vary over a finite list of endomorphisms of $E/k$ including the zero map. Assign integers $n_\sigma$ with $\sum n_\sigma=0$ and $\sum n_\sigma\sigma=0$ in $\operatorname{End}(E)$. Denote the graph $v=\sigma u$ by $\Gamma_\sigma$ on $E_u\times E_v$. Over the generic $u$, the divisor $\sum n_\sigma[\sigma u]$ is principal on $E_v$. This is the genus-one divisor criterion with origin $O$: its degree and its sum in the elliptic curve both vanish. Let $G(u,v)$ be its unique rational function with leading coefficient one for the parameter $-x(v)/y(v)$ at $v=O$. This normalization is over $k(E_u)$. It also follows by normalizing over an algebraic closure and descent, or directly from $\operatorname{Pic}^0(E_{k(E_u)})=E(k(E_u))$ for an elliptic curve with the given origin.

The divisor, including every vertical multiplicity, is
$$
 \operatorname{div}G=\sum_\sigma n_\sigma\Gamma_\sigma-
       \operatorname{pr}_u^*\!\left(\sum_{\sigma\ne0} n_\sigma\,\sigma^*[O]\right).             \tag{1}
$$
The two sides have identical horizontal terms. Locally along $v=O$ remove $\Gamma_0$ by dividing by the $n_0$-th power of the chosen parameter in $v$. Restricting the resulting Cartier divisor to the section gives zero since its restricted rational function is identically one. Each other graph contributes the scheme-theoretic inverse image $\sigma^*[O]$. A divisor from the base restricts to itself. This proves (1), including the inseparability multiplicities. The normal line of the constant section is the fixed tangent line of $E$ at the origin.

For the first choice take the five graphs with integer coefficients
$$
 (n_1,n_i,n_\Phi,n_{i\Phi},n_0)=(q-a,-b,a-1,-b,-s).
$$
Their endomorphism sum equals $(q-\pi)+(\bar\pi-1)\Phi=0$. The coefficient sum is zero. The only vertical fibre in (1) that can occur lies over $O$, with coefficient $-(q-a-b+q(a-1-b))$, since $\Phi^*[O]=q[O]$. Thus the restrictions at $u=\pm Q$ both exist and are nonzero. Their nonzero graph arguments are $\pm Q,\pm iQ$. At $u=Q$ their merger gives exactly the displayed divisor of $f_q$.

In the $(t,X)$ coordinates take
$$
 J(t,X)=\frac{G(t-Q,X-P)}{G(t-Q,X+P)},\qquad
 \Gamma_\sigma^\pm:\ X=\pm P+\sigma(t-Q).
$$
The vertical terms in (1) cancel, and the full divisor of $J$ is $\sum n_\sigma(\Gamma_\sigma^+-\Gamma_\sigma^-)$. This keeps both constant graphs $X=\pm P$. At $(t,X)=(O,O)$ its arguments are $(-Q,-P)$ and $(-Q,P)$. The function $G(-Q,v)$ is a scalar times $f_q(-v)$ by its divisor. Consequently
$$
                         J(O,O)=C_q.                                  \tag{2}
$$
All factors in this value are units.

## The evaluation on the original moving divisor

On the generic curve $E_X/k(E_t)$ use the actual divisor of $\mathcal M$ and define
$$
 T(t)=J\bigl(t,\operatorname{div}_X\mathcal M\bigr)
     =\prod_\sigma
       \left(\frac{\mathcal M(t,P+\sigma(t-Q))}
                        {\mathcal M(t,-P+\sigma(t-Q))}\right)^{n_\sigma}.                 \tag{3}
$$
Divisor evaluations on the left include the residue-field norms and all multiplicities. Each graph restriction on the right is a nonzero rational function, as its value at $Q$ is a unit by R57.121. Thus the two divisors have disjoint supports on the generic elliptic curve. Weil reciprocity on that curve gives (3). This evaluates the rational function of $t$ before specializing. Individual factors in a moving divisor on a special fibre may require the joint leading value prescribed by this identity.

At $t=Q$ each separable graph ratio contributes $A_q^2L_q^{-16}$, and each Frobenius or constant graph ratio contributes $A_q^2$. The degree relation cancels $A_q$ in full. The sum of the separable coefficients in the five-graph formula is $q-a-b$. It follows that
$$
                 T(Q)=L_q^{-16(q-a-b)}.                               \tag{4}
$$
In particular $q-a-b=2\bmod p$ on the additional residue $\pi=-i\bmod p$ in the Gaussian integers, for odd $p\mid q-1$. Formula (4) itself requires no such extra residue.

There is also a choice with separable coefficient sum one on the original ray. Put $\ell=s-2$ and
$$
 \alpha_\ell=(\bar\pi-1-\ell)(\pi+1),\qquad
 (n_1,n_\Phi,n_i,n_{\alpha_\ell},n_0)=(2+2b,\ell,-2b,-1,1-s).
$$
Indeed $\alpha_\ell=((q-1)-2bi)+\ell(\Phi-1)$, which proves the endomorphism relation. The differential of $\alpha_\ell$ is $2(a+b+1)$ in $k$, since $d\pi=0$ and $d\bar\pi=2a$. It is nonzero for all sufficiently large $q$ on this ray: primarity gives $a+b=1\bmod4$ and $|2(a+b+1)|<q$. Hence $\alpha_\ell$ is separable. In (1) the sum inside the pullback is $(2+\ell q)[O]-\alpha_\ell^*[O]$. In particular the generic normalization has a vertical zero at each of $\pm Q$, since $\alpha_\ell Q=0$. For this choice one first takes the quotient defining $J$. Equivalently, at $u=-Q$ divide $G$ by a uniformizer of this vertical fibre and restrict. The resulting function of $v$ has the specialized horizontal divisor: the $\alpha_\ell$ and constant terms at $O$ merge, and the $\Phi$ and identity terms at $-Q$ merge. Its scalar is common to both evaluations in (2). Thus $J(O,O)=C_q$ still holds. This argument also verifies that $(O,O)$ avoids the complete horizontal divisor of $J$.

With this second $J$, the three separable coefficients add to $(2+2b)-2b-1=1$ and the two other coefficients add to $-1$. The same calculation in (3) now yields
$$
 T(Q)=L_q^{-16},\qquad T(Q)^3=\mathcal B_q^{-128}V^{192a}.           \tag{5}
$$
In particular the coefficient of the original angular index in (5) is prime to every odd study prime. Formula (2) concerns the value of $J$ at a specified point. Formula (5) concerns its complete evaluation on the generic divisor of $\mathcal M$ specialized at $Q$.

## Frobenius graphs away from the marked corner

One can also control the Frobenius graph terms at the other end of the parameter. For each of the fixed nine-point norm functions $F_i$ in R57.116, its positive and negative divisors are supported on translates of the image of the fixed genus-two theta curve under $\delta_i$. These irreducible images have genus-two normalization by the cubic model of R57.116. An elliptic translate of the subgroup $\delta_i\psi(0,E)$ is therefore contained in none of them. The map from $E_t$ to this elliptic translate has fixed degree. It follows by intersection on the abelian surface that the orders of the restrictions of a local numerator and denominator for $F_i$ to every such translated $t$-axis are bounded by a common constant $B_0$. Here the two local equations represent its effective zero and pole divisors separately. Their intersection degrees are unchanged by translation, and fixed bad reductions can be excluded. The same bound applies to the base row. This bound is per row and is independent of the endomorphism $\beta$ acting on the other coordinate.

Let $t_0$ be a geometric point and $X_0$ the point there on a graph $X=P'+\sigma(t-t_0)$ with $P'=X_0$ and $\sigma=\Phi$ followed by an automorphism. On each geometric branch of the fixed cover $g:Z\to E_X$ above $X_0$ let $e\le16$ be the ramification index. For large $q$ the ramification is tame. On the normalization of the pulled-back graph a parameter at $t_0$ has order $e$, and a parameter at the point of $Z$ has order $q$. This follows from the local degree-$e$ equation and $\gcd(e,q)=1$. In the argument of each $F_i$ in R57.121 (1), replacing that moving $Z$ coordinate by its value at the point changes a regular local equation by an element of order at least $q$. All maps in the argument, including the individual $\beta'$ and the group law, are morphisms at the point. The leading orders in the fixed restriction are at most $eB_0$. Thus for $q>16B_0$ the two local numerators, and the two denominators, have identical leading terms in the same branch parameter. More explicitly, the row frozen at the point of $Z$ is an element of $k((t-t_0))$. Its norm on this geometric normalized branch is its $e$-th power, exactly the scheme-fibre multiplicity on the constant graph. The quotient of the moving and frozen rows has leading value one, so its norm has leading value one as well. Multiplying each of the original signed factors and taking the whole norm gives the same order and leading coefficient in a common parameter at $t_0$ as first fixing $X=X_0$. Equivalently the quotient of these two restrictions is a unit with value one.

For $t_0=O$ the fixed restriction is a nonzero rational function of $t$ by the same properness of every row. The symmetry $\mathcal M(-t,X_0)=\mathcal M(t,X_0)^{-1}$ forces order zero and value in $\{1,-1\}$ at $O$. Each of the actual Frobenius graph factors of (3) at $O$ consequently has trivial odd-primary part. This leaves the separable graph factors and the global intersection relating the evaluations (2) and (5). The graph calculations do not determine that intersection or an unbounded odd-primary order for $\mathcal B_q$.
