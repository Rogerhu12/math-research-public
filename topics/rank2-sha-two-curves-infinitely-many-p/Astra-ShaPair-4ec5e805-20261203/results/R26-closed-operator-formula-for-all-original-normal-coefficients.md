# R26: A closed operator formula for every original normal coefficient

**Proved intermediate result.** 2026-12-03. This eliminates all moving Artin–Hasse coefficients from the complete original R21/R23 contraction. It does not prove nonvanishing at infinitely many primes.

## Original objects and the statement

Use [R21](R21-fixed-rational-template-for-the-original-normal-coefficients.md), [R23](R23-original-normal-coefficients-from-fixed-horizontal-taylor-functions.md), and [R25](R25-integral-distributions-and-the-original-frobenius-primitive.md), the last at commit e9b529047b51c6ac3de1c36cff38d372b709baa5. Work at a sufficiently large inert prime $p\ge11$, put $q=p^2$, $N=q-1$, and retain the actual two marked functions $F_{d,i}$, $d=137,219$. Write $a=a_p\in\mathbf F_p^\times$ and use R25's choice of the second digit of its lift for the genuine Cartier section.

Let $X,Y,Z,L$ denote exactly R25's integral invariant operators, reduced only after their integral construction. Thus
$$X^p=aL,\qquad Y^p=-X,\qquad LF_{d,i}=iF_{d,i-1}.$$
All operators commute. $D=X_E$ is the base operator. $Z$ in these formulas is an operator; it is distinct from the anticyclotomic formal variable in R21's $Q$.

For nonnegative indices in the ranges below define
$$
 A_{rh}^{(d)}=(Z^rX^{p-r}Y^hF_{d,h+1})(O),\qquad
 B_{tg}^{(d)}=(Z^tX^{p-t-1}Y^gF_{d,g})(O),
$$
and
$$
 A_r^{-,(d)}=(Z_E^rY_E^{p-1}D^{p-r-1}f_d)(O).
$$
These are actual invariant distributions at the identity of the original vector extension. No independent values or unspecified constants are substituted. The last expression can equally be written
$$
 A_r^{-,(d)}
 =\frac{(-1)^{r+1}}{r!a^r}
   \phi\bigl((Y^rX^{p-1}F_{d,r})(O)\bigr).                 \tag{1}
$$
Indeed #16 R14 gives $D^{p-r-1}f_d=(-1)^{r+1}\iota(F_{d,r})/(r!a^r)$, and R25 gives $\kappa_*Z_E=Y$, $\kappa_*Y_E=X$, with $\iota=\kappa^*\phi$. This also proves (1) for $r=0$.

Set
$$
 D_{hg}(z)=
 \frac1{\prod_{k=1}^{h}(k+z)\prod_{k=1}^{g}(k-z)}.          \tag{2}
$$
Empty products are one. These fixed rational functions have $p$-integral coefficients in the needed ranges. For the R21 indices $u,v\ge0$, $u+v\le6$, let $\mathscr S_{ab}^{uv}$ be the R23 contraction before its outer coefficient Frobenius. In particular the actual R21 scalar is $S_{ab}=\phi(\mathscr S_{ab}^{uv})$.

The complete formula is the sum of the following two finite expressions:
$$
\begin{split}
\mathscr S_{ab}^{uv}\big|_{\mathrm{int}}
={}&\sum_{\substack{h,g\ge0\\h+g=v}}
 \ \sum_{\substack{r,t\ge0\\r+t\le u+1}}
 \frac{(-1)^{u+v+h+t}u!(v+1)!}
 {a^{v+1}r!t!(h+1)!g!}\\
&\hspace{12mm}\cdot[z^{u+1-r-t}]D_{hg}(z)\,
 A_{rh}^{(a)}B_{tg}^{(b)},                                \tag{3}
\\
\mathscr S_{ab}^{uv}\big|_{\mathrm{bdry}}
={}&\sum_{\substack{r,t\ge0\\r+t\le u}}
 \frac{(-1)^{u+v+t}u!}{a^{v+1}r!t!}
 [z^{u-r-t}]D_{0,v+1}(z)\,
 A_r^{-,(a)}B_{t,v+1}^{(b)}.                              \tag{4}
