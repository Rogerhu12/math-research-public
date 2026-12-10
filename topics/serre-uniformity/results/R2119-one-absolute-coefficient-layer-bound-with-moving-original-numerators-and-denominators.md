# One absolute coefficient-layer bound with moving original numerators and denominators

Status: **proved with the explicit original-pole witness hypothesis below; not the full uniformity statement**. Date: 2026-12-10 (UTC).

Let $E/\mathbf Q$ be non-CM, $J=A/D$ in lowest terms, $D>0,\ 0<J<1728$, and assume $(AD,6)=1$. Set

$$
    d=\operatorname{sf}(1728D-A),\qquad d=23\bmod24 .

$$
The congruence on $d$ is an explicit hypothesis here; $A$ need not be a square or a cube. Form the following finite set of positive squarefree divisors:

$$
 \mathcal M(d)=\{m\mid d:\ m=23\bmod24,\quad
                    (m/q)=1\text{ for each prime }q\mid d/m\}.       \tag{1}

$$
A witness for $m$ consists of positive integers $B_m,z_m$ satisfying

$$
            1728B_m-1=mz_m^2,\qquad
        \operatorname{supp}(B_m)\subseteq\operatorname{supp}(D).    \tag{2}

$$

If every $m\in\mathcal M(d)$ has a witness, every genuine nonsplit-normalizer layer $p^h,\ p>37$, of the original curve divides the **same explicit positive integer $H(1)$** and satisfies

$$
                           p^h\le1727^8.                             \tag{3}

$$
This integer and bound are independent of $A,D,d$, the number and size of their prime factors, and the chosen witnesses. If $A$ is an integer cube, every such layer has $h=1$ and

$$
                  p\in\mathcal P=\{103,167,1873,2351,2999,247993,251897\}.
                                                                        \tag{4}

$$
In that case all $p>37$ are surjective whenever $A\chi_{-m}(A)=1\bmod p$ for every $m\in\mathcal M(d)$, $p\in\mathcal P$; one may instead require ordinary reduction of this residue whenever the candidate $p$ is proposed. Here $\chi_{-m}$ is the quadratic character of fundamental discriminant $-m$. The pointwise versions of (3) and (4) require a witness only for the actual field.

## 1. The candidate fields and the original denominator

For any proposed $p>37$ write its actual quotient field $K=\mathbf Q(\sqrt{-m})$. The [directed local comparison and the preceding reciprocal-integer theorem](R2119-all-coefficient-classes-on-the-original-reciprocal-integers-and-a-fixed-numerator-bound.md) apply to find its support without requiring that the numerator be a square. Indeed two and three are units of $J$; the same-invariant good twists have nonzero traces $-1$ and $1$ or $-2$, respectively. Both primes split in $K$, so $m=23\bmod24$. True poles and the coefficient prime are unramified. At a remaining $q\ge5,\ q\ne p$ that ramifies in $K$, a determinant-one exterior inertia element squares to $-I$. The potentially good tame inertia order must be four and the minimal discriminant exponent $3$ or $9$, so $v_q(J-1728)$ is odd and $q\mid d$. Thus $m\mid d$.

For $q\mid d/m,\ q\ne p$, $J$ is a unit at $q$ and $v_q(J-1728)$ is odd. Its nonpole discriminant exponent is an odd multiple of three by the $c_4,c_6$ identities, hence $3$ or $9$. Its faithful order-four inertia generator is internal to the nonsplit Cartan since $K$ is unramified. This is impossible if $p=1\bmod4$. If $p=3\bmod4$, an internal arithmetic Frobenius fixes that generator and an external one inverts it, while tame conjugation raises it to $q$. Hence $\chi_{-m}(q)=(-1/q)$, equivalently $(m/q)=1$. If $q=p$, the coefficient prime is inert and the original $1728$-reduction can be supersingular only at $p=3\bmod4$, giving the same equality directly. Thus $m\in\mathcal M(d)$ in all cases, including when several divisors satisfy (1).

The [full Tate criterion](R35-prime-power-tate-criterion.md) at each genuine pole gives $q=\chi_{-m}(q)\bmod p^h$, according to whether it splits or is inert in $K$. Since $m\mid1728D-A$, $(m,AD)=1$, and two and three split,

