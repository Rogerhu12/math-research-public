# A Gaussian factor forces the full order into the index or a short signed index with all its bad contacts

Use [the aligned three and four rows](R2119-five-residue-classes-in-the-pell-sequence-for-the-aligned-integral-three-and-four-markings.md) with $n_0=1,-2$, an actual prime $p$ sufficiently large and $K=D=K_3$. Put
$$
 \epsilon=2+\sqrt3,\quad \epsilon^j=A_j+B_j\sqrt3,\quad
 v=(n-1)/3,\quad v_0=(n_0-1)/3,\quad
 m=|n-n_0|,\quad R=\operatorname{ord}_p\epsilon,\quad H=\log|J|.
$$
The integer $v$ has the same parity as $v_0$. Define
$$
 \alpha_j=\begin{cases}
         B_{j+1}+\mathrm i B_j& 2\mid j,\\
         B_j-\mathrm i B_{j+1}& 2\nmid j,
       \end{cases}
       \qquad N_j=B_j^2+B_{j+1}^2.
$$

**Theorem.** If $p\equiv1\bmod4$ then
$$
                      R\mid 2m/3,\qquad H\gg p\log R .              \tag{1}
$$
In particular the two rows at height $H\le c p\log R$ require $p\equiv3\bmod4$ for an absolute $c>0$.

For an absolute sufficiently small $c'>0$, if $H\le c'p\log\log p$ there is an integer $j$ of the same parity as $v$, satisfying
$$
    0<|j-v_0|\ll H/p,\qquad
    v\equiv j\bmod R,\quad pN_j\mid B_{v-j}.                         \tag{2}
$$
Moreover the part of $\alpha_v$ supported on primes whose Gaussian generators cannot be chosen in $\mathbf Z+4p\mathbf Z[\mathrm i]$ is exactly $\alpha_j$ up to sign with the natural orientation of §2. This improves the exponential bound on the smaller index in this range to a linear one.

## 1. The Gaussian factor

Write $x+w\sqrt3=(1+\sqrt3)\epsilon^n$, $s=x-1$, $Q(s)=s^2(s-1)^2-6s+9$. The identity
$$
                 w=3(A_v+B_v)N_v                                  \tag{3}
$$
follows by multiplying $(5+3\sqrt3)(A_v+B_v\sqrt3)^3$ and using $B_{v+1}=A_v+2B_v$ and $A_v^2-3B_v^2=1$. Consecutive $B$'s are coprime by this last norm identity. Also $B_j$ is odd at odd $j$ and divisible by four at even $j$ by $\epsilon^2\equiv-1\bmod4$. Thus $\alpha_j$ is primitive in its two coordinates with odd real coordinate and imaginary coordinate divisible by four.

If $q\mid N_v$, then $q$ is odd and $-1$ is a square modulo $q$ by primitivity. Also $x^2\equiv-2\bmod q$ by (3) and the Pell equation. Hence $q\equiv1\bmod8$. In the residue field
$$
                 -3Q(s)=9(1+2x)=-9(1-x)^2\ne0 ,
$$
so $q$ splits in the actual $K=D$ by its class $[-3Q(s)]$. In particular $q\ne p$. From the factorization of $J-1728$ in the aligned calculation, $(s+1)^2+2=3w^2$ is a factor over the integers, giving $v_q(J-1728)\ge2v_q(N_v)$.

The special invariant is $1728$ at a split Gaussian prime. A degree-one Frobenius lift acts on prime-to-$q$ torsion of the ordinary geometric reduction by an endomorphism $\pi=a+b\mathrm i$ of degree $q$, including any geometric automorphism in the descent, as in [the oriented factor calculation, §3](R2119-an-oriented-cyclotomic-factor-of-positive-height-forced-into-a-cm-order-at-the-eight-marking.md). The maximal Gaussian order acts by the order-four automorphism. In particular this description holds for the same lift on both $2$-torsion and $p$-torsion.

We have $4\mid b$. Indeed if $b$ were odd, $a$ would be even and $\pi$ modulo two would act as $\mathrm i$. This is a nonidentity involution on $2$-torsion since an endomorphism killing that torsion is divisible by $[2]$ and $\mathrm i-1$ has degree two. It is therefore a transposition, contrary to splitting in $D$. Thus $b$ is even, and $q=a^2+b^2\equiv1\bmod8$ forces $4\mid b$.

