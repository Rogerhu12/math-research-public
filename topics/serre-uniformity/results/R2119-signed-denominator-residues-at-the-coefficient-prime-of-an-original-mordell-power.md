# Signed denominator residues at the coefficient prime of an original Mordell power

Fix $d\in\{19,43,67,163\}$ and the [original generator](R1337-original-CM-generators-of-four-Mordell-sequences.md) $G$ of $M_d:y^2=x^3+(3d)^3$. Let $B_m$ be the positive square root of the reduced denominator of $x([m]G)$, with $B_{-m}=B_m$. Consider an actual instance of the [prime-index reconstruction](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md): $r>3$ and $p>37$ are prime, $B_r=Z^p>1$, $p$ is inert in $\mathbf Q(\sqrt{-d})$, and the curve of invariant $j=(-4x([r]G)/d)^3$ has $p$-torsion isomorphic to that of the CM reference of discriminant $-d$. In particular the result applies to the bare powers above the fixed thresholds in that reconstruction. For every $m\ne0$ prime to six define the signed integer

$$
                     D_m=B_{|m|}\left(\frac{B_{|m|}}d\right).

$$
Write $t=\operatorname{ord}(G\bmod p)$.

1. Suppose $t\ge3$. For any nonzero signed index $s$ prime to six with $s\equiv r\bmod t$, set $k=(r-s)/t$. If $k\ne0$, then $D_s$ is a $p$-unit and

$$
 (-1)^{(r-s)/2}D_s\ \in\ (\mathbf F_p^\times)^{\,e},
 \qquad e=\gcd\left(|k|,\left|(r^2-s^2)/12\right|\right).                 \tag{1}

$$
In particular, when the bounded-index reconstruction gives $6n_0 V_s t\mid r-s$ with $V_s$ prime to six, it gives the entire $V_s$-th power test, even when $p$ splits in $\mathbf Q(\sqrt{-3})$.

2. If $p\equiv5\bmod6$, write $r=cp+b$, $s=b-c$. There is a single explicit unit

$$
 A_p=-\frac{\psi_2^{M_d}(G)}{\psi_{p-1}^{M_d}(G)}\pmod p,\qquad
 C_j=(3d)^{(j^2-1)/2}2^{(j^2-1)/3}3^{(j^2-1)/4}.

$$
Here $\psi_2=2y$; $C_j$ is used only for $j$ prime to six. Then for every such integer decomposition,

$$
                      D_s=(-1)^{(r-s)/2}\frac{C_r}{C_s}A_p^{-cb}
                           \quad\text{in }\mathbf F_p^\times.                \tag{2}

$$
Indeed $s\equiv r\bmod6$, so it is nonzero and prime to six. In particular if $r=cp-1,\ c>0,\ 6\mid c$, there is the exact test

$$
                    D_{c+1}=\theta_p^c,\qquad
             \theta_p=\frac{A_p}{27d^2\sqrt[3]{16}}
                    \quad\text{in }\mathbf F_p^\times .                       \tag{3}

$$
The cube root is unique. This includes every actual $p\equiv5\bmod6$, $r\equiv5\bmod6$ such that $p\mid(r+1)/6$, at arbitrary $r/p$. One can use its power-residue consequence without computing the division value at $p-1$.

## 1. The bad factors and the sign at $d$

Put $x(G)=3d x_0$, so $x_0=8,80,440,53360$ respectively, and transport $G$ to $P=(x_0,Y_0)$ on $E_0:Y^2=X^3+1$ by the fixed scale $\sqrt{3d}$. For every signed $j$ prime to six set $U_j=\psi^{M_d}_j(G)/C_j$, with $\psi_{-j}=-\psi_j$. Then

$$
                      |U_j|=B_{|j|},\qquad
             \left(\frac{U_j}{d}\right)=(-1)^{(j-1)/2}.                       \tag{4}

$$
The first identity is the prime-to-six case of the local computation in [R1553 §1](R1553-original-adjacent-denominator-ratio-and-two-CM-projective-Frobenius-readouts.md). On a good integral equation with finite reduction of $P$, the valuation of the division value is the formal depth of $[j]P$ if this point reduces to the origin, and zero otherwise. This follows from the division-polynomial coordinate pair for the multiplication morphism, which has no common zero on the good fibre. At $2$ use $X=2^{2/3}X'$, $Y=2Y'+1$; the special point has order three. At $3$ use $X=3^{1/2}X'-1,\ Y=3^{3/4}Y'$; the special point has order two since $9\mid x_0+1$. At $d$, $E_0$ is already good and $P$ specializes to nonzero two-torsion. For $j$ prime to six the multiple is finite in all three fibres, with integral original abscissa. The division-value factors from the original scale and these two further scales give precisely $C_j$. At all remaining primes $G$ is integral on a good model.

For a smooth two-torsion point $(e,0)$ on $Y^2=f(X)$ in odd characteristic and odd $j$, the ordinary division recurrence gives

