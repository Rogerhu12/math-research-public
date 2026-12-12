# R2699 — Many large split prime divisors of each genuine angular lift on density-one exterior avoidance subrays

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-many-large-split-prime-divisors-of-each-genuine-angular-lift-on-density-one-exterior-avoidance-subrays.md)。以下保留全部证明正文。

# Many large split prime divisors of each genuine angular lift on density-one exterior avoidance subrays

Take the original integer angular table of the coefficient-$225$ curve, and the actual norm-one lift $W_q$ of its squared residue $Z_q^2$ from [the complete lift](../notes/2026-12-12-removing-the-six-fifth-place-neighbors-and-cancelling-half-the-height-of-the-complete-angular-lift.md), in the application with $g=1$. Write $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K$, and $M=720$. Use the strong ray $\pi\equiv1\bmod M\mathcal O$ for a generator of a prime over $q$. There are fixed positive constants $a<b<1$ and an integer $D\ne0$ with the following property.

Prescribe $q\equiv u\bmod H$ for any fixed $H$ prime to $30$ with $(u,H)=1$. Within the strong ray and this progression there is a fixed positive-density Chebotarev subfamily on which, outside a relative density-zero set,
$$
 \#\{\ell\ {\rm split\ prime}: aq<\ell<bq,\
            v_{\mathfrak l}(W_q)=D\ {\rm for\ some}\ \mathfrak l\mid\ell\}
                         \gg_H q/(\log q)^2.                        \tag{1}
$$
The implied constant can also depend on the fixed residue prescription. The same $D,a,b$ work for all these progressions, including simultaneous exterior avoidance conditions. Consequently $h(W_q)\gg_H q/\log q$ there. In particular the actual lifts have infinite multiplicative rank even after any of the indicated restrictions. There is a single infinite sequence of them in each such progression which is linearly independent modulo $t$th powers in $K^\times$ for every prime $t\nmid D$.

The lower bound concerns valuations of the **original prime-index lift**, as opposed to introducing a composite norm index in order to produce a distinguished exterior divisor. The seed in the proof comes from the previously established nontrivial angular order at the fixed study prime $89$.

## Extracting a nonzero finite weight before changing primes

By [the eighty-nine marker, §2](../notes/2026-12-11-one-fixed-marker-at-eighty-nine-and-a-primitive-integer-numerator-at-every-depth-on-a-positive-density-semigroup.md), there is a good split $q_0$ on the strong ray with $89\mid\operatorname{ord}(Z_{q_0})$. Therefore $W_{q_0}$ is not a root of unity, since its reduction in $\mathbf F_{q_0}^\times/\mu_6$ is $Z_{q_0}^2$. It is a norm-one element and a unit above $q_0$, so $v_{\mathfrak l_0}W_{q_0}\ne0$ for an exterior split prime $\ell_0\ne q_0$. The old primes $2,3,5$ are inert or ramified. Choose a generator $\rho_0$ of $\mathfrak l_0$.

Freeze the original old table at $\pi\equiv1\bmod M$. Write $w(A,B)$ in the matrix coordinates with $W_q$ obtained by taking the product of $(A\bar B)/(\bar A B)$ raised to that integer weight, one factor per nonaxial line. Interchanging the slope convention inverts the product and all the following signed valuations together. Summing instead over all norm-$q$ matrices counts each line twelve times. For $v\in\mathcal O$ prime to $M$ put
$$
 d(v;m,n)=\sum_{\substack{N t=m\\N z=n}}
    \big\{w(vt,z)-w(\bar v t,z)-w(z,vt)+w(z,\bar v t)\big\}.
$$
Only $v\bmod M$ and the two ordinary norms enter this number. Writing each valuation as a sum of its divisibility shells gives
$$
 12\,v_{\mathfrak l_0}W_{q_0}=
    \sum_{\substack{k,m,n\ge1\\m\ell_0^k+n=q_0}}d(\rho_0^k;m,n).
                                                                    \tag{2}