For $p\equiv1\bmod4$ the action of $\pi$ on $p$-torsion lies in a split Cartan by the Gaussian multiplication and in the marked nonsplit Cartan by splitting in $K$. Thus it is scalar. Factoring through $[p]$ after subtracting a scalar gives $p\mid b$.

## 2. The oriented factorization

Call $q\mid N_v$ bad if its Gaussian primes have no generator in $\mathbf Z+4p\mathbf Z[\mathrm i]$. The preceding proof excludes all bad primes when $p\equiv1\bmod4$. In general
$$
             \sum_{q\ {\rm bad}}v_q(N_v)\log q\ll H/p.               \tag{4}
$$
Indeed at such a prime $\pi$ is nonscalar modulo $p$ by $4\mid b$. Its centralizer is the marked Cartan algebra, so the special $\mathrm i$ belongs to that algebra on $p$-torsion. Over a field of good reduction use an integral short equation of unit discriminant. Its constant term has normalized valuation $v_q(J-1728)/2$ by the $c_6$ identity. Removing that term transports the automorphism to the original model to that depth, with the same marked action by étaleness. One of the two signs gives the prescribed marked square root of $-1$. The [rectangular torsion determinant, equation (1)](R2119-a-rectangular-torsion-determinant-for-every-marked-small-quadratic-direction.md) and the integral lower bound $H\gg p$ prove (4).

Factor $\alpha_v=\xi\eta$ by taking in $\xi$ precisely the nonbad primes with their full multiplicities and generators in $\mathbf Z+4p\mathbf Z[\mathrm i]$, using conjugation as necessary. This choice is unique up to sign since a generator has odd norm and multiplying by $\mathrm i$ cannot preserve the order condition. Thus $\eta$ is primitive and
$$
                  \log|\eta|\ll H/p .
$$
In the absence of bad primes $\eta$ is a unit, necessarily a sign by the parity of the coordinates of $\alpha_v$ and $\xi$. For $p\equiv1\bmod4$ it follows that $p\mid B_v$ when $v$ is even and $p\mid B_{v+1}$ otherwise. Since $v_0=0,-1$ in these respective cases, $\epsilon^{2(v-v_0)}=1\bmod p$. This gives $R\mid2m/3$ and (1) now follows from [the full-order gcd estimate](R2119-the-full-pell-order-and-a-small-signed-index-at-the-coefficient-prime-on-all-thirteen-rows.md).

## 3. A second use of the small index

We have $R\gg\log p$ since $p$ divides the nonzero norm of $\epsilon^R-1$. For $H\le c'p\log\log p$ apply [the small-index factorization](R2119-the-full-pell-order-and-a-small-signed-index-at-the-coefficient-prime-on-all-thirteen-rows.md) with $c'$ small. Write $m=C L$ there, using $C$ for the small factor to avoid confusion with the Pell coefficients. Thus $12\mid C$, $\log C\ll H/p$ and $L\equiv\pm1\bmod R/\gcd(R,2)$. Choose
$$
             j=v_0\pm C/3,\qquad v\equiv j\bmod R .
$$
This is possible since $C/3$ is even. Then $j$ and $v$ have the same parity, so $\alpha_j\equiv\alpha_v\bmod p$.

The coordinate determinant of $\eta$ and $\alpha_j$ is divisible by $p$ since $\xi$ is scalar modulo $p$ and prime to $p$. On shrinking $c'$ we have $C\ll(\log p)^{1/2}$, whence
$$
        |\eta|\,|\alpha_j|\le \exp(O(H/p+C))=o(p).
$$
Thus the determinant vanishes. Both pairs of integer coordinates are primitive, so $\eta=\pm\alpha_j$. This gives $|j-v_0|\ll 1+\log|\eta|\ll H/p$ by the explicit Pell growth. The coordinate determinant of $\alpha_v,\alpha_j$ is now divisible by $pN_j$, since their quotient is $\pm\xi$. For equal parities this determinant is $B_{v-j}$ up to sign by $B_{v+1}=A_v+2B_v$. This proves (2).
