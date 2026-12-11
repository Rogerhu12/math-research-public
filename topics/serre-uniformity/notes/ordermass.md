# A prime-power order restriction on all thirteen aligned Pell rows by counting singular branches

Use [the common modulus](R2119-a-common-pell-modulus-for-every-aligned-three-and-four-row-and-every-aligned-eight-row.md), including its sign assumptions and notation $U,n,n_0$. Write $J_0$ for the CM invariant at the representative $n_0$ of the residue row (with the same $e$ at eight). Put
$$
     H=\log|J|,\quad m=|n-n_0|,\quad k=\mathbf Q(\sqrt{-d})
$$
where $d$ is the positive squarefree integer for the CM field of $J_0$. By the two residue tables $d\in\{3,11,19,43,67,163\}$ and $p$ is inert in $k$. Define
$$
\begin{array}{c|ccc}
 &\gamma&\Delta&r\\ \hline
 \text{eight}&-(1+\sqrt2)^2&8&8d\\
 \text{three and four},\ d>3&2+\sqrt3&12&12d\\
 \text{three and four},\ d=3&2+\sqrt3&12&12
\end{array}
$$
Let $R$ be the order of $\gamma$ modulo $p$, and $\chi=\chi_\Delta\chi_{-d}$ the product of the two quadratic characters on the units modulo $r$. In the last row $\chi$ is the restriction of $\chi_{-4}$. We have $m>0$ and $r\mid m$. Set $M=m/r$.

**Theorem.** For sufficiently large $p$ the following holds. Select prime powers $\ell^j\mid M$, $j\ge1$, by these rules.

* For $\ell\mid r$ select when $R/\gcd(R,\ell^j)>4U$.
* For $\ell\nmid r$ set $B=R/\gcd(R,\ell^{j-1})$. Select when $B>4U$ and neither of the following alternatives holds:
$$
   B\mid (\ell-\chi(\ell)),\qquad\text{or}\qquad
   B\mid 2(\ell+\chi(\ell))\quad\text{and}\quad
                      v_2(B)=1+v_2(\ell+\chi(\ell)).
$$

Then
$$
 \sum_{\ell^j\ \mathrm{selected},\ \ell\not\equiv1\bmod r} j\log\ell
 +\sum_{\ell^j\ \mathrm{selected},\ \ell\equiv1\bmod r} \log\ell
                   \ll \frac{H+\log p}{p}.                          \tag{1}
$$
The constant is absolute. For instance, outside prime factors of $Rr$, every prime $\ell$ of $M$ not congruent to $\pm1$ modulo $R/\gcd(R,2)$ contributes all its powers for large $p$. Indeed $R$ tends to infinity since $\gamma$ is fixed and not torsion. If the product of the corresponding full prime powers of $M$ is at least $H^\delta$, then $H\gg\delta p\log p$ for fixed $\delta>0$ and large $p$. The two alternatives in the theorem retain the orientation and the two-part test even if the coarser congruence allows a prime.

## 1. Oriented norm factors

For each $v\mid M$ use $F=\mathbf Q(\zeta_r)$ and
$$
       \alpha_v=\mathrm N_{F/k}(\gamma^v-\zeta_r),\qquad
       N_v=\alpha_v\bar\alpha_v .
$$
Every $q\mid N_v$ satisfies $q\equiv1\bmod r$. Indeed the primes dividing $r$ are excluded as follows. At two $\gamma$ reduces to one and $\zeta_r$ retains a nontrivial odd order. At three if $12\mid r$ and $\Delta=12$, $\gamma$ reduces to minus one and $\zeta_r$ retains order divisible by four. At $d$ when $\Delta=8$, $\gamma$ has order dividing $d+1\equiv4\bmod8$ and $\zeta_r$ retains order eight. At $d>3$ in the $\Delta=12$ table, $d$ is one of $19,43,67,163$, all seven modulo twelve, so $d+1$ is not divisible by twelve and again the two orders are incompatible. Outside these primes the order of $\gamma^v$ at $q$ is $r$, so $r\mid q-\chi_\Delta(q)$ by norm one. Both residues $\pm1\bmod r$ have $\chi_\Delta(q)=1$.