$$
Indeed the first difference counts $A$ divisible by $\rho_0^k$ or $\bar\rho_0^k$ and the second the corresponding occurrences in $B$. A coordinate zero occurs only on an omitted axis; the other coordinate there has norm $q_0$ and supplies no exterior divisor. Select once and for all a nonzero summand of (2). Denote its indices by $k,m,n$, and its value by $d_0$. Then $(m,n)=1$, since their sum with the indicated multiplier is the prime $q_0$ and both are smaller than $q_0$.

## Three prime indices and isolation of one shell

We require
$$
                           q=m\ell+nr                                \tag{3}
$$
with all three entries prime. Prescribe a generator $\rho$ of a prime over $\ell$ congruent to $\rho_0^k\bmod M$, and require both $q$ and $r$ to split completely in the ray class field of $M\mathcal O$ over $K$. This field is Galois over $\mathbf Q$, since the modulus is conjugation-stable. The condition on $\ell$ is the rational conjugacy class of the $k$th power of the oriented Artin element of $\ell_0$. One of the two prime ideals over such an $\ell$ has the specified generator by class number one. Both primes over $r$ admit generators congruent to one. Fix an interval
$$
              1/(m+1)<a<b<1/m,\qquad aq<\ell<bq .
$$
Thus $r\asymp q$, and $j\ell$ is larger than $q$ whenever $j>m$. For every $1\le j<m$, choose a distinct inert prime $s_j$ outside all fixed moduli, not dividing $jmn(m-j)$. Impose $v_{s_j}(q-j\ell)=1$. Since an Eisenstein norm has even valuation at an inert prime, $q-j\ell$ then has no representation by any nonzero $z$.

For the resulting large triples $\ell^2>q$ and the only possible contribution to $12v_{\mathfrak l}W_q$ is $d(\rho;m,nr)$. As $r\nmid n$, all elements of norm $nr$ are obtained disjointly by multiplying the elements of norm $n$ by either one of the two chosen generators over $r$. Both generators are one modulo the old modulus. We get the exact value
$$
                     12v_{\mathfrak l}W_q=2d_0,\qquad D=d_0/6\ne0. \tag{4}
$$
The construction below gives actual triples and so in particular $D$ is an integer. This calculation uses the full signed valuation, with every competing norm shell excluded.

## Compatible local classes

Take a fixed integer $B$ containing all primes of $mnH$, the old cyclotomic conductor of the maximal abelian subfield of the ray class field over $\mathbf Q$, the old primes, and the $s_j$. Include all required prime powers, in particular $s_j^2$. We choose residues for $\ell_*,r_*$ and put $q_*=m\ell_*+nr_*$. At the old cyclotomic modulus use $\ell_0^k,1,q_0$ for $\ell_*,r_*,q_*$, respectively. The last is indeed the indicated integer combination, and the three residues induce the prescribed Artin elements on the abelian subfield. These residues are units there. The abelian conductor is supported at $2,3,5$.

At every other prime power in $B$, fix a unit residue for $q_*$, respecting the given exterior congruence. One can solve (3) with $\ell_*,r_*$ both units locally: if the prime divides one coefficient the other is invertible by $(m,n)=1$; otherwise one excludes at most two residues for $\ell_*$, and these primes are bigger than three. At $s_j$ specifically choose $\ell_*=q_*/j\bmod s_j$ and then a lift for which $q_*-j\ell_*$ has exact valuation one. The resulting $r_*=(q_*-m\ell_*)/n$ is a unit there because $s_j\nmid m-j$. At old primes powers beyond the abelian modulus one may retain the initial local triple. Chinese remaindering gives integer choices with these properties. We can and do take $B$ divisible by every prime dividing $mn$. For the subsequent counting restrict to
$$
   q=q_*+nB t,\qquad \ell_i=\ell_*+nB x_i,\qquad
                  r_i=r_*+B(t-mx_i).                               \tag{5}
