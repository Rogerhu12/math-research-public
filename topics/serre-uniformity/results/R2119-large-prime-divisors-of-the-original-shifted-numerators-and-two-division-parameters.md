# Large prime divisors of the numerators and the rational parameters of an original curve with fixed two-division field

Use the notation of [the real cusp theorem](R2119-the-real-cusp-and-all-the-exceptional-levels-over-a-fixed-two-division-cubic-field.md). Fix the original cubic field $F$ of a nonzero 2-torsion point and write $J=A/D$ in lowest terms with $D>0,\ H=h(J)$. The nonempty integer $N=\prod p^{a_p}$ consists of any attained exceptional prime powers $p>37$ of this same non-CM curve. All constants below are effective. Results for large $N$ allow arbitrary rational quadratic twists and arbitrary sets of true denominator primes.

For a fixed $c=u/v\in\mathbf Q$, with $(u,v)=1,\ v>0$, put $Z_c=|vA-uD|$. If $J=c$, the original level is bounded by a constant depending only on $c$, by [R1838, (1)](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) and $d_T\le2^{\omega(N)}\ll_\epsilon N^\epsilon$. In what follows $Z_c\ne0$.

* For every fixed $c$ and $0<\epsilon<1/4$, uniformly as $N\to\infty$,
$$
 \log Z_c=H+o_{F,c}(H),\qquad
 \sum_{\substack{q\mid Z_c\\q>N^{1/4-\epsilon}}}
               v_q(Z_c)\log q=(1-o_{F,c,\epsilon}(1))H.           \tag{1}
$$
In particular this holds for the actual numerator $A$. For $c=1728$ the cutoff in (1) improves to $N^{1/3-\epsilon}$. For each nonbranch split Legendre value
$$
 c=256\frac{(1-t+t^2)^3}{t^2(1-t)^2},\quad t\in\mathbf Q,\quad
 t\ne0,1,\quad c\ne0,1728,
$$
the cutoff improves to $N^{1/2-\epsilon}$, and all the primes in the displayed large-prime sum split completely in the normal closure of $F$ once $N$ is sufficiently large. The assertions apply simultaneously to any fixed finite set of targets. Their large prime divisors are disjoint across different targets. These sums count the actual exponents, including exponents divisible by two or three.
* Fix any integral trace-zero generator $\theta$ of $F$. On a rational short model write a nonzero 2-abscissa in the basis $1,\theta,\theta^2$ as $x_T=w+x\theta+y\theta^2$, and write $[x:y]=[a:b]$ with coprime integers $a,b$. For every fixed nonzero rational linear form in this parameter, scaled to primitive integral coefficients $\Lambda(a,b)=m a+n b$,
$$
          N\ll_{F,\theta,\Lambda,\epsilon}
             (1+P^+(|\Lambda(a,b)|))^{4+\epsilon},                \tag{2}
$$
provided $\Lambda(a,b)\ne0$. Here $P^+(1)=1$. The one parameter value $\Lambda=0$ has fixed $J$, hence bounded level too. In particular a prescribed finite set of denominator primes for $a/b$ gives uniform bounds on every original level, without any integrality or size assumption on $J$. The bound is polynomial in the largest allowed parameter prime and is independent of its exponent and the number of true poles of $J$.

## 1. A single factor of height $O_F(1+H/N)$ for the Legendre parameter

Let $L$ denote the normal closure of $F$. Take the invariant cubic $g$, a root $\theta_1$, its other roots $\theta_2,\theta_3$, and $\gamma=g'(\theta_1)$ from §§1–2 of the real cusp theorem. The generator $\theta_1$ in this construction varies with $E$; the generator specified in (2) is fixed. For the indicated embeddings $\sigma_i(\theta_1)=\theta_i$,
$$
 \lambda=\frac{\theta_2-\theta_1}{\theta_3-\theta_1}
       =-\frac{\sigma_2\gamma}{\sigma_3\gamma},\qquad
 J=j_L(\lambda),\quad
 j_L(Z)=256\frac{(1-Z+Z^2)^3}{Z^2(1-Z)^2}.
