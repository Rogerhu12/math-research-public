# R1254 — The full fourth tame digit and its two short binomial blocks

Fix $p\equiv5\bmod222$, sufficiently large as in [R1252](../results/R1252-an-exact-selmer-bound-from-the-native-tame-coordinates.md), $q=p^2$, $M=q-1$, and $j=1,3$. Retain $w=w_j$ on $E_0:y^2=x^3+1$. Write $z=\int dx/(2y)$, $\ell(Y)=z$ in the strict parameter with $[-p]Y=Y^q-pY$, and
$$
 G^\pm=\sum_T w(T)^{\pm1}\mathcal E_1^*(T+P),\qquad
 g^\pm_{a-1}=[Y^{a-1}]G^\pm(P(Y))\,dz/dY,\qquad
 B_{a-1}=[z^{a-1}]G^-(P(z)).
$$
The $g,B$ here are before $(5)$-smoothing. These are the same sources as in the [third-digit calculation](../notes/2026-12-07-the-automatic-second-digit-and-the-weight-p-test-for-the-third-tame-digit.md). The genuine necessary fourth-place condition is
$$
 |\Sha(E_{37^j}/\mathbf Q)[p^\infty]|=\infty
 \quad\Longrightarrow\quad
      g^-_{p-1}-p^2g^-_{q+p-2}=0\pmod {p^4}.                        \tag{1}
$$
The second coefficient is unconditionally divisible by $p$. Equations (4)–(8) compute its remaining digit from short binomial and harmonic inputs, fixed original marked coordinates and a coefficient of a polynomial product. The final coefficient index has order $p^2$.

## The exact two corrections

Choose a primitive $p$-point with strict coordinate $\varpi$, $\varpi^M=p$. On the angular $p$ projection of the full logarithm, $(5)$-smoothing just multiplies the unsmoothed value by the unit $25+[5]_{\rm Teich}^{\,p}$, up to the common inversion sign. Indeed multiplication by $5$ on the marked arguments has weight $-1$, and on the division points equals multiplication by its Teichmüller lift. Reindexing the angular sum gives the claimed factor, congruent to $30$ modulo $p$; constants of individual germs have zero projection. The factor acts on full division-point values. The individual Taylor coefficients after smoothing can have other multipliers.

After the Frobenius on the second embedding, $v_p(y)\ge4$ follows from the infinite-primary hypothesis by R1252. Before this valuation-preserving Frobenius and up to the preceding unit and fixed CRT units, the value is
$$
 \sum_{i\ge0}\frac{p^{i+1}}{p+iM}\,g^-_{p+iM-1}.
$$
For $3\le i<p$ the denominator is a unit; for $i\ge p$, $p+iM<p^{i-2}$ gives $v_p(p+iM)\le i-3$. Only $i=0,1,2$ enter modulo $p^4$.

Apply Cartier to the original $\mathcal L^+=G^+\eta$, with $\eta=dY$ in the special fibre. The unit-germ logarithmic derivatives give $C(\mathcal L^+)=\mathcal L^-$. For every $d\ge0$ this yields
$$
 h_{1+dp}^{1/p}=\operatorname{res}_O Y^{-(1+dp)p}C(Y^{dp}\mathcal L^+)
                =\bar g^-_{p+dM-1}.
$$
The original [R1231](../results/R1231-two-native-inert-directions-and-one-low-coefficient.md) proves $h_{1+p}=0$ and $h_{1+2p}=h_3$, with $h_3=0$ under the infinite-primary hypothesis. This kills $i=2$ at its complete required precision. Since $g^-_{p+M-1}\in p\mathcal O$, the multiplier $(p+M)^{-1}$ in the $i=1$ term may be replaced by $-1$ after multiplication by $p^2g^-_{p+M-1}$ modulo $p^4$. This proves (1).