Thus $q$ splits in $k$ and $q\ne p$. Also $\gamma^m\equiv1\bmod q$ gives $J\equiv J_0\bmod q$. This holds to the full depth of $\gamma^m-1$. At three and four this follows directly from the Pell pair using $\epsilon=2+\sqrt3$. At eight the projective ratio is $(-1)^e\gamma^n$ and $J$ is a Laurent polynomial in the ratio with coefficients integral away from two, as proved in [the oriented factor calculation, §2](R2119-an-oriented-cyclotomic-factor-of-positive-height-forced-into-a-cm-order-at-the-eight-marking.md).

Call $q$ bad if no prime above $q$ in $k$ has a generator in $\mathbf Z+p\mathcal O_k$. On the union of all these contacts,
$$
           \sum_{\text{bad }q} v_q(J-J_0)\log q
                             \ll (H+\log p)/p .                     \tag{2}
$$
Indeed these are the same fixed CM values as in §1 of the oriented factor calculation. Each $q\ge r+1$ exceeds all prime divisors of $J_0-1728$ and those of $J_0$ when nonzero. This also holds for $r=12$, where $J_0=0$. Since $[J_0-1728]=[-d]$ and $K=D$ in the residue tables, each $q$ splits in the actual rotation field. Thus at a bad $q$ the local ordinary CM direction acts in the marked Cartan, and §3 of that calculation applies directly to the full union with the same single direction, giving (2).

## 2. The rational function of the quadratic unit

Write $D_0=\varphi(r)/4$ and
$$
 P(T)=\prod_{\substack{b\bmod r,\ (b,r)=1\\\chi(b)=1}}
                (T-\zeta_r^b),\qquad
 h=\begin{cases}3&d=3,\\1&d>3.\end{cases}
$$
There is a constant root of unity $c$ with
$$
           \alpha_v=c\,\gamma^{-vD_0}P(\gamma^v),\qquad
           N_v=\gamma^{-2vD_0}\Phi_r(\gamma^v).                    \tag{3}
$$
In the relative norm use the automorphisms with $\chi_{-d}(b)=1$, so the first term is $\gamma^v$ or $\gamma^{-v}$ according to $\chi_\Delta(b)$. For the latter extract $-\zeta_r^b\gamma^{-v}$ and replace the root by $\zeta_r^{-b}$. Since $\chi_\Delta$ is even and $\chi_{-d}$ odd, this gives the stated product. The extracted constants multiply to $c$. For $d>3$ it is one, since the paired residues $3,5\bmod8$ or $5,7\bmod12$ sum to zero in the indicated modulus, and the exponents sum to zero modulo $d$ by summing the nonzero quadratic residues twice. For $(r,d)=(24,3),(12,3)$ direct multiplication gives $c=\zeta_{24}^8,\zeta_{12}$ respectively. In all cases $(c/\bar c)^h=\pm1$.

Define
$$
       f(T)=\left(\frac{cP(T)}{\bar c\bar P(T)}\right)^h .
$$
Here and below the bar on a polynomial conjugates its coefficients. The roots selected for $P$ are preserved by $T\mapsto-1/T$, since replacing $b$ by $r/2-b$ preserves $\chi$ in each row. Also negating all roots exchanges the two factors, as does inversion. No selected root is fixed by $T\mapsto-1/T$, and the products of each paired set of roots are $(-1)^{D_0}$. Thus
$$
       f(T)=g(T-T^{-1}),\qquad f(T^{-1})=f(T)^{-1}
$$
for a rational function $g$ of degree $D=hD_0\le162$.