$$
Permutation of the roots changes $\lambda$ by an anharmonic transformation and preserves $J$. We may fix any labeling. Put $h=h_F$. By the ideal decomposition and balanced generators of the real cusp theorem, its (4)–(7) give
$$
       \lambda^h=C B^N\prod_{i=1}^r e_i^{b_i},\qquad 0\le b_i<N,
       \qquad h(B)\ll_F1+H/N.                                   \tag{3}
$$
Here $B=\sigma_2\beta/\sigma_3\beta$. The elements $C$ lie in an effective finite subset of $L^\times$; the sign $(-1)^h$ is included. The $e_i$ are ratios of conjugate fundamental units and belong to a fixed finite set, with $r\le2$. The ideal of $\beta$ is supported over $D$, so $B$ is a unit at every place over $q\nmid D$. In particular (3) gives a single variable input in the logarithmic forms below, with all its exponents and those of the units bounded independently of $H$ by $N$.

For a fixed complex algebraic finite target $c$, all its inverse images $\lambda_0$ under $j_L$ are finite and different from 0 and 1. They lie in a fixed number field. If $J$ approaches $c$, $\lambda$ lies in a compact set separated from 0, 1 and infinity. Factoring the numerator of $j_L(Z)-c$ over its six roots with multiplicity gives a choice with
$$
       |\lambda-\lambda_0|\ll_c |J-c|^{1/6}.
$$
If $(\lambda/\lambda_0)^h=1$, the possible $\lambda$'s and their $J$'s form an effective finite set depending only on $F,c$; their attained levels are bounded as above. In the remaining cases apply the complex Baker–Wüstholz estimate of the real cusp theorem to
$$
          (\lambda/\lambda_0)^h=(C/\lambda_0^h)B^N\prod e_i^{b_i}.
                                                                    \tag{4}
$$
All but $B$ have bounded height. For $\lambda$ sufficiently close to $\lambda_0$, factorization of $z^h-1$ gives $|(\lambda/\lambda_0)^h-1|\ll_{F,c}|\lambda-\lambda_0|$. It follows, for $J\ne c$, that
$$
       \log^+\frac1{|J-c|}\ll_{F,c} (1+H/N)\log(2N).            \tag{5}
$$
For rational $c=u/v$, $Z_c=vD |J-c|$. Together with the real cusp estimate for $\log^+|J|$, (5) proves
$$
        |\log Z_c-H|\ll_{F,c}(1+H/N)\log(2N).                    \tag{6}
$$
For fixed $F$ and $N$ sufficiently large, $D>1$ by the integral regulator theorem and the period bound. Any pole satisfies $N\mid-v_qJ$ and $N\mid q^2-1$, so $H\ge\log D\ge (N/2)\log(N+1)$. Thus (6) has relative error $O_{F,c}(\log(2N)/N)$.

## 2. The finite-place estimate with the residue degree of the original field

Fix a rational target $c=u/v$, and define the integral polynomial
$$
  P_c(Z)=256v(1-Z+Z^2)^3-uZ^2(1-Z)^2.
$$
Let $\Sigma$ be a fixed finite set containing the primes over 2, 3, $v$, $\Delta_F$, the numerator and denominator of every nonzero element among $c,c-1728$, and the primes at which the distinct roots of $P_c$ collide or are not integral units with $1-\lambda_0$ a unit. Such a set is effective, by taking the discriminant and leading coefficient of the squarefree part, and norms of the finitely many additional numbers. At $q\notin\Sigma$ dividing $Z_c$, $q\nmid D$; the polynomial $g$ has unit discriminant since its derivative norm away from $D$ is supported on $6\Delta_F$. Its three roots thus reduce distinctly and $\lambda,1-\lambda$ are units. Let $\mathfrak q$ be a place of $L$ over $q$, and $f_q=[\mathcal O_L/\mathfrak q:\mathbf F_q]$. As $L/\mathbf Q$ is normal, $f_q$ is independent of the chosen place. It is the order of a permutation of three objects and belongs to $\{1,2,3\}$.

