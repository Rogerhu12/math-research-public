# An external-prime product bound for the two fixed cubic Cartan rows

**Status.** Proved. These are bounds for the two specified rows at the original common coefficient place. Applications to an elliptic curve retain their stated rank and marking hypotheses; no absolute bound for the original exceptional primes follows here.

Let $p>3$, $p\equiv2\bmod3$, $k=(p+1)/6$, $n=(p-1)/2$, $F=\mathbf Q(\xi+\xi^{-1})$ with $\xi=\zeta_p$, and let $\mathfrak p$ be the unique prime of $F$ over $p$. Let $\beta,s$ be any fixed original parameters, $s\ne0$, and use the three trace subsets and the same coefficient embedding in both rows. Write
$$
 G=E_1-E_2,\quad B=2E_0-E_1-E_2,\quad C=(\zeta_3-\zeta_3^2)G .
$$
The following bounds concern the common vanishing of these two specified coordinates. Using them for an original elliptic curve retains the rank and marking hypotheses of the original Mordell-quotient argument.

## 1. The rational integers controlling external places

Put $e=k\bmod 2$, $d=\xi-\xi^{-1}$ and $U=G/d^e$. Both $B,U$ belong to $\mathcal O_F$. Put
$$
 M_B={|N_F(B)|\over p^k},\qquad M_G={|N_F(U)|\over p^{(k-e)/2}},\qquad
 J=N\big((B,U)\mathfrak p^{-(k-e)/2}\big).
 \tag{1}
$$
These are positive integers prime to $p$, independent of $\beta$ and $s$, and
$$
                         J\mid\gcd(M_B,M_G).                    \tag{2}
$$
For every rational prime $q\ge2p-1$, $q\equiv\pm1\bmod p$, set
$$
 m_q=\sum_{\mathfrak q\mid q}\min\big(v_{\mathfrak q}(B),v_{\mathfrak q}(U)\big).
$$
Then $m_q=v_q(J)$. A fixed coefficient place fails the joint-unit test precisely when its summand is positive. In particular
$$
 \prod_{\substack{q\ge2p-1\\q\equiv\pm1\bmod p}}q^{m_q}\mid J .
 \tag{3}
$$
After fixing one residual embedding and varying the additive frequency modulo sign, the number of bad frequencies at $q$ is at most $m_q$. Each actual bad frequency and its valuation are counted at the same place for both rows. Over all eligible $q$ their total number of sign pairs is at most $\lfloor\log J/\log(2p-1)\rfloor$. Any $q> M_B$, or any $q\nmid\gcd(M_B,M_G)$, is excluded.

Here are the descent details. Negating a trace sends $D_k(z,D)$ to $(-1)^kD_k(z,D)$, so it preserves the zero fiber and interchanges the other two just when $k$ is odd. Thus complex conjugation preserves $B$ and sends $G$ to $(-1)^k G$. If $k$ is odd the two opposite fibers pair up, and $G$ is an integral sum of differences $\xi^a-\xi^{-a}$. Each is $d$ times a polynomial integral in $\xi+\xi^{-1}$ by the elementary second-order recurrence. This proves integrality. The prime over $p$ of $\mathbf Q(\xi)$ has ramification index two over $\mathfrak p$. The Dickson moment valuations in the prior proof give orders $2k,k$ there for $B,G$ respectively, and $d$ has order one. This gives exactly the denominators in (1). At primes outside $p$ the element $d$ is a unit because $|N_{\mathbf Q(\xi)/\mathbf Q}(d)|=p$. At the eligible places the factor $\zeta_3-\zeta_3^2$ is also a unit.

A frequency change acts by a cyclotomic automorphism, multiplying $U$ in addition by a unit if $e=1$, since each conjugate of $d$ generates the same prime. Changing $\beta$ to $t\beta$ scales the traces by $t$ and multiplies $h$ by the quadratic character of $t$. If this reverses the two halves, inversion on the original torsor restores the half, preserves traces and interchanges the two nontrivial cubic labels. Consequently all three integers in (1) are independent of both original choices. Ideal containment gives (2). For eligible $q$, the Frobenius in $\mathrm{Gal}(F/\mathbf Q)=\mathbf F_p^\times/\{\pm1\}$ is trivial. All primes above $q$ have residue degree one and form a simply transitive set under this group. Varying the frequency modulo sign at a fixed embedding thus visits exactly once the corresponding primes of $F$ for a fixed frequency. This proves (3) and the counting assertions. Divisibility of both separate norms by $q$ is only a necessary condition, since their prime factors over $q$ may differ.

## 2. Bounds from both rows

For every such $p$,
$$
 \begin{aligned}
 M_B&\le p^{(p-5)/12}\left({p+1\over p-1}\right)^{(p-1)/4}
       < \sqrt{\mathrm e}\,p^{(p-5)/12},\\
 M_G&\le 3^{-(p-1)/4}p^{(p-2)/6}
                  \left({p+1\over p-1}\right)^{(p-1)/4}.
 \end{aligned}                                                   \tag{4}
$$
Indeed the three disjoint fibers each have $k$ points. The coefficient vectors for $B$ and $G$ take respectively the weights $(2,-1,-1)$ and $(0,1,-1)$, and both have sum zero. Parseval gives mean square over nonzero frequencies $p(p+1)/(p-1)$ for $B$ and $p(p+1)/(3(p-1))$ for $G$. The absolute values in each sign pair are equal. Take the geometric mean over $n$ pairs, bounding it by the root-mean-square. For $B$ their product is $|N_F B|$. For $G$ it is $p^{e/2}|N_F U|$ since the product of $|d|$ over these pairs is $\sqrt p$. Division by the respective exact own-prime factors gives (4). The integer $M_G$ can remove factors of $M_B$ via (2), although its displayed size bound is larger for sufficiently large $p$.

