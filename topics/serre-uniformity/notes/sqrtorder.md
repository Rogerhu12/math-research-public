# Splitting the oriented factor in two removes the second order alternative at three and four

Use the five aligned integral three and four rows of [the prime-power order restriction](R2119-a-prime-power-order-restriction-on-all-thirteen-aligned-pell-rows-by-counting-singular-branches.md). Retain $m,r,M,\chi,\gamma=\epsilon=2+\sqrt3,R,U,H,k=\mathbf Q(\sqrt{-d})$ from there. Put
$$
         y=(1+\sqrt3)/\sqrt2,\qquad y^2=\epsilon,\qquad
         \kappa=\chi_{24}=\chi_8\chi_{12}.
$$

**Theorem.** In the weight bound (1) of the prime-power order restriction one can strengthen the selection for $\ell\nmid r$ as follows. For $\ell^j\mid M$ put $B=R/\gcd(R,\ell^{j-1})$. When $B>4U$, select unless
$$
            y^{\ell^{j-1}(\ell-\chi(\ell))}=\kappa(\ell)\bmod p .    \tag{1}
$$
Here $p$ is sufficiently large. The exponent is even, so the test only involves the original Pell unit. Squaring implies $B\mid\ell-\chi(\ell)$. In particular the second alternative in the former bound disappears whether $M$ is odd or even.

At eight, if $2\mid M$, the same second alternative can be deleted for $B>8U$ with the original unit and characters there, retaining the first alternative unchanged.

## 1. Two factors at every odd exponent

Work first at three and four. Put $F=\mathbf Q(\zeta_r)$, $\zeta=\zeta_{2r}$ with $\zeta^2=\zeta_r$. For $b$ prime to $2r$,
$$
                \sigma_b(y)=\kappa(b)y^{\chi_{12}(b)} .
$$
Indeed changing the sign of $\sqrt3$ changes $y$ to $-y^{-1}$ and changing the sign of $\sqrt2$ changes its sign. Since $r=12$ times an odd number, $\chi_{12}(1+r)=1$, $\kappa(1+r)=-1$. Thus for $v\mid M$ odd and $\tau=\pm1$ the algebraic integer $1-\tau y^{-v}\zeta$ belongs to $F$. Write
$$
          \beta_v^\tau=\mathrm N_{F/k}(1-\tau y^{-v}\zeta).
$$
We have $\beta_v^+\beta_v^-=\alpha_v$, the original oriented factor. This follows from $\mathrm N_{F/k}(\epsilon)=1$.

Let $D_0=\varphi(r)/4$ and
$$
 Q_\tau(T)=\prod_{\substack{c\bmod 2r,\ (c,2r)=1\\
                              \chi(c)=1,\ \kappa(c)=\tau}}
                               (T-\zeta^c).
$$
For a root of unity $a_\tau$ independent of odd $v$ we have
$$
                   \beta_v^\tau=a_\tau y^{-vD_0} Q_\tau(y^v).
                                                                    \tag{2}
$$
Indeed multiply the factors for $b\bmod r$ with $\chi_{-d}(b)=1$ using either lift modulo $2r$. With $T=y^v$ the factor is $1-\tau\kappa(b)T^{-\chi_{12}(b)}\zeta^b$. Extract $T^{-1}$ for $\chi_{12}(b)=1$ and a root of unity otherwise. The root left is $\tau\kappa(b)\zeta^{b\chi_{12}(b)}$. The residues $b\chi_{12}(b)$ run exactly over $\chi=1\bmod r$, since $\chi_{12}$ is even and $\chi_{-d}$ odd. Of their two lifts the signs select exactly $\kappa=\tau$, since adding $r$ flips $\kappa$ and $\kappa$ is even. This proves (2).

For $\ell\nmid r$ prime with $\ell v\mid M$, the quotient
$$
        \frac{\beta_{\ell v}^{\tau}}
             {(\beta_v^{\tau\kappa(\ell)})^{[\chi(\ell)]}}           \tag{3}
$$
is integral, where $[-]$ denotes conjugation, $[+]$ identity. Indeed raising primitive $2r$-th roots to $\ell$ transforms the two character conditions by the indicated signs, while conjugating the polynomial negates the $\chi$ condition only. This gives divisibility of the polynomials in (2) after $T\mapsto T^\ell$ in the numerator. All other factors in (2) are units, and $y$ is real.

Let $h=3$ for $d=3$ and $h=1$ otherwise. Define
$$
    g_\tau(T)=\left(\frac{a_\tau Q_\tau(T)}
                      {\bar a_\tau\bar Q_\tau(T)}\right)^h .