For $\ell\nmid r$ and $\ell v\mid M$ the quotient $\alpha_{\ell v}/\alpha_v^{[\chi(\ell)]}$ is integral, with $[+]$ denoting identity and $[-]$ conjugation. Indeed $P(T^\ell)$ is divisible by $P(T)$ or $\bar P(T)$ according to that sign, and $\gamma$ is a unit. If no bad prime divides $N_{\ell v}/N_v$, factoring the quotient ideal makes this quotient a unit of $\mathcal O_k$ times an element of $\mathbf Z+p\mathcal O_k$. All these numbers are units at $p$. The exponent $h$ kills the ratio of a unit and its conjugate. Hence in any residue field over $p$ we have
$$
                f(\gamma^{\ell v})= f(\gamma^v)^{\chi(\ell)} .       \tag{4}
$$
Likewise if $N_v$ has no bad prime, then $f(\gamma^v)=1$.

## 3. A bound for coinciding values

For $s=5,7$ write $P_s(T-T^{-1})=T^s-T^{-s}$. Over the algebraic closure of a residue field of sufficiently large characteristic the map
$$
             Z\longmapsto (g(Z),g(P_s(Z)))                         \tag{5}
$$
is birational onto its image. Here is a verification, including the finite computations. The value of $g$ at infinity has multiplicity one there. For $d>3$ this follows since $P-\bar P$ has degree $2D_0-1$ by the primitive quadratic Gauss sum. For $d=3$ the two small products give the same degree drop by one, as is immediate from the sums of their roots ($\zeta_{12}+\zeta_{12}^5=\mathrm i$ for the imprimitive case). Raising the ratio to the power $h$ preserves this multiplicity.

At finite points of this same value of $g$, multiplicities are at most two. For $d=3$ this follows before taking the power from $D_0\le2$ and the separability of the power map away from zero and infinity. For $d>3$ in fact $P-\bar P$ is squarefree in characteristic zero and hence in all sufficiently large characteristics. Here is an exact check by Newton identities modulo $1009$. The power sum for the selected roots is half the sum of the Ramanujan sum and the primitive Gauss sum. The latter at exponent $n$ is $\chi(n)\sqrt{-r}$ up to a common sign. Thus the two coordinate lists are for the basis $1,\sqrt{-r}/2$. The normalization of the square root is immaterial for squarefreeness.
```python
import sympy as S
T=S.Symbol('T')
for r in [88,152,344,536,1304,228,516,804,1956]:
    p=1009
    A,B,C,E=[1],[0],[0],[0]
    for n in range(1,int(S.totient(r))//2+1):
        u=r//int(S.gcd(r,n))
        C.append(int(S.mobius(u)*S.totient(r)//S.totient(u)))
        E.append(2*int(S.kronecker_symbol(-r,n)))
        a=-sum(A[n-i]*C[i]-r//4*B[n-i]*E[i] for i in range(1,n+1))
        b=-sum(B[n-i]*C[i]+A[n-i]*E[i] for i in range(1,n+1))
        A.append(a*pow(2*n,-1,p)%p)
        B.append(b*pow(2*n,-1,p)%p)
    Q=S.Poly.from_list(B,T,modulus=p)
    assert Q.degree()==len(B)-2 and Q.gcd(Q.diff()).degree()==0
```

The polynomials $P_5=Z^5+5Z^3+5Z$, $P_7=Z^7+7Z^5+14Z^3+7Z$ have only simple finite critical points, by differentiation. The second coordinate of (5) therefore takes its limiting value at infinity with multiplicity $s$ there and at most four at every finite preimage. To justify birationality, factor (5) through the normalization of its image. The first map is unramified at infinity since the first coordinate has multiplicity one. If its degree exceeded one there would be another preimage of that same point of the normalization, forcing multiplicity at least $s$ in the second coordinate there. This proves the assertion.

