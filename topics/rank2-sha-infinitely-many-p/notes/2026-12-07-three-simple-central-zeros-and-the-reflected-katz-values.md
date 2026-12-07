# Three simple central zeros and nonzero Katz values outside the interpolation range

Date: 2026-12-07 (Asia/Taipei). For each reciprocal character $\Phi_{5,\rho}$ of the [degree-17 Hecke computation](2026-12-07-the-two-degree-seventeen-hecke-characters-and-the-reflected-weights.md), the Katz value at $\Phi_{5,\rho}$ in the *original* ordinary CM type is nonzero at every good split $p>3$ away from 17. It is given by an algebraic multiple of the square of a fixed non-torsion point logarithm divided by a nonzero period. We prove the three required analytic ranks by interval arithmetic. The identification of the actual degree-17 negative Mellin moments with these Katz values remains open.

## 1. Newforms and certified central values

Write $\Phi=\Phi_{0,\rho}$ and $\nu=\Phi\chi_{17}$, where $\chi_{17}(\mathfrak a)=(\mathrm N\mathfrak a/17)$. Both have infinity type $(1,0)$ and primitive conductor $17\delta$ in $K=\mathbf Q(\sqrt{-3})$. Their restrictions to rational ideles are $\varepsilon_K\mathrm N$: on rational integers the finite character is reduction modulo 3 and $\chi_{17}((n))=1$. Hecke's theta-series theorem gives weight-two primitive newforms of level $3\,\mathrm N(17\delta)=2601=51^2$ and trivial nebentype. Their coefficients are real. For $-\rho/\gamma=\exp(2\pi i h/9)$ the three embeddings correspond to $h=1,4,7$.

Here each interval is closed and its endpoints have been rounded outwards. The first two columns use $f=\theta_\Phi$. The next three use $g=f\otimes(\cdot/17)=\theta_\nu$.

| $h$ | $f(i/51)$ | $L(f,1)$ | $g(i/102)$ | $g(2i/51)$ | $L'(g,1)$ |
|---:|---:|---:|---:|---:|---:|
| 1 | $[-0.83,-0.80]$ | $[1.00,1.03]$ | $[-0.52,-0.49]$ | $[0.11,0.14]$ | $[2.68,2.83]$ |
| 4 | $[3.52,3.55]$ | $[2.03,2.06]$ | $[1.75,1.78]$ | $[-0.46,-0.43]$ | $[2.37,2.52]$ |
| 7 | $[-2.72,-2.69]$ | $[0.55,0.58]$ | $[-2.51,-2.48]$ | $[0.61,0.64]$ | $[2.90,3.06]$ |

For the sign $W$ of a weight-two newform of this level and character, the Fricke relation gives $f(i/(51u))=W u^2 f(iu/51)$. Thus the nonzero fixed-point values give $W(f)=+1$, and the opposite signs at $u=2,1/2$ give $W(g)=-1$. The last column therefore proves that all three twisted characters have analytic rank one, while the first central values prove analytic rank zero for the untwisted characters.

The [standalone exact-interval certificate](../scripts/certify_degree17_character_ranks.mjs) reproduces the table using only integer operations. For a check of its construction take $a+b\omega$ in the angular sector $a> b\ge0$; every nonzero ideal has one such generator. Omit generators whose norms are divisible by 3 or 17. At $n=a^2-ab+b^2$ the contribution to the real coefficient of $f$ is
$$
 s_\delta(a+b\omega)\left[(a-b/2)\cos(2\pi hk/9)
                   -b\sqrt3\sin(2\pi hk/9)/2\right],
 \qquad \overline{a+b\omega}/(a+b\omega)=\pm r_\gamma^k\bmod17 .
$$
Multiplying by $(n/17)$ gives the coefficient of $g$. The coefficient bound $|a_n|\le d(n)\sqrt n\le2n$ follows by counting ideals. Put $c=2\pi/51$. Mellin integration and Fricke give $L(f,1)=2\sum a_n(f)e^{-cn}/n$ when $W=+1$, and $L'(g,1)=2\sum a_n(g) E_1(cn)/n$ when $W=-1$. Here $E_1(x)=\int_x^\infty e^{-v}dv/v$. For the derivative integrate the differentiated Fricke kernel on $u\ge1$ by parts to obtain this exponential integral.