$$
All roots remain distinct modulo sufficiently large $p$. Since the product over the two $\tau$ of (3) is the original quotient, if no bad prime divides $N_{\ell v}/N_v$, both quotients are in $\mathcal O_k^\times(\mathbf Z+p\mathcal O_k)$ by factorization of their ideals. Their reductions are units at $p$ by the original order calculation. Taking ratios with conjugates and raising to $h$ gives
$$
         g_\tau(y^{\ell v})=g_{\tau\kappa(\ell)}(y^v)^{\chi(\ell)}
                                 \bmod p .                          \tag{4}
$$

## 2. The two possible changes of argument

Consider an index newly selected by (1), so it passed one of the original alternatives. In a residue field above $p$ let
$$
       W=y^{\ell^{j-1}},\qquad X=W^2,\qquad s=\chi(\ell).
$$
Thus $X$ has order $B$. The two alternatives say respectively
$$
        W^\ell=\delta W^s,\quad\delta\in\{1,-1\},
      \qquad\text{or}\qquad
        W^\ell=\delta W^{-s},\quad\delta\in\{\mathrm i,-\mathrm i\}.
$$
Here $\mathrm i$ is the reduction of $\zeta^{r/2}$.

Take all $u\mid U$ prime to $r\ell$, and $v=u\ell^{j-1}$. There are at least $2^{21}$ choices since at most three prime factors of $U$ have been excluded. All $u$ are odd. The values $T=W^u$ are distinct since $B>4U$. Suppose none of the corresponding norm quotients has a bad prime. Then (4) for $\tau=1$ forces a rational function identity
$$
                  g_+(\delta' T^a)=g_{\kappa(\ell)}(T)^s,           \tag{5}
$$
where in the first case $a=s$, $\delta'=\delta$, and in the second $a=-s$, $\delta'=\pm\mathrm i$. Indeed $\delta^u$ is constant for at least half of the choices, and each side has degree $2hD_0\le324$. There are more than enough inputs to force identity after cross multiplication.

In the first case the zeros of the left side at $T=\zeta^c$ are cut out by $\chi(c)=s,\ \kappa(c)=\delta$. The inversion when $s=-1$ negates $\chi$ and preserves $\kappa$, while multiplication by $-1$ flips $\kappa$ and preserves $\chi$. Thus (5) forces $\delta=\kappa(\ell)$, which is (1).

In the second case $d>3$. Indeed for $d=3$ we have $p\equiv2\bmod3$ by inertness and the order divides $p-(3/p)$ with two-part exactly two. The second alternative requires $4\mid B$. For $d>3$, the three characters $\chi,\kappa,\chi_{-4}$ are independent on the units modulo $2r$. This follows from $\chi$ involving the odd prime $d>3$, and independence of $\chi_{24},\chi_{-4}$ modulo $24$. For primitive exponents $c$, one has
$$
           \frac{\kappa(c\pm r/2)}{\kappa(c)}
                     =e_\pm\chi_{-4}(c)
$$
with fixed signs $e_\pm$. Indeed $r/2$ is six modulo twelve, so the $\chi_{12}$ ratio is $-1$, and it is two or six modulo eight, giving the other ratio by the four odd residues. Thus among the zeros on the left of (5) the value of $\kappa(c)$ takes both signs. To see this, start at the zeros with exponents $b$ satisfying $\chi(b)=\kappa(b)=1$ and solve $c=a(b\mp r/2)$. Both signs of $\chi_{-4}(b)$ occur, and inversion preserves $\kappa$. On the right all zeros have $\kappa(c)=\kappa(\ell)$, a contradiction.

Every newly selected index therefore has a bad prime in a norm quotient with $v=u\ell^{j-1}$ as above. The multiplicity proof in §5 of the prime-power order restriction applies unchanged since $u\mid U$ and $\ell\nmid u$.

## 3. Even multiplier at eight

Now use the notation at eight of the same restriction and suppose $2\mid M$. For the second alternative let $X=\gamma^{\ell^{j-1}}$, $s=\chi(\ell)$, so $X^{\ell s}=-X^{-1}$. Use $v=2u\ell^{j-1}$ with $u\mid U$ prime to $r\ell$. Then $\ell v\mid M$. In the absence of bad factors in all the quotients the original identity (4) there gives
$$
                     f(X^{2u})=f(X^{-2u})=f(X^{2u})^{-1}.
$$
The first equality uses $X^{\ell s}=-X^{-1}$ and the even exponent. Since $B>8U$, the $X^{2u}$ are distinct. This contradicts the degree bound $\deg f\le324$ and nonconstancy of $f$. The multiplicity argument again applies since the only additional prime in the multiplier is two, already dividing $r$, and $\ell$ is odd.