$$
These satisfy all chosen local conditions. The base family for $q$ is the intersection of this one progression with complete splitting in the old ray field; it has positive density because its cyclotomic restriction is compatible on the maximal abelian subfield. The rational modulus $nB$ has the same prime support as $B$.

## The conditional second moment over prime $q$

Put $X\le q\le2X$. Let $R(q)$ sum $\log\ell\log r$ over the pairs from (5) with $aq<\ell<bq$ and the stated prime and Frobenius conditions. There exists $c_1>0$ such that, on the base family,
$$
  \frac{\sum_{q}\log q\,\bigl(R(q)/q-c_1\bigr)^2}
                  {\sum_q\log q}\longrightarrow 0.                 \tag{6}
$$
We give the factorization of both conditional moments, since just counting triples would only give a positive proportion of the primes in the base family.

Apply [Frei, König and Tinková, Theorem 1.4](https://arxiv.org/abs/2408.17441) for respectively zero, one and two extra pairs. With $j$ pairs there are $1+2j$ affine-linear forms in the $1+j$ independent parameters $t,x_1,\ldots,x_j$. No two have proportional linear parts as $m,n>0$. The archimedean domain $X\le q\le2X$, $aq<\ell_i<bq$ is bounded after rescaling and convex, and imposes $r_i\asymp X$. The theorem is unconditional for the Chebotarev von Mangoldt weights. Prime powers in the count may be discarded, as each linear form has $O(\sqrt X\log X)$ such values in the range and fixing one value leaves $O(X^j)$ parameter tuples; logarithmic weights do not affect negligibility. The cases where two pairs coincide are likewise negligible, or may be included in the uncentered square.

At a prime $v\nmid B$ all coefficients $nB,m,B$ are units. Conditional on $q\ne0\bmod v$, each variable $\ell_i$ must avoid exactly $0$ and $q/m$, independently of the other variables, for $\ell_i,r_i$ both to be units. After normalizing the individual prime densities the Euler factor is
$$
             \left(\frac{1-2/v}{(1-1/v)^2}\right)^j.
$$
The product converges to a positive number for a single pair. At primes dividing $B$ all the indicated residues are fixed units. The local factor there is a fixed positive factor for the base times the same positive pair factor to the $j$th power. The extra Frobenius factors also multiply separately for each linear form: in Theorem 1.4 the coupling is through residues in the maximal abelian subextensions, which have been fixed on the base and on every pair by $B$. The conditional factors for the specified conjugacy classes are strictly positive and identical for each added pair. Thus the arithmetic constants for $j=0,1,2$ have the form $C_0 C_1^j$, $C_0,C_1>0$.

In parameter coordinates the length for each $x_i$ at fixed $q$ is $(b-a)q/(nB)$. Weight the result by $q^{-j}$, justified by partial summation on the fixed dyadic interval or approximation by fixed step functions. The archimedean factor now has the same multiplicative pattern. Dividing by the base prime mass therefore gives the three limiting moments $1,c_1,c_1^2$ for $R(q)/q$, proving (6). On a relative density-one subset $R(q)\gg q$. Since $r$ is determined by $q,\ell$ and all three sizes are comparable, there are $\gg q/\log^2q$ distinct exterior primes in (4). This proves (1).

Finally a conjugate pair of valuations $\pm D$ at a split prime $\ell$ contributes $|D|\log\ell/2$ to the absolute logarithmic height. This proves the lower bound. Choose inductively increasing eligible $q$ so that the interval $(aq,bq)$ lies above the entire prime support of every previously chosen lift. Each new lift has a valuation equal to $D$ at a prime where all earlier valuations vanish. A linear dependence modulo $t$th powers at a prime $t\nmid D$ is impossible by applying a fresh valuation at the largest index and proceeding downwards. This gives the claimed simultaneous independence and infinite global multiplicative rank. The argument distinguishes the global lifts from roots of unity on the indicated avoidance subrays. Whether the actual reductions at their **own** $q$ have unbounded prime support of their orders remains open.