The residue of $\lambda$ is a simple root of the reduction of the squarefree part of $P_c$. Hensel lifting supplies a root $\lambda_0$ in $L_{\mathfrak q}$. It is one of the fixed algebraic roots of $P_c$ under a compatible embedding into $\overline{\mathbf Q}_q$. The compositum $L(\lambda_0)$ therefore has a place with the very same completion, so its residue degree is still $f_q$. If $m_0$ is the multiplicity of $\lambda_0$ in $P_c$, then, with $v(q)=1$,
$$
       v_q(Z_c)=m_0\, v(\lambda-\lambda_0),\qquad 1\le m_0\le3.   \tag{7}
$$
Indeed all other distinct roots and the denominator of $j_L(\lambda)-c$ give units. One may equally use the weaker $m_0\le6$ throughout. Since $\lambda_0$ is a unit,
$v(\lambda-\lambda_0)\le v((\lambda/\lambda_0)^h-1)$ whenever $v(\lambda-\lambda_0)>0$. In (4), $B$ and the $e_i$ are units; since its product is a unit, the grouped constant $C/\lambda_0^h$ is a unit too.

We use K. Yu's published *p-adic logarithmic forms and group varieties II*, Acta Arithmetica **89** (1999), 337–378, the displayed consequence on p. 337 of Theorem 1, with (1.2), (1.8) and (1.9). For nonzero local units in a number field of bounded degree, and a nontrivial product of their powers, its order of contact with one is bounded by a constant times
$$
  e^{n-1}\frac{q^f}{(f\log q)^2}
        \prod_{i=1}^n\max(h(\alpha_i),\log q)\,
        \log\max(3,|b_1|,\ldots,|b_n|).