The image has arithmetic genus $(D-1)(sD-1)$ by its bidegree in $\mathbf P^1\times\mathbf P^1$. Thus at most $2(D-1)(sD-1)$ distinct values of $Z$ can have the same image as some *different* $Z'$. Indeed the normalization is rational, and for a singularity of $b$ branches its contribution to the genus drop is at least $b-1$, by the codimension of matching the constants of the branches. For $b\ge2$ this is at least $b/2$.

## 4. Forcing a bad prime in each selected power

Let $\ell^j\mid M$ be selected with $\ell\nmid r$. Choose $s=5$ unless $\ell=5$, when we use $s=7$. Let $u$ run over all divisors of $U$ coprime to $rs\ell$. There are at least $2^{20}$ of them since at most four primes are excluded from $U$. Also $u s\ell^j\mid M$ by the common modulus. Suppose none of the norm quotients with $v=u\ell^{j-1}$ or $su\ell^{j-1}$ in (4) has a bad prime. Put $X=\gamma^{\ell^{j-1}}$, $Y=X^{\ell\chi(\ell)}$ in the residue field. Then (4) and the inverse identity give
$$
 (f(X^u),f(X^{su}))=(f(Y^u),f(Y^{su})).
$$
The order of $X$ is $B$ in either residue embedding. The values $Z=X^u-X^{-u}$ are distinct, since a collision for different $u,u'$ would give $X^{u-u'}=1$ or $X^{u+u'}=-1$, impossible for $B>4U$. Even after excluding one further prime factor of $U$, at least $2^{19}>2(162-1)(7\cdot162-1)$ indices remain. Thus §3 forces an equality $X^u-X^{-u}=Y^u-Y^{-u}$ for a set of $u$ having gcd one. For each such $u$, either $X^u=Y^u$ or $X^uY^u=-1$. The two types cannot both occur. Raising each relation to the odd power $U/u$ would give $X^U=Y^U$ and $X^UY^U=-1$, contrary to $B>4U$. In the first case the gcd gives $X=Y$, hence $B\mid(\ell-\chi(\ell))$. In the second $(XY)^2=1$ by the gcd, so $XY=-1$, giving exactly the second alternative in the theorem including its two-part condition. Both contradict selection.

For $\ell\mid r$, take all $u\mid U$ coprime to $r$. If no $N_{\ell^j u}$ has a bad factor, apply $f(\gamma^{\ell^j u})=1$. The same order argument gives more than $D$ distinct inputs of $g$ with a single value. Hence a bad prime is again forced.

## 5. Multiplicities

For the witness $q$ to a selected $\ell^j$, write $b_q$ for the order of $\gamma$ modulo $q$. It divides $r\ell^j U$. If $\ell\mid r$ then $v_\ell(b_q)=v_\ell(r)+j$ by the order $r$ of $\gamma^{\ell^j u}$ and $\ell\nmid u$. For $\ell\nmid r$ and $q\ne\ell$ we have $v_\ell(b_q)=j$. Indeed in (3) a prime of the numerator where the denominator already had order $r$ would cancel with its full multiplicity, since powering by $\ell$ is étale at $q$ and the twelfth or higher primitive roots are simple there. This uses $u$ and $su$ both prime to $\ell$. Hence in either case $q\equiv1\bmod\ell^j$ since $q$ splits in the quadratic field of $\gamma$. The same $q$ can serve at most $1+\omega(rU)$ such pairs: its order has at most one prime factor outside $rU$, and each possible $\ell$ fixes $j$.

The remaining case is $q=\ell$, which requires $\ell\equiv1\bmod r$. If it witnesses any selected power, then $\gamma^m-1$ has valuation at least $v_\ell(m)$ at $\ell$, because the reduced order divides $m$ and is prime to $\ell$. This follows by powering successively by $\ell$. Thus the $v_\ell(J-J_0)$ budget pays for every such index $j$ at cost $\log\ell$. Summing these bounds and applying (2) proves (1).