\end{split}
$$
The maximum $r,t$ is seven, and $h+1,g\le7$ where they contribute. These bounds are independent of $p$. All original factors $\phi,\sigma,\kappa_p,e_{uv}$ and $1/(v+1)$ remain as in R21 (3). In particular one must first use $S_{ab}=\phi(\mathscr S_{ab})$, and then the original source combination $\sigma S_{ab}-S_{ba}$; neither (3) alone nor an arbitrary alternating replacement is the reader.

## The two exact column expansions

Write $\mathrm{EH}(T)=\sum_{m\ge0}e_mT^m$ for the integral Artin–Hasse series, with $e_m=0$ for $m<0$. R25 gives the integral operator factorization before reduction. For $l=u+1-s$, the two R23 columns before their outer Frobenius are
$$
 a^{-i}[w^{sN+ip}]F_{a,i}(\Sigma(w)),\qquad
 a^{1-j}[w^{lN+jp-1}]F_{b,j-1}(\Sigma(w)).                 \tag{5}
$$
Here $0\le s\le u+1$, $0\le i\le v+1$, and $1\le j\le v+2-i$. In the first column, after assigning $Z$-degree $r$, write the $X$-degree as $kp-s$. The $Y$-degree is then $(s-r)p+i-k$.

For $h=i-k\ge0$, its exact contribution is
$$
 e_r(-1)^{s-r}a^{-h-1}\frac{i!}{(h+1)!}\,
 e_{(s-r)p+h}e_{(i-h)p-s}\,A_{rh}^{(a)}.                 \tag{6}
$$
Indeed $Y^p=-X$ makes the remaining $X$-power $(i-h)p-r$; $X^p=aL$ lowers $F_i$ to $F_{h+1}$. Formula (6) also covers the possible case $k=s=r=0$, by $X^pF_{i+1}=a(i+1)F_i$. The only apparent $F_8$ case has $u=s=0,v=6,i=7,j=1$ and its original weight is zero, so it can be omitted before expanding.

There is one additional case, $h=-1$, necessarily $r\le s-1$:
$$
 e_r(-1)^{s-r-1}i!\,
 e_{(s-r)p-1}e_{(i+1)p-s}\,A_r^{-,(a)}.                 \tag{7}
$$
In this case $Y^{(s-r)p-1}=(-X)^{s-r-1}Y^{p-1}$ and the remaining $L^i$ lowers $F_i$ to $i!f$. Every $h\le-2$ would require more than $i$ vertical derivatives and is zero.

The second column has just the contributions
$$
 e_t(-1)^{l-t}a^{-g}\frac{(j-1)!}{g!}\,
 e_{(l-t)p+g}e_{(j-g)p-l-1}\,B_{tg}^{(b)},
 \quad 0\le g\le j-1,\quad0\le t\le l.                  \tag{8}
$$
The same reduction gives $X^{(j-g)p-t-1}$, leaving $F_g$. Negative $g$ again gives too many vertical derivatives. These arguments use integral distributions before applying the residual identities, exactly as in R25; no division by $p$ is made in (6)–(8).

## The Artin–Hasse section identity

Define
$$E_h(z)=\sum_{m\ge0}e_{mp+h}z^m.$$
All subsequent calculations require only powers through degree eight. Since $p\ge11$, every Artin–Hasse index involved here is less than $9p\le p^2$. Its logarithmic derivative therefore gives
$$ne_n=e_{n-1}+e_{n-p}\pmod p.$$
Consequently, to the required precision,
$$
 (h-z)E_h(z)=E_{h-1}(z),\quad
 E_h(z)=\frac{E_0(z)}{\prod_{k=1}^{h}(k-z)}
 \quad(0\le h<p).                                      \tag{9}
$$
The same recurrence for negative subscripts, with negative coefficients zero, yields
$$
\begin{split}
E_{-s}(-z)&=z(z-1)\cdots(z-s+1)E_0(-z),\\
E_{-l-1}(z)&=(-1)^{l+1}z(z+1)\cdots(z+l)E_0(z).         \tag{10}
\end{split}
$$