$$
Here $e,f$ are the local ramification index and residue degree; the constant depends on $n$ and the absolute field degree. At odd $q$, if $q^{f_q}\equiv1\bmod4$ and the global field does not already contain $i$, adjoining $i$ fulfills Yu's (1.2) and preserves the chosen completion: the residue field contains a simple fourth root of unity of exact order four. If $q^{f_q}\equiv3\bmod4$, no enlargement is needed. At the fixed prime two one may adjoin $\zeta_3$; this costs only a fixed constant. The number of logarithms in (4) is at most four. [Published article and DOI](https://doi.org/10.4064/aa-89-4-337-378) · [Author's full article, pp. 337–339](https://bibliotekanauki.pl/articles/1390501.pdf#page=1).

For $q\notin\Sigma,\ q\mid Z_c,\ q\le N$ the lower bound on $H$ ensures $\log q\ll 1+H/N$. The one varying factor has height $O_F(1+H/N)$, and every other height is bounded in terms of $F,c$. Applying Yu to (4), and multiplying by $\log q$ in (7), gives the convenient slightly relaxed form
$$
 v_q(Z_c)\log q
 \ll_{F,c}q^{f_q}(1+\log q)^4(1+H/N)\log(2N).                  \tag{8}
$$
The finite cases $(\lambda/\lambda_0)^h=1$ have already been removed. This bound neither sums over characters nor assumes any local logarithm is nonzero by itself.

For $q\in\Sigma$, $N$ sufficiently large ensures $q\nmid D$: a true pole would give $N\mid q^2-1$. Thus $B,e_i$ are still local units. If $q\mid v$ then $q\nmid Z_c$. Otherwise, when $v_q(Z_c)$ is sufficiently large in terms of the fixed data, the values $\lambda$ lie close to one of the finitely many $\lambda_0$'s, with $v_q(Z_c)\le 6 v(\lambda-\lambda_0)+O_{F,c,q}(1)$. To see this, $j_L(\lambda)$ close to the finite $c$ bounds $\lambda$ away from the three poles in the nonarchimedean projective metric, by the nonzero resultant of the defining forms. Factor $P_c$ over a fixed splitting field and take the root of largest contact. For sufficiently close $\lambda$, $v(\lambda/\lambda_0)=0$, even when $\lambda_0$ is not a unit. The grouped constant in (4) again has valuation zero. Yu over this fixed local enlargement now gives
$$
       v_q(Z_c)\log q\ll_{F,c,q}(1+H/N)\log(2N).
                                                                    \tag{9}
$$
This treats the primes 2,3, the ramified primes of $F$, and primes of collision in the target fiber.

For $c=1728$ the inverse images are $-1,2,1/2$, each double. Away from $\Sigma$ these three residues are distinct. The anharmonic action of $S_3$ permutes them transitively with stabilizers of order two. Since $\lambda$ reduces to a rational element of that orbit, the Frobenius permutation of the three original 2-roots fixes that value; hence $f_q\le2$. For a nonbranch value from rational $t$, all six inverse images are rational and reduce distinctly. Their anharmonic permutation action is free, so $f_q=1$. The comparison uses the original $S_3$-action on the reductions: arithmetic Frobenius sends $\lambda$ to the transformation prescribed by its permutation of the three original roots. The argument works for either normal-closure group $C_3$ or $S_3$.

## 3. Small-prime contributions and rational parameters

For $f=1,2,3$, sum (8) over $q\notin\Sigma$ of residue degree $f$ with $q\le N^{1/(f+1)-\epsilon}$. The trivial bound $\sum_{q\le x}q^f\le x^{f+1}$ suffices. Dividing by $H$ bounds the contribution by $O_{F,c}(N^{-(f+1)\epsilon}\log^5(2N))$, since $H\gg N\log(2N)$. Add (9) on $\Sigma$. Thus for each residue degree its small primes contribute $o(H)$, which with (6) proves all of (1), including the sharper cutoffs. For $c_i=u_i/v_i$ distinct, a common prime divisor of $Z_{c_i}$ and $Z_{c_j}$ divides the fixed nonzero determinant $u_i v_j-u_j v_i$, since $(A,D)=1$. This proves the claimed disjointness. In particular one may prescribe arbitrarily many fixed rational split Legendre targets, each with its own distinct primes $q>N^{1/2-\epsilon}$ of complete splitting.

We prove (2). The projective parameter $[a:b]$ realizes the curve up to geometric isomorphism by the family
$$
     y^2=\prod_i \bigl(x-a\theta_i-b\theta_i^2\bigr).
$$
Indeed translation removes the common rational part of the 2-abscissas and their remaining common rational factor preserves $j$. Section 4 of the real cusp theorem gives $J=\mathcal A(a,b)/\mathcal B(a,b)$ for fixed relatively prime integral homogeneous forms of degree six, and $H=6h([a:b])+O_\theta(1)$. Their three geometric poles are the three irrational roots of the minimal polynomial of $\theta$, in the affine parameter $a/b$. Thus the rational zero of $\Lambda$ has a finite image $c=u/v$. It follows that $\Lambda$ divides $v\mathcal A-u\mathcal B$ over $\mathbf Z[a,b]$ by Gauss's lemma (the linear form is primitive). At a primitive pair $(a,b)$ the common factor of $\mathcal A,\mathcal B$ divides a fixed nonzero resultant. Consequently, when $J\ne c$,
$$
          v_q(|\Lambda(a,b)|)\le v_q(Z_c)+v_q(R_0)
                                                                    \tag{10}
$$
for a fixed nonzero $R_0$. Here the left side means the valuation of the positive absolute value, at each rational prime $q$.

At the real place we also have
$$
  h([a:b])-\log|\Lambda(a,b)|
       \ \le\ O_{\theta,\Lambda}(1)+\log^+\frac1{|J-c|}.         \tag{11}
$$
Indeed outside a fixed neighborhood of the zero of $\Lambda$ the left side is bounded. Inside it, the real rational map is regular and Lipschitz in a fixed smooth affine chart, and thus $|J-c|\ll |\Lambda(a,b)|/\max(|a|,|b|)$; only this upper estimate is needed, also at a critical point. If $J=c$, all such levels are bounded by the fixed-invariant argument at the start. Otherwise (5), (11) and the lower bound on $H$ give $\log|\Lambda(a,b)|= H/6+o(H)$. If every prime dividing the nonzero $\Lambda(a,b)$ were $\le N^{1/4-\epsilon'}$, then (8)–(10) would instead give $o(H)$. Hence $P^+(|\Lambda(a,b)|)>N^{1/4-\epsilon'}$ for all sufficiently large $N$. Taking $\epsilon'>0$ small in terms of the $\epsilon$ of (2) proves that estimate. There is also an individual support budget. For $q\notin\Sigma$ set $f_q$ equal to its residue degree in $L$, and put
$$
    B_\Lambda=2+\sum_{\substack{q\mid\Lambda(a,b)\\q\notin\Sigma}}
                       q^{f_q}(1+\log q)^4.
$$
Then $N\ll_{F,\theta,\Lambda}B_\Lambda\log(2B_\Lambda)$. If any summand comes from $q>N$ this is immediate. Otherwise sum (8)–(10) only on the support of $\Lambda$, use (9) for the finitely many exceptional primes, and use $\log|\Lambda|=H/6+o(H)$ and $H\gg N\log(2N)$. This gives $N\ll B_\Lambda\log(2N)$, which implies the stated version by elementary inversion. In particular a single allowed large parameter prime of residue degree $f$ costs only $O_{F,\theta,\Lambda}(q^f(1+\log q)^5)$, regardless of its exponent.

A rational parameter in this irreducible two-division family cannot have $J=1728$: every rational elliptic curve with that invariant has a rational point of order two. Thus the $1/3$ window for the shifted numerator $Z_{1728}$ is a comparison estimate for the actual original curve; it does not supply a sharper linear-parameter case in (2). Similarly, the complete-splitting conclusion for the integers $Z_c$ uses arbitrary fixed nonbranch split Legendre targets, without asserting that those targets occur as rational fibers of this irreducible two-division family.

Estimate (2) concerns the denominator of a fixed rational parameter for the **actual** two-division field; the pole primes of $J$ can vary freely. The qualitative fixed-support conclusion is already included in the earlier R2099 work; it is not counted again here. For completeness, a separate proof for a **fixed** set $S$ of parameter denominator primes. After a fixed rational change sending the zero of $\Lambda$ to infinity, enlarge $S$ by the fixed resultants and the finitely many bad primes. The binary cubic with the three poles as its roots has square proportional to the denominator of the degree-six invariant function as a rational function. At a primitive pair, outside $S$ a prime dividing that cubic cannot cancel in the invariant. Its valuation there is a multiple of $N$, because $N$ is odd. At $s\in\mathbf Z[S^{-1}]$ this gives $f(s)=u_S z^N$ with $u_S$ an $S$-unit. If $z$ is not an $S$-unit, the published $S$-integer Schinzel–Tijdeman theorem of Bérczes–Bugeaud–Győry–Mello–Ostafe–Sha, Theorem 2.2, bounds $N$ in terms of $S,f$, since $N_S(u_S)=1$. If $z$ is an $S$-unit, the split root differences reduce the possibilities for $s$ to finitely many effective $S$-unit equations (use two distinct roots after one fixed field and $S$-enlargement). The new information in (1)–(2) is the simultaneous mass for arbitrary original shifted numerators, complete splitting on the marked targets, and the exponent uniform when the allowed parameter primes vary. [Bérczes et al., Theorem 2.2, pp. 5–6](https://arxiv.org/pdf/2310.09704#page=5). The unrestricted case includes curves for which all the required large primes already occur.