The equivalent horizontal condition is $B_{p-1}-p^2 B_{q+p-2}=0\bmod p^4$. Indeed $\ell(Y)=Y+cY^q+O(Y^{2q-1})$ with $c=-1/(p(1-p^{q-1}))$, whence $g^-_{p-1}=B_{p-1}$ and $g^-_{q+p-2}=B_{q+p-2}+(p+M)cB_{p-1}$. Since $B_{p-1}\in p^2\mathcal O$ unconditionally and $g^-_{q+p-2}\in p\mathcal O$, also $B_{q+p-2}\in p\mathcal O$. Either congruence first requires $B_{p-1}\in p^3\mathcal O$; the extra term $p^2(p+M)cB_{p-1}$ then vanishes modulo $p^4$. In the ordered six-target chart the two bare horizontal coefficients are $\pi_j(T_p^-)/(p-1)!$ and $\pi_j(T_{q+p-1}^-)/(q+p-2)!$ times the same $-54\varepsilon^-_j$. The second factorial has valuation $p+1$. Divisibility by $p^4$ of the first column alone does not follow.

## Extraction in the original elliptic coordinate

At $O$ choose $s=x^{-1/2}=z+O(z^7)$, $u=s^6$, $y=-s^{-3}(1+u)^{1/2}$. Put
$$
 b_i=(-1)^i4^{-i}{2i\choose i},\quad b(u)=(1+u)^{-1/2},\quad
 H(u)=\sum_{i\ge0}\frac{b_i}{6i+1}u^i,\qquad z=sH(u).
$$
Define the original functional
$$
 {\cal K}_h(U)=-6\sum_{T/\mu_6} w(T)^{-1}x_Ty_T
       [u^h]\frac{b(u)U(u)}{1-x_T^3u}.                              \tag{2}
$$
In the zeta addition formula the $y(P)$ terms cancel against the odd character. On expanding $(x(P)-x_T)^{-1}$, the opposite character retains precisely powers $1\bmod3$ of $x_T$. Its constant zeta sum vanishes by unit type. Hence $G^-=-6\sum w(T)^{-1}x_Ty_T\,x(P)/(x(P)^3-x_T^3)$ in characteristic zero. All $T$ in (2) are the original tame marks with good coordinates outside fixed exceptions.

Write
$$
 k=(p-5)/6,\quad l=k+1,\quad K=(q-1)/6,\quad J=K+k=pl-1,\quad n=p+M .
$$
Residue change of variable in $G^-\eta/Y^a$, using $\eta=b(u)\,ds$, gives
$$
                  g^-_{p-1}={\cal K}_k(H^{-p}).                      \tag{3}
$$
For $a=n$, $Y=\ell^{-1}(sH)=sH-c(sH)^q+O(s^{2q-1})$, so before reduction
$$
         g^-_{n-1}={\cal K}_J(H^{-n})+nc\,{\cal K}_k(H^{-p}).
$$
Only one coefficient of $H$ through $J$ is nonintegral. If $p\mid6i+1$, the low base-$p$ digit of $i$ is $r_*=(5p-1)/6>(p-1)/2$, so the carry when doubling $i$ supplies at least one factor $p$ in $b_i$. If $q\mid6i+1$, this range forces $i=K$. At $K=pk+r_*$ there is exactly one carry. Thus $h_K=b_K/q$ has valuation $-1$. Put $F=H-h_Ku^K$ through $J$. Integrality of $Y(s)$ at degree $q$ gives $c-h_K\in\mathcal O$ and $p h_K=-1\bmod p$.

Since $2K>J$, the correction to $F^{-n}$ is exactly $-nh_Ku^K H^{-(q+p)}$ through $J$. Through $k<p$, $H^{-q}=1-q\log H\bmod p^3$ with integral logarithm coefficients. Substitution gives the terms $n(c-h_K){\cal K}_k(H^{-p})$ and $nqh_K{\cal K}_k(H^{-p}\log H)$. The former vanishes modulo $p^2$ by (3) and the unconditional second-digit result. In the latter $nqh_K=p\bmod p^2$ and $H^{-p}=1\bmod p$ through $k$. Therefore
$$
 \boxed{\quad g^-_{q+p-2}=
       {\cal K}_J(F^{1-p-q})+p\,{\cal K}_k(\log H)\pmod {p^2}.\quad} \tag{4}
