# Many nonzero periods in every regular principal series at the ramified prime

**Theorem (proved).** Let $K$ have negative fundamental discriminant $-D$, let $2,p$ be inert with $p>37$, and let $\theta$ be a primitive cubic ring class character of conductor $pc$ with $(c,2p)=1$. Put $M=Dc^2$, $h_c=\#\operatorname{Pic}(\mathcal O_c)$, and
$$
         N=\left\lfloor\min\left\{\frac{p^{1/4}}{10\sqrt{h_c}},
                                    \frac{p}{2\sqrt M}\right\}\right\rfloor .
$$
For **each** character $\alpha$ of $\mathbf F_p^\times$ with $\alpha^2\ne1$, and even for **either** prescribed Steinberg sign at two, there are at least
$$
                          \max(0,\lfloor(N-1)/2\rfloor)              \tag{1}
$$
distinct normalized weight-two complex newforms $F$ of exact level $2p^2$, trivial central character, inertia pair $\{\alpha,\alpha^{-1}\}$ at $p$, satisfying
$$
                         L(F/K,\theta,1)\ne0 .
$$
In particular each gives [rank zero in the cubic components](R2119-rank-zero-with-common-ramification-in-the-actual-cubic-principal-series.md). If $(p/M)^{1/4}/\sqrt{\log(2M)}$ tends to infinity, (1) is at least a positive absolute constant times this expression, since $h_c\ll\sqrt M\log(2M)$ by the quadratic order class number formula and the elementary periodic bound on the imprimitive Dirichlet $L$-value.

## 1. Markings at the conductor prime

Take the definite quaternion algebra $B$ ramified at $2,\infty$, the Hurwitz maximal order $R$, and an embedding $K\hookrightarrow B$, possible by inertness at two. Identify $R_p$ with $M_2(\mathbf Z_p)$ with $\mathcal O_{K,p}$ acting on its standard lattice (conjugate the embedding if needed). Use maximal compact level away from $p$, and at $p$ take the inverse image of the scalar subgroup under reduction. With trivial central character the finite set of right level classes is
$$
                H\backslash G,\qquad G=\operatorname{PGL}_2(\mathbf F_p),
                             \quad H=R^\times/\{\pm1\}\simeq A_4 .
$$
This follows from class number one of the Hurwitz order and the scalar level. Equivalently the norm-Euclidean property follows by rounding four coordinates to integers, using the half-integer coset at the equality case. The reduction of the order-12 group is faithful for $p>37$. The unramified torus at $p$ gives $T=\mathbf F_{p^2}^\times/\mathbf F_p^\times\subset G$.

For odd $1\le n\le N$ choose $b_n\in\widehat B^\times$ with $b_{n,p}=b_{n,2}=1$ and
$$
            \widehat K\cap b_n\widehat R b_n^{-1}
                                  =\widehat{\mathcal O}_{cn}.
$$
At each odd split-algebra place take the lattice $\mathcal O_{cn,q}$ inside $K_q$ with the multiplication action, using compatible choices at unchanged primes. At two the intersection is already maximal. The stabilizing torus units at the actual level are $\widehat{\mathcal O}_{pcn}^\times$: at $p$ the extra condition is scalar reduction. Write $\theta_n$ for the character pulled to this ring class group from conductor $pc$. In the class module take
$$
            \Theta_n=\sum_{a\in\operatorname{Pic}(\mathcal O_{pcn})}
                           \theta_n(a)^{-1}[a b_n].
$$
The same definition for $n=1$ will be used even if the asserted bound is zero. Central idèles have no effect since the character is anticyclotomic and rational ideals are principal.