$$
   D=\chi_{-m}(D)=\chi_{-m}(A)\pmod {p^h},\qquad
                     J=A\chi_{-m}(A)\pmod {p^h}.                    \tag{5}

$$
These are relations for the original numerator and denominator; separate poles may have opposite signs.

## 2. The fixed norm integer and the exact layers in the cubic branch

Take a witness in (2) for the actual $m$. The two roots $w+w^{-1}=2-1/(432B_m)$ lie in $K$. At every $q\mid B_m$ the two distinct Newton slopes split this quadratic equation over $\mathbf Q_q$. Such $q$ is a genuine pole of $E$ and splits in $K$, giving $B_m=1\bmod p^h$. At all other nonunit places of $w$, those over two and three, its valuations are $\pm4,\pm3$. Consequently the actual twelfth-power ideal character of [R2118 (2)](R2118-full-depth-inertia-and-principal-ideals.md), which takes value one at all genuine pole ideals, gives

$$
  1=a_\xi\bmod p^h,\quad
  a_\xi=432(2-u-u^{-1}),\quad
  u=\xi r_2^{\pm4}r_3^{\pm3},\quad \xi\in\mu_{12}.                 \tag{6}

$$
Here $r_\ell$ is the ratio of the roots of $X^2-a_\ell X+\ell$ for the **original same-invariant good twist** at $\ell=2,3$; $a_2=-1$ and $a_3=1$ or $-2$ according to the original $J\bmod3$. The left side one comes from $1/B_m$; the original $J\bmod p$ is given separately by (5). No representation on a new curve with invariant $1/B_m$ has been substituted.

Precisely, $H(1)$ is the product of the nonzero integers $|N_{\mathbf Q(a_\xi)/\mathbf Q}(1-a_\xi)|$ over both ternary rows, both signs at each prime and all $\xi\in\mu_{12}$. The terms are algebraic integers: for the two Weil roots of norm $\ell$, $r_\ell^{\pm1}$ is the square of one root divided by $\ell$, so $432=2^4 3^3$ clears denominators. All conjugates are real and strictly between 0 and 1728. They lie in the real subfield of $\mathbf Q(\mu_{12},\sqrt{-7},\sqrt{-11})$ or $\mathbf Q(\mu_{12},\sqrt{-7},\sqrt{-2})$, of degree at most eight. The automorphism which inverts just $r_2$, and fixes $\xi,r_3$, exists because only the $-7$ field ramifies at seven. If $u+u^{-1}$ were rational, the automorphism would fix or invert $u$, forcing a nonzero power of $r_2$ or $r_3$ to be a root of unity. This contradicts its nonzero valuations at the two places over its ordinary residue prime. Thus every $a_\xi$ is irrational, and the claimed strict inequalities also follow from the unit absolute values of the conjugates of $u$. Some one norm in this fixed list is divisible by $p^h$, and every such norm is at most $1727^8$. This proves (3). A finite list of putative marks can be checked by multiplication and prime support; their existence for every field without hypothesis (2) is not asserted.

If $A$ is a cube, its valuations at all numerator primes are multiples of three and $v_3J=0$. The [lower-power principal identity](R2119-original-square-shifts-at-every-coefficient-prime-congruent-to-one-modulo-four.md) gives $\xi\in\mu_4$ at the entire attained layer. Write $n=863,\ s_0=r_2^{\pm4}r_3^{\pm3}$, and

$$
      Y=432(s_0+s_0^{-1})
       =-155\pm24\sqrt{77}\quad\text{or}\quad -713\pm30\sqrt{14}.

$$
The sign is already chosen for the actual congruence. If $\xi=1,-1$, $n-Y$ or $n+Y$ itself vanishes modulo $p^h$. If $\xi=i,-i$, squaring the trace gives $n^2+Y^2-4\cdot432^2=0\bmod p^h$. Thus $p^h$ divides the norm of **one** of these three factors in its own row. Their exact rational values are

$$
 \begin{array}{c|rrr}
     77&991972&456912&179995300\\
     14&2471176&9900&243990456964 .
 \end{array}

$$
In each separate entry every prime factor above 37 occurs with exponent one. This follows from the direct factorizations