The important cancellation is
$$E_0(-z)E_0(z)\equiv1\pmod{z^9}.                        \tag{11}$$
For completeness, $\mathrm{EH}(-w)\mathrm{EH}(w)=1$ since $p$ is odd. Taking its section of exponents divisible by $p$, and using (9), gives the inverse of the left side of (11) as
$$
1+z\sum_{t=1}^{p-1}
\frac{(-1)^t}
{\prod_{k=1}^{t}(k+z)\prod_{k=1}^{p-t}(k-z)}
=1+\frac{z^{p-1}}{(z^{p-1}-1)^2}.                       \tag{12}
$$
To verify the equality, the denominator of the $t$-summand is
$(-1)^{p-t}(z+t)(z^{p-1}-1)$, and
$\sum_{t=1}^{p-1}(z+t)^{-1}=-z^{p-2}/(z^{p-1}-1)$.
As $p-1\ge10$, this proves (11). The recurrences were needed only to degree eight, so no unsupported identity beyond the truncation enters this proof.

## Exact contraction with the original weights

Write
$$K_s(z)=\frac{z}{\prod_{k=1}^{u+1}(z+k-s)},\qquad
 C_0=(-1)^{u+v+1}u!(v+1)!.$$
The removable factor is canceled when $1\le s\le u+1$. R21's exact weight is
$$
 W(u,v;s,i,j)=
 \frac{C_0(-1)^i}{i!(j-1)!}
 [z^{v+2-i-j}]K_s(z).                                  \tag{13}
$$
As $l=u+1-s$, (10) gives the polynomial cancellation
$$
 K_s(z)E_{-s}(-z)E_{-l-1}(z)
 =(-1)^{l+1}z^2E_0(-z)E_0(z)
 \equiv(-1)^{l+1}z^2\pmod{z^9}.                        \tag{14}
$$

Insert (6) and (8) into (13). Summing over $i,j$ is the coefficient of
$(-1)^hz^{h+g}K_sE_{-s}(-z)E_{-l-1}(z)$.
The formally added $j=g$ term is zero because $e_{-l-1}=0$.
Thus this sum is exactly
$$(-1)^{h+l+1}\mathbf1_{h+g=v}.$$
The remaining sum over $s$ is
$$
 \sum_s(-1)^{s-r}e_{(s-r)p+h}e_{(l-t)p+g}
 =[z^{u+1-r-t}]E_h(-z)E_g(z)
 =[z^{u+1-r-t}]D_{hg}(z).                              \tag{15}
$$
Only $r\le s$, $t\le l$ contribute, giving $r+t\le u+1$.
Since $e_r=1/r!$, $e_t=1/t!$ in these ranges, collecting the sign and the powers of $a$ gives exactly (3).

For (7), $s\ge1$ and
$$
 \sum_{i\ge0}(-1)^ie_{(i+1)p-s}z^i=-E_{-s}(-z)/z.
$$
The $i,j$ contraction in (14) now gives
$(-1)^{l+2}\mathbf1_{g=v+1}$.
The remaining $s$-sum is
$$
 [z^{u+1-r-t}]E_{-1}(-z)E_{v+1}(z)
 =[z^{u-r-t}]D_{0,v+1}(z).                             \tag{16}
$$
Here $r\le s-1$ implies $r+t\le u$.
The factors $(v+1)!$ and $g!$ cancel, and the remaining sign is $(-1)^{u+v+t}$. This proves (4), with all boundary contributions retained.

## Meaning of the reduction

Equations (3)–(4) express every original normal coefficient using a fixed finite collection of invariant operators on the two fixed marked vector-extension functions. There are no remaining Artin–Hasse coefficients with indices depending on $p$; the powers $X^{p-r}$ and the actual characteristic-$p$ operators still depend on $p$.

Some zero entries can be checked directly: $A_{00}^{(d)}=af_d(O)=0$, $B_{00}^{(d)}=-f_d(O)^p=0$, and $A_0^{-,(d)}=f_d(O)^q=0$. These do not justify removing the entire boundary sum or the lower-$Z$ terms. In particular a value of a function at $O$ being zero does not imply its $Y$-derivative there is zero.

If both original usual primary groups are infinite, R19/R21 still force all six resulting original coefficients to vanish. No contradiction with (3)–(4) has yet been proved for infinitely many $p$. This result pays the coefficient-elimination step; the arithmetic nonvanishing step remains.