$$
        \psi_j(e,0)=(-1)^{(j-1)/2} f'(e)^{(j^2-1)/4}.

$$
Indeed $\psi_1=1,\ \psi_3(e,0)=-f'(e)^2$; in the odd recurrence defining each subsequent odd index, the term containing an even-index value vanishes, leaving the displayed power and sign by induction. Negative $j$ follow by oddness. This applies at $d$ to $E_0$. The residual factors $2^{(j^2-1)/3}$ and $3^{(j^2-1)/4}$ are squares, since $j^2\equiv1\bmod24$; the derivative exponent is even as well. Now $(-1/d)=-1$, proving (4).

At each $q\mid B_r$, $q\nmid6dp$ and $q\equiv (q/d)\bmod p$. To recall the latter original condition, $j$ has a pole at $q$. After a quadratic local twist the Tate eigenvalues are $1,q$ mod $p$. At a split $q$ of the CM field the comparison matrix is in the nonsplit Cartan, so the two rational eigenvalues coincide. At an inert $q$ the matrix outside the Cartan has trace zero. This gives $q\equiv1,-1$, respectively, and reciprocity identifies the character with $(q/d)$. The prime $p$ cannot be a pole of a nonsplit-Cartan exception by its actual local supersingularity; the other exclusions follow from the three goodized fibres just used. Consequently $B_r\equiv (B_r/d)\bmod p$. Since the character is odd on signed integers, the unknown real sign of the division value cancels:

$$
                         U_r\equiv(U_r/d)\pmod p.                              \tag{5}

$$

## 2. Translation in the reduction of the original rational curve

Use Silverman's [*p-adic properties of division polynomials and elliptic divisibility sequences*, §3 Theorem 8(a), pp. 6–10](https://arxiv.org/pdf/math/0404412#page=6). In his uniformizer normalization write $F_j$ for the division value of the rational $G$ on $M_d$ modulo $p$. When $t\ge3$, there are $a,b_0\in\mathbf F_p^\times$ such that

$$
                         F_{s+kt}=a^{ks} b_0^{k^2}F_s .

$$
His sigma transformation proof works for signed integer translates, using $F_{-j}=-F_j$, as also explained in R1553 §2. For odd indices his $F_j$ is the usual $\psi_j$. For even indices their signs are opposite on our short model with $z=-x/y$, so ratios of two even values have the same convention. Since $p\nmid B_r C_r$, (4) and $[r]G=[s]G$ in the residue group give $p\nmid B_{|s|}C_s$. The ratio $F_r/F_s$ is a $k$-th power. Each exponent in $C_r/C_s$ is divisible by $(r^2-s^2)/12$. It follows that $U_s/(U_r/d)$ is an $e$-th power, by (5). Applying (4) gives (1), including the sign for a negative $s$. If $V_s\mid k$ and $(V_s,6)=1$, then $V_s\mid(r^2-s^2)/12$ as asserted in part 1.

At $p\equiv5\bmod6$, the cube map on $\mathbf F_p$ is bijective and $M_d$ has trace zero. Hence $L=p+1$ is a multiple of $t$, and $\mathrm{Fr}^2=[-p]$. We have $t\ge3$ even without an asymptotic qualification: $G$ is finite and $p\nmid y(G)$. In fact $y(G)^2=(3d)^3(x_0+1)(x_0^2-x_0+1)$, $x_0+1$ is respectively $3^2,9^2,21^2,231^2$, and a prime $>3$ dividing $x_0^2-x_0+1$ has a sixth root of unity of exact order six in its residue field.

In Silverman's normalization $F_p=-1$ as a function on the special fibre. Its divisor is zero because $[p]=[-1]\mathrm{Fr}^2$, and in the parameter $z=-x/y$ the multiplication series is exactly $-z^{p^2}$; the normalization in Definition 1 determines the constant. Replace the step $t$ by $L=(L/t)t$ in the translation law, obtaining units $a',b'$ in the same field. With $s=-1$, $F_{L-1}=-b'/a'=-1$ gives $a'=b'$. With $s=-2$, $F_{L-2}=-(a')^{-1}F_2$, giving the stated $a'=A_p$. In particular neither even value in its definition vanishes. Now $r=s+cL$; the translation multiplier is $(a')^{cs+c^2}=A_p^{cb}$. Substitution of (4)–(5) yields (2). For $r=cp-1,\ 6\mid c$ we have $s=-c-1$, $4\mid r-s$ and

$$
               r^2-s^2=c^2(p^2-1)-2c(p+1).

$$
Modulo $p-1$, its quotients by $2,3,4$ are respectively $-2c,-4c/3,-c$. These are integer congruences because $6\mid c$; (3) follows.

## 3. A separation of two actual indices at the same coefficient prime

For fixed $d,p$ as in (3), if two distinct multipliers $c_1,c_2$ occur and $g=\gcd(c_1,c_2)$, the integer