$$
The plus sign, the deleted coefficient, and the lower logarithm in (4) all come from the strict coordinate.

## The two binomial blocks

Here is the full input $F,b\bmod p^2$ for (4). Set $v=u^p$, $\epsilon_r=1$ when $2r\ge p$, otherwise zero, and $c_4=4^{1-p}$. Put
$$
 A_r=2\left(\sum_{\substack{1\le t\le2r\\p\nmid t}}t^{-1}
                        -\sum_{t=1}^r t^{-1}\right).
$$
For $0\le i\le k,\ 0\le r<p$ one has the relative congruence
$$
 b_{pi+r}=b_r b_i c_4^i (2i+1)^{\epsilon_r}
                  (1+pi A_r+O(p^2)).                               \tag{5}
$$
In fact the units in a complete block $(hp+1)\cdots(hp+p-1)$ have product $(p-1)!$ modulo $p^2$, since $\sum_{a=1}^{p-1}a^{-1}=0\bmod p$. Applying this to the stripped factorials proves $\binom{2pi}{pi}/\binom{2i}{i}=1\bmod p^2$. The remaining numerator factors are $1+2pi/t$ for $t\le2r$, and the denominator factors are $(1+pi/t)^2$ for $t\le r$. Isolate the factor $t=p$ in the numerator if present. This proves (5), including the relative precision when $p\mid b_r$.

For $r\ne r_*$ divide (5) by $6r+1$ and replace $A_r$ by $A_r-6/(6r+1)$ to obtain $[u^{pi+r}]F\bmod p^2$. For $r=r_*$ and $i<k$ divide the right side of (5) by $p(6i+5)$: $b_{r_*}/p$ and $6i+5$ are units. At $(i,r)=(k,r_*)$ the coefficient of $F$ is zero by construction. This exhausts the rows through $J$.

For the nonlinear exponent define
$$
 A(u)=\sum_{r=0}^{(p-1)/2}\frac{b_r}{6r+1}u^r,\quad
 C(v)=\sum_{i=0}^k b_i v^i,\quad
 D(v)=\sum_{i=0}^{k-1}\frac{(2i+1)b_i}{6i+5}v^i,\quad
 \beta=b_{r_*}/p .
$$
The two surviving blocks of (5) give
$$
 F(u)= A(u)C(v)+\beta u^{r_*}D(v)\pmod{p,u^{J+1}}.                \tag{6}
$$
Form the integral polynomial $\Delta_A=(A(u)^p-A(u^p))/p$ over $\mathbf Z_{(p)}$. In the truncated ring $u^{J+1}=0$ one has
$$
 F^{1-p-q}=\frac{F}{H(v)}
 \left[1-p\left\{\frac{\Delta_A}{H(v)}+\log H(v)+\log C(v)
  +\log\left(1+\frac{\beta u^{r_*}D(v)}{A(u)C(v)}\right)\right\}\right]
                                         \pmod{p^2}.                \tag{7}
$$
Indeed $F(u)^q=F(v)^p\bmod p^2$ by Frobenius followed by a $p$th power, and $F(v)=H(v)=A(v)$ through $u^J$. Thus $F^{-q}=1-p\log H(v)\bmod p^2$. For $F^{-p}$ any integral lift of (6) suffices; factor out $A(u)C(v)$. Now $A(u)^{-p}=H(v)^{-1}(1-p\Delta_A/H(v))\bmod p^2$. In the two remaining inverse $p$th powers use $(1+U)^{-p}=1-p\log(1+U)\bmod p^2$: for $C(v)$ the final possible logarithmic power is $k<p$; for the last logarithm it is $\lfloor J/r_*\rfloor<p$. This proves (7), including every carry and the unique exceptional digit of (5). The formula uses the truncations before putting any marked coordinate into the coefficient sum.

One full value of the short polynomial in (7) already has a fixed marked interpretation. In the residue field,
$$
 -\frac{x_T^{(3p-1)/2}}{y_T^p}\,A(x_T^{-3})=R_{\rm dyad}(T)
        =C_p\bigl(\mathcal E_1^*(T)-W(T)\bigr)^p,\qquad W=-x^2/y.   \tag{8}
