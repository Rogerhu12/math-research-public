# A fixed seven-adic obstruction for the odd part of the original 1728 contact

Let $E/\mathbf Q$ be non-CM, $j(E)=m/n$ in lowest terms, $n>0$, and put $S=m-1728n$. Suppose $7\nmid S$. If every odd prime $q$ such that $v_q(S)$ is odd satisfies
$$
                            \left(\frac q7\right)=1,                 \tag{1}
$$
then $\rho_{E,p}$ is surjective for **every prime $p>37$**. This gives an absolute conclusion for arbitrary rational denominators, signs of $S$, and original Cartan quotient fields. Condition (1) is also equivalent to $|S|$ being an integral norm from $\mathbf Q(\sqrt{-7})$ under the displayed assumption on seven. In particular one can give the certificate without factoring $S$ by writing
$$
                  |m-1728n|=u^2+uv+2v^2,\qquad 7\nmid m-1728n .
$$
Here $u,v$ are integers; they need not be coprime.

## The quotient at seven

For $p>37$ an exceptional curve over $\mathbf Q$ has image contained in a nonsplit Cartan normalizer by the usual large-prime reduction. The quotient character is the nontrivial character of an imaginary quadratic field $K=\mathbf Q(\sqrt{-d})$, with $d>0$ squarefree. Complex conjugation has order two and determinant $-1$, so cannot be a scalar in the cyclic Cartan. Every odd prime $q\mid d$ satisfies $v_q(j-1728)>0$ odd; in particular it divides $S$ to odd order. This uses the potentially multiplicative scalar inertia at genuine poles, no ramification of $K$ at $p$, and the odd ramification inclusion in the two-division sign. An independent direct statement of the precise support and the character is [Zywina, *On the surjectivity of mod ℓ representations associated to elliptic curves*, Lemmas 2.3 and 2.5, pp. 6–8](https://pi.math.cornell.edu/~zywina/papers/EffectiveModl.pdf#page=6).

Since $(2/7)=+1$ and $(-1/7)=-1$, condition (1) gives
$$
                       7\nmid d,\qquad \chi_K(7)=(-d/7)=-1.        \tag{2}
$$
In particular no specification of the original dyadic inertia, or of the local field at three, is needed. For odd $q\ne7$, reciprocity gives $(q/7)=(-7/q)$. Two splits in $\mathbf Q(\sqrt{-7})$ and the field has class number one (the imaginary quadratic Minkowski bound is $2\sqrt7/\pi<2$). The prime ideal factorization of a norm proves the stated equivalence, since each inert prime occurs to even valuation and each split prime is the norm of an algebraic integer. The integral norm in the basis $1,(1+\sqrt{-7})/2$ is the displayed binary form.

If $7\mid n$, the original Tate denominator condition gives $7\equiv\pm1\bmod p$, which already excludes every $p>37$. Assume $7\nmid n$. Since $7\nmid S$, the original $j$ is integral at seven and has reduction different from $1728$. Over $\mathbf Q_7$ take an integral minimal short model with coefficients $A_0,B_0$, and let $\delta=v_7\Delta$. Both $3v_7(A_0)\ge\delta$ and $2v_7(B_0)\ge\delta$, from the integrality of $j$ and $j-1728$. Put $g=(12,\delta)$ and pass to the totally ramified extension obtained by adjoining $7^{1/(12/g)}$. With $u=7^{\delta/12}$ the scaled coefficients $A_0/u^4,B_0/u^6$ are integral and the discriminant is a unit. For $\delta=0$ use the original model. Its good special fiber has the **same residue field $\mathbf F_7$**. On this model the coefficient $b$ of degree zero is nonzero modulo seven by $j\ne1728$ there. The Hasse coefficient
$$
                     [X^6](X^3+aX+b)^3=3b\qquad\text{in }\mathbf F_7
$$
is nonzero, including when the reduced $j$ is zero. Thus the integer Frobenius trace $a_7$ is nonzero and $|a_7|\le2\sqrt7$. Any arithmetic Frobenius lift in this good-reduction extension still evaluates to $-1$ under $\chi_K$, by (2) and residue degree one. Its trace on $E[p]$ vanishes because it is outside the Cartan. This forces $p\mid a_7$ and gives the contradiction.

## What is required of common factors of an arbitrary short model

Let $E:y^2=x^3+Ax+B$ have integral short coefficients; no primitivity or minimality condition is imposed. For $q\ge5$, set $a=v_q(A)$ and $b=v_q(B)$. The exact positive-contact test is
$$
        v_q(S)\ \text{odd}
         \quad\Longleftrightarrow\quad
                       3a<2b\quad\hbox{and}\quad a\ \text{odd}.     \tag{3}
$$
Indeed $j-1728=-1728\cdot27B^2/(4A^3+27B^2)$. If $3a<2b$, its valuation is $2b-3a>0$. If $3a>2b$ its valuation is zero, and in the equality case it is nonpositive. For a reduced rational invariant, $v_q(S)$ equals the positive part of $v_q(j-1728)$. Thus (3) also holds for models with arbitrarily large common powers and is unchanged by a quadratic twist or a rational scaling.

Consequently, assume $3\nmid A$, $7\nmid B$, and $(q/7)=1$ for each $q\ge5$ detected by (3). Then all $p>37$ give surjective image. In fact at three the denominator $4A^3+27B^2$ is a unit, so the numerator of $j-1728$ has valuation $6+2v_3(B)$, and $7\nmid B$ ensures $7\nmid S$ even if seven divides the reduced denominator of $j$. Primes dividing one coefficient only, and common primes of all other valuation types, impose no restrictions here. For example, one can take
$$
          A=U^2V,\qquad B=UW
$$
with positive pairwise coprime integers $U,V,W$, $3\nmid UV$, $7\nmid UW$. At each common prime of these coefficients one has $(a,b)=(2v_q U,v_q U)$, hence $3a>2b$. This gives all $p>37$ for every non-CM member. The coefficients $U,V,W$ are unbounded. For squarefree $U$ the common valuation pair $(2,1)$ at its prime factors cannot be removed from an integral short equation by any quadratic twist and rational rescaling: these change the pair by $(2k,3k)$, and $k<0$ makes the second valuation negative. Thus this example includes genuinely nonprimitive twist classes. The full criterion (3) also allows arbitrarily many common primes of the detected type when they split in $\mathbf Q(\sqrt{-7})$.

For a version with a prescribed ordinary place, let $\ell\ge5$ be prime, $\ell\equiv7\bmod8$, $\ell\nmid S$, and suppose $(q/\ell)=1$ for every odd $q$ of odd valuation in $S$. Then each actual $K$ is inert at $\ell$. If $\ell\mid n$, the necessary Tate congruence is $\ell\equiv-1\bmod p$ (an outside normalizer matrix has trace zero and the Tate eigenvalues are $\pm1,\pm\ell$ with the same sign). If $\ell\nmid n$ and $j\bmod\ell$ is ordinary, one obtains a common totally ramified good model of residue degree one as above. Every exceptional $p\ne\ell$ divides the same nonzero integer $a_\ell$; also $p=\ell>37$ is excluded by the necessary potentially supersingular reduction at the exceptional prime. More precisely, each attained nonsplit normalizer layer for $p\ne\ell$ divides that trace: a Frobenius lift remains in the outside coset since the quotient agrees after reduction, and multiplication followed by conjugation on the unramified quadratic ring has exact trace zero at every level. The Tate alternative gives divisibility of $\ell+1$ at each such layer. This last observation does not require comparing CM characters above their residual level.

The support of the quadratic quotient and the binary linear-system method are Zywina's; the role of seven here is to give one unconditional obstruction in terms of the original numerator, including additive ordinary reduction at $7$ and every common-factor pattern in (3). R2051 instead uses prescribed odd primes $3\bmod4$ in the square class and Gaussian coordinates at additional positive contacts. R1329 concerns the specific common field $k=K=\mathbf Q(\sqrt{-7})$ or $\mathbf Q(\sqrt{-2})$. The present theorem allows arbitrarily many ramification candidates, with no prescribed Cartan or two-division field. The cases where some odd $q$ with $(q/7)=-1$ occurs in $S$ to odd order, or where $7\mid S$, remain outside this seven-adic criterion.

## The exact finite sign condition and why ordinary test places must vary

Let $\mathcal T$ be a fixed finite set of odd primes not dividing $S$ at which the original curve acquires ordinary good reduction over an extension of residue degree one. For an exceptional $p$ larger than all the Hasse trace bounds in $\mathcal T$ and different from these primes, write $d=2^{e_2}\prod_{q\in\mathcal R}q^{e_q}$, with $\mathcal R=\{q\text{ odd}:v_q(S)\text{ odd}\}$. The unknown exponents are in $\mathbf F_2$. Writing $[u:\ell]=0$ or $1$ according as a unit $u$ is a square or nonsquare modulo $\ell$, the exact ordinary-place sign constraints are
$$
          e_2[2:\ell]+\sum_{q\in\mathcal R} e_q[q:\ell]
                          =[-1:\ell]\qquad(\ell\in\mathcal T).       \tag{4}
$$
The original allowed dyadic classes further restrict $d$, and an actual field must be inert at its exceptional prime. For the single place $\ell=7$, equation (1) makes the corresponding row in (4) zero with right side one. Solvability of (4) concerns just these signs.

In fact no fixed finite set of ordinary test places can suffice for all original rational invariants. Enlarge the list to include $2,3$. By Dirichlet choose primes $r\equiv7\bmod8$ and $r\equiv-1\bmod\ell$ for each odd $\ell$ on the list. Take
$$
                  J=1728-r t^2,\qquad t\text{ odd},\quad r\nmid t .
$$
At two this is a unit and the required actual quotient, if any, must split by R20. The only possible imaginary quadratic field with this splitting and odd ramification support in $\{r\}$ is $K=\mathbf Q(\sqrt{-r})$. Indeed an even defining radicand ramifies at two and $\mathbf Q(i)$ does also. The two-division sign field for these curves is this same field since $[J-1728]=[-r]$. Every designated odd $\ell$ splits in $K$.

One can make all the designated original reductions ordinary simultaneously. At $2,3$ a unit $t$ gives a unit $J$ and ordinary reduction after potential good reduction. At $\ell\ge5$, nonzero values of $t$ give $(\ell-1)/2$ possible $J$ in the residue field. There are at most $(\ell-1)/12+2$ geometric supersingular $j$-values: the Legendre Hasse polynomial has degree $(\ell-1)/2$ and the Legendre map has six distinct parameters away from $0,1728$. The latter bound is strictly smaller than $(\ell-1)/2$ for $\ell\ge7$. At $5$ only $j=0$ is supersingular, as follows from $[X^4](X^3+aX+b)^2=2a$. Choose the resulting $t$ by the Chinese remainder theorem. These choices give infinitely many distinct rational $J$ and all but finitely many are non-CM. Thus every prescribed ordinary place can be genuinely ordinary and every row in (4) simultaneously satisfied by the unique quadratic candidate.

There is even an arbitrarily large candidate prime compatible with this calculation. Choose $p\equiv47\bmod84$ prime outside the fixed list, and in the choice of $r$ also impose $r\equiv1\bmod p$. Then $p$ is inert in $K$, the necessary R15 sign $(-p/r)=1$ holds by reciprocity, and $(-7/p)=-1$ as required by the ordinary dyadic row. Impose $p^2\mid t$ along with the previous congruences. Then $J$ is integral, $v_p(J-1728)\ge4$ is even, and $p\equiv3\bmod4$ gives the supersingular reduction at $j=1728$ and satisfies the valuation test of R294. This construction establishes a limitation of (4), even supplemented by the indicated local constraints. It supplies no assertion that any of these candidate primes is exceptional. For a uniform proof by this approach, it remains to control an ordinary Frobenius outside the surviving Cartan for probes allowed to vary with $E$ and $p$.