$$
                  D_{c_1+1}^{\,c_2/g}-D_{c_2+1}^{\,c_1/g}                   \tag{6}

$$
is divisible by $p$. If $B_{c_1+1}$ has a good primitive prime $q\ge5$, (6) is nonzero. For $m_i=c_i+1$ one has $\operatorname{ord}(G\bmod q)=m_1$. Unless $m_1\mid m_2$, the first base has positive valuation and the second is a unit. If $m_2=v m_1,\ v>1$, the odd-good formal group gives $v_q B_{m_2}=e_1+v_q(v)$, where $e_1=v_q B_{m_1}>0$. But

$$
              \frac{c_2}{c_1}e_1>v e_1>e_1+v_q(v).

$$
Here $q\ge5$ and $v\ge2$. These exponents cannot agree. For each such fixed $c_1$ there is therefore a constant $C_{d,c_1}>0$ such that a second distinct multiplier satisfies $c_2\ge C_{d,c_1}\sqrt{\log p}$ for all sufficiently large $p$: the logarithm of the absolute value of (6) is $O_{d,c_1}(c_2^2)$ by $\log B_m\le\widehat h(G)m^2+O_d(1)$. This conditional separation concerns the same exponent $p$ across two original prime-index powers.

One can take $c_1=12$ for every one of the four curves. Here are fixed integer witnesses, using the indicated least nonnegative residue.

| $d$ | $q$ | $B_{13}\bmod q^2$ | $(B_{13}/d)$ |
|---:|---:|---:|---:|
| 19 | 6163 | 30962912 | $-1$ |
| 43 | 6163 | 7216873 | $+1$ |
| 67 | 12713 | 67887420 | $+1$ |
| 163 | 1951 | 1654448 | $+1$ |

To reproduce the table, set $x=x_0,\ f=x^3+1$, and write $g_j=\psi_j(x)$ for odd $j$, $g_j=\psi_j/(2Y_0)$ for even $j$ on $E_0$. Start at $g_1=g_2=1,\ g_3=3x^4+12x,\ g_4=2(x^6+20x^3-8)$. The ordinary recurrences give

$$
 g_5=16f^2g_4-g_3^3,\quad g_6=g_3(g_5-g_4^2),\quad
 g_7=g_5g_3^3-16f^2g_4^3,\quad
 g_8=g_4(g_6 g_3^2-g_5^2),\quad
 g_{13}=16f^2 g_8g_6^3-g_5g_7^3 .

$$
Thus $B_{13}=|g_{13}|/(2^{56}3^{42})$; every indicated $q$ is prime and has valuation one. Primality can be checked by trial division through $\lfloor\sqrt q\rfloor$. The order is 13 because the generator reduces to a finite point and 13 is prime. The computation uses only division at the fixed index.

For example with $d=43$, the quadratic consequence of (3) at $c=12$ is independent of the simultaneous inertia, elementary $7,19$ tests and the $61$-index condition from the combined-order theorem. To verify this precise independence, form the splitting field $H$ of $M_{43}[61]$ and the division fibre $[61]^{-1}G$, together with the roots of unity of order $12\cdot43\cdot7\cdot19\cdot61$. The value $B_{13}$ has odd valuation at 6163 whereas $H$ is unramified there, by good reduction and finite étaleness of $[61]$ at 6163. Thus one can prescribe complex conjugation on $H$ and nontrivial action on $\sqrt{B_{13}}$. Chebotarev gives positive-density coefficient primes with these data. They have $p\equiv-1$ at the specified cyclotomic modulus, so both $p$ and the prospective $12p-1$ have negative symbol at 43 (the latter uses $(-13/43)=-1$) and are $2\bmod3$. With $r=12p-1$, $(r^2-r+1)/3$ is $61\bmod7,19$, hence neither 7 nor 19 enters. It is divisible by 61. The real locus contains a $61$-division point of $G$ (odd multiplication is surjective on its real points). Reduction of a point fixed by the prescribed Frobenius gives $G\in61M_{43}(\mathbf F_p)$. This group is cyclic here: its first invariant factor divides $p-1$ and $p+1$, and $x^3=-(3d)^3$ has a unique root in $\mathbf F_p$. Therefore $61t\mid p+1$, as previously required for this row. Nevertheless $D_{13}=B_{13}$ is nonsquare mod $p$, excluding the original $r=12p-1$ power. This comparison does not assume infinitude of simultaneous prime values of $p,12p-1$ or impose a supersingularity condition on a separate fixed non-CM curve.

The comparison in R1553 occurs at true primes dividing the perfect-power denominator, in the same-index case, and reads its two adjacent half-index division values in a $p$-th power class. Here the place is the coefficient prime itself and the signed multiplier is fixed by the original quadratic field at every true pole. A failed test excludes the specified original index. The remaining affine rows and the general four-curve prime-exponent question stay open.