Each $\Theta_n$ is in the span of the Hecke translates of $\Theta_1$ away from $2p$. Here are details including primes dividing $c$. At an odd $q\ne p$ use the local lattice tree, with vertex $\mathbf Z_q+q^r\mathcal O_{K,q}$ for $r=v_q(cn)$. When $r=0$ there are $1+\chi_K(q)$ horizontal neighbors corresponding to the prime ideals of norm $q$, and $q-\chi_K(q)$ descending neighbors. When $r>0$ there is one upward and there are $q$ descending neighbors. These counts follow by enumerating lines modulo $q$: at $r=0$ the stable lines are precisely the eigenlines of the quadratic algebra, and at $r>0$ its reduction in this basis is the dual-number algebra with a unique stable line. On the other lines the order units act transitively with stabilizer the next-order units, by the same line model. Consequently in $T_q\Theta_n$ the descending terms sum to $\Theta_{nq}$, using the compatible lattice representatives. All orders with the $p$-factor have just the two global units $\pm1$. Horizontal terms are scalar multiples of $\Theta_n$. When $q\mid n$, upward terms are the size of the fibre of ring classes times $\Theta_{n/q}$. When $q\mid c$ but $q\nmid n$, they sum to zero because $\theta_n$ is nontrivial on the kernel of lowering the $q$-exponent by one, by primitivity at $q$. These statements also follow by grouping the idèles of the sum into cosets of local units at the adjacent order. Induction proves the span assertion.

## 2. Correlation of two angular vectors

Write $\pi=\pi_\alpha$ for the irreducible finite principal series of $G$ with inducing pair $\{\alpha,\alpha^{-1}\}$. Realize it on functions of $z\in\mathbf F_{p^2}^\times$ homogeneous by $\alpha^2$ under rational scalars, with
$$
        \pi(g)v(z)=\alpha(\det g)v(g^{-1}z).
$$
Use the averaged inner product on projective lines. The restriction to $T$ is regular. Let $\chi$ be the nontrivial cubic character coming from $\theta$ on $T$, with inverse convention chosen to match the weighted sum. A unit vector of the corresponding eigenspace is
$$
                     v(z)=\alpha(Nz)\chi(z)^{-1} .
$$
For every $g\notin T$,
$$
              |\langle v,\pi(g)v\rangle|\le 2\sqrt p/(p+1).           \tag{2}
$$
For a reversing normalizer element the coefficient is zero by the distinct inverse characters. Otherwise write $g^{-1}z=az+b\bar z$ with $ab\ne0$ and $N(a)\ne N(b)$. Up to phase the numerator of the coefficient is the sum of $\gamma(a+bu)$ on the norm-one torus, $\gamma=\alpha\circ N\cdot\chi^{-1}$. Parametrize $u=(t-\bar w)/(t-w)$ for $t\in\mathbf P^1(\mathbf F_p)$, $w\notin\mathbf F_p$. Then
$$
                 a+bu=(a+b)(t-r)/(t-w),\qquad
                 r=(aw+b\bar w)/(a+b).
$$
The assumptions give $r\notin\mathbf F_p$ and $r\notin\{w,\bar w\}$. The character of $\mathbf F_p[X]$ sending $P$ to $\gamma(P(r))/\gamma(P(w))$ is primitive modulo the product of the two distinct irreducible quadratics, by the Chinese remainder theorem. It is even because constants cancel. Its $L$-polynomial is $(1-u)(1-\lambda_1u)(1-\lambda_2u)$ with $|\lambda_i|\le\sqrt p$ by Weil's theorem [as stated by Keating–Rudnick, (3.28)–(3.30)](https://arxiv.org/pdf/1204.0708#page=9). The linear coefficient plus the infinity contribution one gives $-\lambda_1-\lambda_2$. This proves (2) uniformly in $\alpha$.

## 3. Counting the actual oriented summands

For $n>1$ the fibre over $\operatorname{Pic}(\mathcal O_{cn})$ of the marking class group at conductor $pcn$ is a free $T$-orbit, since the units at $cn$ are $\{\pm1\}$. Write $a b_n=\gamma_a r_a$ with $\gamma_a\in B^\times$, $r_a\in\widehat R^\times$, and $g_a=r_{a,p}\bmod p$ projectively. The associated optimal embedding is $\iota_a=\gamma_a^{-1}\iota\gamma_a$, of conductor $cn$, with reduction at $p$ conjugated by $g_a$ since $a_p$ centralizes $K_p$. Under the finite Fourier map $[Hg]\mapsto P_H\pi(g)$ with $P_H=|H|^{-1}\sum_{h\in H}\pi(h)$, summing the $p$-fibre gives
$$
              (p+1) W_n v^*,\qquad
                W_n=\sum_{a\in\operatorname{Pic}(\mathcal O_{cn})}
                            e_a P_H\pi(g_a)v,\qquad |e_a|=1 .
