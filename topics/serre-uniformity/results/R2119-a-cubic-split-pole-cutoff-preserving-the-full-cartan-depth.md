# A cubic split-pole cutoff preserving the full Cartan depth

Retain **all** hypotheses of [the full-depth splitting theorem](R2119-the-full-cyclotomic-unit-splitting-condition-at-the-original-cartan-depth.md), in particular the full residual nonsplit normalizer, nonquadratic own-prime type, actual Cartan depth $h\ge1$ with own-prime depth at least $h$, and $p\nmid h(\mathbf Q(E[p]))$. Write $s=(p-1)/2$. Every actual pole $q$ split in the Cartan quadratic field satisfies
$$
                     \boxed{q\ge 1+p^h s(s-1).}                         \tag{1}
$$
This strengthens the previous bounds both for $h=1$ and for higher depth. The finite-field part requires only the explicit moment conditions below. In particular at depth one it applies whenever the hypotheses on the moments in [the earlier finite-field lemma](R2119-a-lower-bound-for-a-split-prime-with-vanishing-even-cyclotomic-moments.md) hold.

## 1. Retaining the last weight-two term

Let $P=p^h$, $q=1+kP$ a prime, and $\chi(x)=x^k$ on $\mathbf F_q^\times$. Identify the image with the additive group $\mathbf Z/P$ by a primitive $P$-th root and write $I$ for the resulting exponent homomorphism. Fix $z$ of order $p$. For $a\in\mathbf F_p^\times$ put
$$
       x_a=z^a+z^{-a},\qquad \pi_a=2-x_a=(1-z^a)(1-z^{-a}).
$$
The moment conditions used here are
$$
 \sum_a [a]^d I(1-z^a)=0\pmod P\quad(d=2,4,\ldots,p-5),\qquad
 p\sum_a [a]^{p-3}I(1-z^a)=0\pmod P ,                                  \tag{2}
$$
with Teichmüller representatives $[a]$. The quoted splitting theorem gives $q\equiv1\bmod P$ and (2) since its generators through $p-5$ reduce to $P$-th powers and the last generator to a $p^{h-1}$-th power. The normalizing denominators $1-z$ have zero contribution by orthogonality.

The function $a\mapsto I(\pi_a)$ is even. Its moment at each even index in (2) is twice the corresponding moment there. Fourier inversion over $\mathbf Z/P$ now gives
$$
                    I(\pi_a)=A+p^{h-1}C a^2                            \tag{3}
$$
with $A\in\mathbf Z/P$, $C\in\mathbf F_p$. Indeed $p-1$ is invertible, the Teichmüller powers are mutually orthogonal against their inverses, and the only possible nonconstant coefficient is the one dual to $p-3$. It is killed by $p$, so in that term $[a]^2$ can be replaced by $a^2$. In particular no assumption is made that the final term vanishes at depth one.

## 2. Reciprocal traces

For $a,b$ distinct modulo sign,
$$
             x_a-x_b=(z^{(a+b)/2}-z^{-(a+b)/2})
                            (z^{(a-b)/2}-z^{-(a-b)/2}).
$$
The squares of the factors are $-\pi_{a+b}$ and $-\pi_{a-b}$. Since $I(-1)=0$, (3) gives
$$
              I(x_a-x_b)=A+p^{h-1}C(a^2+b^2).
$$
For the $s$ **distinct** elements $u_a=1/\pi_a$, indexed modulo sign, we therefore get
$$
                I(u_a-u_b)=I(x_a-x_b)-I(\pi_a)-I(\pi_b)=-A.           \tag{4}
$$
Distinctness follows since the two roots of $T^2-x_aT+1$ are $z^{\pm a}$. Thus all nonzero differences have the same $k$-th power. Passing to reciprocal traces cancels the final weight-two term while keeping the full exponent $P$.

For completeness, if $n$ elements $u$ of a set $S\subset\mathbf F_q$ have this property with common value $\xi$ and $k+n-1<q$, then $k\ge n(n-1)$. Use the interpolation argument of the full-depth theorem, §4. Put $c_u=\prod_{v\ne u}(u-v)^{-1}$ and
$$
            H(T)=\sum_{u\in S}c_u(T-u)^{k+n-1}-(-1)^{n-1}\xi.
$$
The Lagrange sums $\sum c_u u^j$ vanish through $j=n-2$ and equal one at $n-1$. Therefore $H$ has degree $k$ with nonzero leading coefficient $(-1)^{n-1}\binom{k+n-1}{n-1}$. At any $v\in S$ the Hasse derivative of order $0\le j\le n-2$ of the sum equals
$\binom{k+n-1}{j}\xi\sum c_u(v-u)^{n-1-j}$.
This is $(-1)^{n-1}\xi$ for $j=0$ and zero otherwise. Each $v$ is a root of multiplicity at least $n-1$, as required. Taking $n=s$ proves (1), since $k+s-1<q$.

If $C=0$, use instead the $s+1$ traces $x_a$ including $x_0=2$. All their nonzero differences have index $A$, so $q\ge1+P s(s+1)$. If moreover $q\equiv1\bmod p^{h+1}$ then $I(z)=0$. As $2I(1-z^a)=I(\pi_a)+a I(z)$, the full set $\{z^a:a\in\mathbf F_p\}$ has constant difference index, yielding $q\ge1+Pp(p-1)$.

The main bound uses neither of these last two extra conditions. It leaves open the large split poles, nonsplit poles and the class-group obstruction to (2).