$$
For the first equality reverse the coefficients of $A$. There $b_{(p-1)/2-i}=\binom{(p-1)/2}i\bmod p$ and $6((p-1)/2-i)+1=-2(3i+1)\bmod p$. This gives formula (1) of the [dyadic elliptic primitive](../notes/2026-12-07-rational-primitive-for-the-inert-plus-four-coefficients.md) with $f(x)=x^3+1$. For the second equality, (7) of that proof and $n\equiv1\bmod\operatorname{ord}(T)$ give $S_p(T)=C_p\mathcal E_1^*(T)^p$, using $D\log\psi_n/n=\mathcal E_1^*(nT)-n\mathcal E_1^*(T)$ off the divisor. Use the same auxiliary $n$ fixing all $T-D$ with $D\in E[2]$. By its (6), $R(T)$ averages the three nonzero dyadic translates of $S_p$. The corresponding average of $\mathcal E_1^*(T-D)$ is $(2\mathcal E_1^*(2T)-\mathcal E_1^*(T))/3=\mathcal E_1^*(T)+x_T^2/y_T$ by the doubling distribution and addition formulas. Here \(R_{\rm dyad}\) is the dyadic primitive of the cited note, not the different canonical primitive \(D^{p-2}x\) used in R1245–R1248. Formula (8) leaves the omitted tails of the products in (4) and (7) to be controlled. Nonvanishing of (1)'s left-hand residue for infinitely many primes on either fixed curve remains open.


## A complete short prefix and an independent exact check

There is a useful full-polynomial consequence of the same notation. Set
\[
 C_k(u)=\sum_{i=0}^k b_i u^i,\qquad
 \gamma=3(2k+1)b_k,\qquad h=(p-1)/2.
\]
Then
\[
 \boxed{\quad
 (1+u)^{h+1}C_k(u)=1+\gamma u^{k+1}A(u)
       \quad\text{in }\mathbf F_p[u].\quad}                         \tag{9}
\]
This is an equality of entire polynomials, of degree \((2p-1)/3<p\). To prove it, the binomial recurrence gives
\[
 2(1+u)C_k'(u)+C_k(u)=(2k+1)b_k u^k.
\]
Also \(A+6uA'=\sum_{r=0}^h b_ru^r=(1+u)^h\bmod p\), and
\(6(k+1)=p+1\). Thus the derivatives of the two sides of (9) agree. Both constant terms are one, and their degree is less than \(p\); this proves (9). The polynomial \(C_k\) itself therefore has a fixed marked evaluation through \(A\) and (8). The truncation of a product or logarithm in (4) and (7) is still taken before evaluation.

The root independently computed the original central binomial coefficients as exact integers, then checked the relative congruence (5) to absolute precision \(p^{2+\epsilon_r}\), every coefficient of (6), and every coefficient of the full nonlinear identity (7) modulo \(p^2\). The [standalone check](../scripts/check_fourth_tame_binomial_blocks.js) uses no elliptic-curve values and does not reuse an implementation of the block formula to create its input coefficients. It also checks (9) as a polynomial identity.

| \(p\) | cutoff \(J\) | relative rows checked | deleted index \(K\) |
|---:|---:|---:|---:|
| 11 | 21 | 22 | 20 |
| 17 | 50 | 51 | 48 |
| 23 | 91 | 92 | 88 |
| 29 | 144 | 145 | 140 |
| 41 | 286 | 287 | 280 |
| 47 | 375 | 376 | 368 |

All 973 relative rows and all complete truncated identities passed. These small inert primes verify the universal binomial algebra; they are not claimed to satisfy the original \(37\)-ray hypotheses or to establish any prime-density assertion.

Together with R1252, a failure of (1) on one of the two fixed curves forces finiteness of its entire usual primary group. The converse arithmetic strengthening in the amended R1252 shows that such a successful test in fact forces rank two and \(\Sha[p^\infty]=0\). The necessary infinitude of successful study primes remains unproved.