$$
Indeed the weighted torus projector has rank one. This computes the multiplicity-space vector, without an independence hypothesis on the original level classes.

We may simultaneously include the translates by the uniformizer at two, denoted $U_2$. At this maximal local level $U_2^2$ is central and it commutes with the $p$-action and all the Hecke operators used above. For these translates replace $b_{n,2}$ by the uniformizer. The two lists have opposite residue embeddings at two: on the unramified quadratic residue field in the division algebra a uniformizer induces Frobenius, whereas units act trivially.

Suppose $g_a^{-1}h g_b\in T$ for $h\in H$, with levels $m,n$. The two embeddings after conjugation by $h$ agree modulo $p$ with orientation. Write $\omega=(1+\sqrt{-D})/2$ and let $x,y$ be the images in $R$ of $cm\omega,cn\omega$ in these two embeddings. Then $nx-my\in pR_p$, and
$$
          0\le\frac{\operatorname{nrd}(nx-my)}{mn}
            =2mn c^2 N\omega-\operatorname{trd}(x\bar y)
            \le Mmn < p^2.
$$
The bound is the squared norm estimate on the difference of the trace-free parts, each of length $cmn\sqrt D/2$ before dividing the square by $mn$. The middle integer is divisible by $p^2$. Hence the embeddings coincide globally, forcing $m=n$ by optimality and the same choice at two. For the same list a global identification by $h$ implies $\gamma_a h\gamma_b^{-1}\in K^\times$ and the idèles differ by this element times a unit of the base order, by the displayed decompositions and the intersection defining $b_n$. Thus their classes are identical. The remaining stabilizer is $\mathcal O_{cn}^\times/\{\pm1\}=1$. This proves there is only the identity contribution on the diagonal for the indices $n>1$ being counted.

## 4. Positivity and central values

Let $U_n'=h_{cn}$ be the number of terms before averaging. For every linear combination of the two lists of vectors, indexed by $i=(n,\pm)$ with $\pm$ denoting the two orientations, the squared norm is bounded below by
$$
      \left(\frac1{12}-\frac{2\sqrt p}{p+1}\sum_i U_{n(i)}'\right)
                           \sum_i U_{n(i)}'|\lambda_i|^2 .
$$
Indeed expansion of $P_H$ gives the identity contribution $1/12$ from each summand and (2) applies to every other term. Cauchy bounds the squared weighted sum of absolute coefficients. The ring class number formula gives $h_{cn}\le h_c \sigma_1(n)$, so the sum in parentheses after the correlation factor is estimated using
$$
              \sum_i U_{n(i)}'\le 2\zeta(2) h_c N^2
                                   \le (2\zeta(2)/100)\sqrt p .
$$
The coefficient is strictly positive. Thus the $W_n$ for odd $3\le n\le N$ are independent even after projecting all of them by either $(1\pm U_2)/2$.

Finally apply the ordinary definite quaternionic spectral decomposition, [Jacquet–Langlands and Waldspurger's toric period theorem](https://www.numdam.org/item/CM_1985__54_2_173_0/). One-dimensional automorphic characters cannot support $\pi_\alpha$. At two the maximal-order invariants transfer to unramified twists of Steinberg with the two uniformizer signs giving the two Atkin–Lehner signs up to a fixed sign. At $p$ the regular finite principal series forces a principal series with the indicated distinct tame inducing characters, each of conductor one, and occurs with multiplicity one in the principal congruence invariants. This also follows by local newform theory: the finite split torus fixes one line in the type, and its inverse image is conjugate to $K_0(p^2)$; the distinct characters in its Borel model specify the tame principal series, excluding scalar and cuspidal types. All remaining finite places are spherical. Thus each normalized system contributes one dimension in the multiplicity space by multiplicity one.

The period paired against $\Theta_1$ is the toric integral at the translate $b_1$ up to a nonzero measure factor, since its stabilizing torus units are precisely those of conductor $pc$. The Hecke-span inclusion of §1 and independence therefore force at least (1) different systems in each sign with nonzero period already at $\Theta_1$. Waldspurger gives the stated nonvanishing on each. The inversion convention does not affect the induced representation. All independence used here is over characteristic zero.