All sums stop at $n=256$. Since $e^{-c/2}<941/1000$, the uniform Fricke tail bound $2\sum_{n>256}n(941/1000)^n$ is less than $1/100$. The two $L$-series tails are also below $1/100$, using $E_1(cn)\le e^{-cn}/(cn)$ there. Fixed-point interval arithmetic at scale $10^{12}$ encloses the entire finite computation. The only transcendental starting constant is enclosed by $3.141592653589<\pi<3.141592653590$ (also obtained from Machin's formula and alternating arctangent sums). Square the two given endpoints to enclose $\sqrt3$. Taylor expansions with absolute argument less than three for the sine and cosine, and less than one for the decays, have error below $10^{-12}$ at the specified truncations. For $E_1(x)=e^{-x}\int_0^\infty e^{-v}dv/(x+v)$, monotonicity supplies left and right Riemann bounds on $[0,20]$ at spacing $1/128$; the remaining integral is at most $e^{-20}/(x+20)$. The certificate propagates all rounding in both directions before adding the infinite-series tails.

## 2. The same-place Katz value of each reflected character

We have $\Phi_{5,\rho}=\nu^c$. Theorem 2 of Bertolini–Darmon–Prasanna applies to $\nu$. Their (1.6) is $\nu|_{\mathbf A_{\mathbf Q}^\times}=\varepsilon_K\mathrm N$, (1.7) is the sign $-1$ just proved, (1.8) holds because the discriminant is $-3$, and (1.9) asks that the different $(\delta)$ divide the conductor exactly once, as it does. Take a split prime $p$ prime to the conductor. The more restrictive list of quadratic fields used for a particular elliptic-curve restatement in their §3.6 is not a condition of Theorem 2.

Let $E_\nu$ denote the coefficient field, $B_\nu/K$ its attached CM abelian variety and $\omega_\nu$ a nonzero algebraic eigen-differential. The theorem gives a point $P_\nu\in B_\nu(K)$ of infinite order since $L'(\nu,1)\ne0$. With the embedding specifying the original ordinary CM type, it gives
$$
 \mathcal L_{\mathfrak p}(\Phi_{5,\rho})
   =\Omega_p(\nu^c)^{-1}\,\log_{\omega_\nu}(P_\nu)^2
                   \pmod{E_\nu^\times}.
$$
The notation means equality up to a nonzero multiplicative algebraic factor. The point line can be fixed independently of $p$: it has rank one over the coefficient field by the Gross–Zagier and Kolyvagin statement immediately preceding Theorem 2. [Bertolini–Darmon–Prasanna, pp. 2–3, Theorems 2 and 2.5](https://dept.math.lsa.umich.edu/~kartikp/research/bdp2.pdf).

For this three-dimensional variety one must also check the chosen eigen-coordinate of the logarithm. Here $E_\nu=\mathbf Q(\zeta_9)$. The values on principal generators congruent to one modulo the conductor already generate $K$; the value at $\gamma$ recovers a primitive ninth root. The six algebraic conjugates of the Galois character are distinct: the three of type $(1,0)$ differ on the order-nine subgroup and their complex conjugates have the other infinity type. At a rational auxiliary prime splitting in $E_\nu$, the Tate module of $B_\nu$ has these six distinct characters by the CM realization in BDP Theorem 2.5. The commutant has dimension six. Since the already present field $E_\nu\subset\operatorname{End}_K^0(B_\nu)$ has dimension six, this endomorphism algebra is exactly that field. Poincaré reducibility gives $K$-simplicity. The connected Zariski closure of the multiples of $P_\nu$ is consequently all of $B_\nu$: it is a positive-dimensional abelian subvariety defined over $K$.

If $\log_{\omega_\nu}(P_\nu)$ vanished, the full logarithm would lie in the proper algebraic hyperplane $\ker\omega_\nu$. It is a nonzero vector, since the local logarithm of an infinite-order point of an abelian variety over a finite extension of $\mathbf Q_p$ cannot vanish. The $p$-adic analytic subgroup theorem would put $P_\nu$ in a proper algebraic subgroup whose Lie algebra lies in that hyperplane, contradicting Zariski density. This proves the asserted nonvanishing of every one of the three Katz values. It uses only a linear statement about the logarithm, with no assertion of quadratic independence. [Fuchs–Pham, The $p$-adic analytic subgroup theorem revisited, Theorem 2.2](https://doi.org/10.1134/S2070046615020065); [Pham, Theorem 3, in a form including containment of the algebraic point](https://comptes-rendus.academie-sciences.fr/mathematique/item/10.5802/crmath.325.pdf).

The degree-17 computation supplies the exact unramified characters of the original $H_5$ theta lines. The theorem here evaluates the Katz function for those characters. Applying it to a true unit moment $\int_{\mathbf Z_p^\times}x^{-1}d\nu_{G}$ still requires the ordinary interpolation identity for that particular unary section, including its projected finite test vector and periods. Passing from such moments to the zero-mass derivative for $S$ would further require control of its actual additive convolution. The three nonzero squared logarithms here do not by themselves evaluate a quadratic combination of them.