$$
\begin{array}{lll}
2^2\cdot247993,&2^4 3^2\cdot19\cdot167,&2^2 5^2 31^2\cdot1873,\\
2^3\cdot103\cdot2999,&2^2 3^2 5^2\cdot11,&2^2\cdot103\cdot2351\cdot251897 .
\end{array}

$$
The repeated prime 103 across two entries does not contribute twice to a single attained layer. This proves (4) and $h=1$. The same [fixed public computation](https://github.com/Rogerhu12/math-research-public/actions/runs/48445029261/job/148806296133) gives the traces of $C:y^2=x^3+3\cdot1727x+2\cdot1727^2$, $j(C)=1$, namely $-6,-18,-54,42,6,-505,-443$ in the order of (4). Each is nonzero. Thus (5) excludes any of the seven whose original $J$ equals one modulo $p$; a more general ordinary residue excludes it by the same potential supersingularity criterion.

## 3. Moving both numerator and denominator

Write $P=\prod_{p\in\mathcal P}p$. Choose primes $q_0=1727\bmod10368,\ q_i=1\bmod10368$ for $1\le i\le n$, such that $(q_0/q_i)=-1$ and $(q_i/q_j)=1$ for distinct positive indices. Set $m_0=\prod_{i=0}^n q_i$, $B_0=(m_0+1)/1728$; choose a prime $r=1\bmod\operatorname{lcm}(10368,1728 B_0,m_0)$. Put $d=m_0r$ and $D_0=(d+1)/1728$. All these primes can be chosen by the Chinese remainder theorem, quadratic reciprocity and Dirichlet's theorem. For instance require each new $q_i$ to be one modulo the previous positive-index primes and a nonresidue modulo $q_0$, as well as its residue modulo 10368. All are taken distinct. One has $B_0\mid D_0$; both are one modulo six.

The candidates in (1) are precisely $m_0,d$. The congruence $m=23\bmod24$ requires $q_0$, as every other prime factor of $d$ is one modulo 24. If some $q_i,\ i>0$, were omitted, its symbol $(m/q_i)$ would be $-1$, unchanged if $r$ is present. Only $m_0,d$ remain, and the omitted symbol $(m_0/r)$ for the former is $+1$. For $n=0$ this is simply the four-divisor check on $1,r,m_0,m_0r$. Their witnesses are $B_0,D_0$, respectively, each with $z_m=1$.

For every positive integer $a$ in the progression

$$
               a=1\bmod(10368\,dD_0P)

$$
put

$$
                   A=a^3,\qquad D=(A+d)/1728.                       \tag{7}

$$
Then $D=1\bmod6$, $D_0\mid D$, and $A$ is prime to both six and $D$: a common prime divisor would divide $d$, where $a=1\bmod d$. Thus $J=A/D$ is reduced, $0<J<1728$, and $\operatorname{sf}(1728D-A)=d$. Both witnesses still use only genuine poles. For every candidate $m$, $\chi_{-m}(A)=1$ since $A=1\bmod d$, and $A=1\bmod p$ at every $p\in\mathcal P$. By (4)–(5) and the seven ordinary traces **every $p>37$ is surjective**. The progression admits infinitely many nonsquare $a$ (squares have density zero), giving nonsquare cube numerators; the numerator, the denominator, the number of primes in $m_0$, and the primes themselves can vary without bound.

There is also an integer-progression construction requiring no perfect-power condition on $A$ and no new trace calculation. Let $M$ be the product of the distinct prime factors of $H(1)$ above 37 (empty product one). In the preceding construction choose $q_0,q_i,r=1\bmod M$ as an additional congruence at each step. Then $d=1\bmod M$ and $(10368\,dD_0,M)=1$, since $1728D_0=d+1=2\bmod p$ at each $p\mid M$. Take any positive $A$ with

$$
             A=1\bmod10368\,dD_0,\qquad A=M\bmod M^2,

$$
and $D=(A+d)/1728$. The same reducedness and support verifications apply. Any exceptional $p>37$ must divide $M$ by (3), but $v_pJ=v_pA=1$, contrary to [R294 (294.8)](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md), which requires $v_pJ\ge3$ at any positive coefficient contact. This provides full surjectivity on the indicated progression with unrestricted power shape. The uniform constraint here is (3) conditional on the stated genuine-pole witnesses; the general problem for all non-CM rational curves is open.