## 3. An exponential improvement on the same prime product

For $p>7$ and every real $0<r<1$, one has
$$
 \log M_B \le {p-5\over12}\log p+
 {p-1\over2}\left(
 \log{2\over1+r}-{r\over2}+
 {6\sqrt p\over p-1}{r\over1-r}\right).                         \tag{5}
$$
In particular, using $r=1-p^{-1/4}$,
$$
 \log J\le\log M_B
 \le {p-5\over12}\log p-{p-1\over4}+O(p^{3/4}) .               \tag{6}
$$
This is a bound on the full product in (3), including multiplicities, and on each of its prime factors.

The already identified cubic coordinate has
$$
 B(s)=\sum_x\psi\!\left({s\over2D}(x^3-3Dx)\right)
     =\sum_y\psi(y^3-3Du^2 y),\qquad u^3={s\over2D}.
$$
Cubing is bijective in $\mathbf F_p^\times$. Fix the standard $\psi$ by conjugacy. The frequencies of the original norm therefore visit precisely the parameters of the quadratic map $u\mapsto-3Du^2$, with the two signs of $u$ giving the same trace. Counting all Airy parameters without this quadratic restriction would not compute this norm.

For $p>7$ the cubic Airy sheaf for $y^3+t y$ is lisse of rank two on the affine line, has break $3/2$ at infinity and geometric group $\mathrm{Sp}_2=\mathrm{SL}_2$. A geometrically constant normalization gives weight zero and Frobenii in $\mathrm{SL}_2$; its complex scalar on degree-one traces has absolute value $1/\sqrt p$. These are Katz's Theorems 17, 19 and Corollary 20, including Remark 21 on the cubic case. Pull back to $\mathbf G_m$ by the above scaled square map. Its geometric fundamental group has image of index at most two in that of the target $\mathbf G_m$, so the Zariski closure of the image remains the connected $\mathrm{SL}_2$. The pullback is unramified at zero and has upper breaks at most three at infinity by tame pullback. In particular higher ramification groups above break three act trivially on every symmetric power.

Write $2\cos\theta_u$ for the trace of the normalized Frobenius class, which has absolute value $|B(s)|/\sqrt p$. Write $\chi_j$ for the character of $\mathrm{Sym}^j$ of the standard representation of $\mathrm{SU}_2$ and let $\mathbb E$ average over $u\in\mathbf F_p^\times$. For $j\ge1$,
$$
             |\mathbb E\chi_j|\le3(j+1){\sqrt p\over p-1}.       \tag{7}
$$
Indeed $\mathrm{Sym}^j$ has no trivial subquotient for this geometric monodromy. Thus $H_c^2=0$ by duality and $H_c^0=0$ on the affine connected curve. The Grothendieck–Ogg–Shafarevich formula on $\mathbf G_m$ gives $\dim H_c^1=\mathrm{Swan}_\infty\le3(j+1)$, since $\chi_c(\mathbf G_m)=0$. The trace formula and Deligne's weight bound on $H_c^1$ give (7), uniformly in the scalar $-3D$ and in $j$.

For $h\ge1$, $2\cos(2h\theta)=\chi_{2h}-\chi_{2h-2}$. Since $\chi_0=1$, (7) yields
$$
 \left|\mathbb E\cos(2h\theta)+\tfrac12\,\mathbf1_{h=1}\right|
 \le {6h\sqrt p\over p-1}.
$$
For $|z|=1$ we have $|1+z|/|1+rz|\le 2/(1+r)$, as follows by squaring, with equality at $z=1$. Set $z=\exp(2i\theta)$. Expand $\log|1+rz|$ by the absolutely convergent series with coefficients $(-1)^{h+1}r^h/h$. Its mean is at most $-r/2+6\sqrt p\,r/((p-1)(1-r))$. The valuation at $p$ already proves that every $B(s)$ is nonzero. Taking real logarithms and summing now gives (5), using $n/2-k=(p-5)/12$. This one-sided estimate needs no lower bound for very small complex conjugates.

The coefficient calculation gives no uniform exclusion within the interval allowed by (4) and (5), and gives no absolute bound for the original exceptional $p$.

### References

- The same two coordinates and the unmodified cubic sum are in [the fixed Pries–Ulmer coordinates](../notes/2026-12-09-exact-pries-ulmer-coordinates-for-the-two-fixed-cartan-rows.md), §§3–7. The completely split fibers and exact valuations are in the Dickson-fiber note committed as [99754b94072e](https://github.com/Rogerhu12/math-research-public/commit/99754b94072ed364c0ca6e280d44647390cd80f8).
- N. M. Katz, *On the monodromy groups attached to certain families of exponential sums*, Duke Math. J. 54 (1987), 41–56, Theorems 17 and 19, Corollary 20 and Remark 21. [Author's PDF](https://web.math.princeton.edu/~nmk/old/monofam.pdf). His [1997 correction](https://web.math.princeton.edu/~nmk/old/corrmono.pdf) repairs the proof of Proposition 1.
- P. Deligne, *La conjecture de Weil. II*, Publ. Math. IHÉS 52 (1980), 137–252, Theorem 3.3.1 on weights of compactly supported direct images. [Published article](https://www.numdam.org/articles/10.1007/BF02684780/).
