# Integral original invariants and bounded powers of a fundamental unit in a complex cubic field

Let $E/\mathbf Q$ be non-CM with integral $J=j(E)$, and let $N=\prod_{p>37}p^{a_p}>1$ be any product of attained nonsplit-normalizer levels of this same curve. Its nonzero 2-torsion is irreducible. Let $F$ be its cubic 2-division field, assume that $F$ has signature $(1,1)$, and write $R_F$ for its ordinary regulator and $\Delta_F=|\operatorname{disc}F|$. In the notation of [the marked pole ideal theorem](R2119-the-marked-pole-ideal-in-the-cubic-two-division-field-and-a-quadratic-discriminant-bound.md), assume that the canonical element $T$ is an **ordinary** unit. It suffices that 2 have only one place in $F$, or that $v_2(J)>8$. The conclusion does not assert this unit property in the other dyadic cases.

Choose the fundamental unit $\varepsilon$ positive and greater than one in the real embedding, so $R_F=\log\varepsilon$. There is an effective absolute constant $C$ such that

$$
             T=\pm\varepsilon^n,\qquad 0<|n|\le C,\qquad
             h(J)\ll R_F.                                      \tag{1}

$$
Let $d_T$ be the degree of the compositum of the actual Cartan quotient quadratic fields of the chosen levels. Then, with effective absolute constants,

$$
 \frac{N}{d_T}\ll R_F,\qquad
 h_F\frac{N}{d_T}\ll \sqrt{\Delta_F}\log^2(2\Delta_F),\qquad
 \Delta_F\gg\frac{(N/d_T)^2}{\log^4(2N)}.                         \tag{2}

$$
In particular, for a single attained prime power $N=p^a$, $d_T=2$, and

$$
                         \Delta_F\gg \frac{p^{2a}}{\log^4(2p^a)}. \tag{3}

$$
The same form holds with its appropriate constant when $d_T$ is bounded, including the common-quotient case. For unrestricted mixed levels it implies $\Delta_F\gg_\epsilon N^{2-\epsilon}$. The factor $\log R_F$ in the previous ordinary integral height estimate has been removed; no upper bound on the varying regulator or field discriminant is assumed.

## 1. The fundamental-unit exponent

For the three 2-abscissae $x_i$, put

$$
 T_i=\frac{(x_i-x_j)(x_i-x_k)}{(x_j-x_k)^2},\qquad
 \lambda=\frac{x_2-x_1}{x_3-x_1}.

$$
The exact identities, proved in the marked pole ideal theorem, are

$$
 T^3-(J/256-3)T^2+3T+1=0,\quad
 J=256(T+1)^3/T^2,\quad
 N_{F/\mathbf Q}T=-1,\quad T_2/T_3=-\lambda^3.

$$
The fixed degree-three rational map gives

$$
                         3h(T)=h(J)+O(1).                      \tag{4}

$$
The constant is absolute. One can also see this directly from the primitive polynomial obtained by multiplying the displayed cubic by $256\operatorname{den}(J)$: its coefficient gcd divides 256, and its logarithmic Mahler measure differs by a bounded amount from its maximum coefficient logarithm.

Since $T$ is an ordinary unit and $F$ has unit rank one, write $T=\pm\varepsilon^n$. Its nonrationality excludes $n=0$. The other conjugates of the positive real unit $\varepsilon$ have absolute value $\varepsilon^{-1/2}$; hence

$$
                         3h(T)=|n|R_F=h(J)+O(1).               \tag{5}

$$
The regulator has an effective absolute positive lower bound: every nontrivial cubic unit has an effective degree-three height gap, obtained, for example, from bounded-degree primitive-polynomial enumeration below a fixed positive height threshold.

Because $J$ is integral, $H=h(J)=\log^+|J|$. Outside an absolutely bounded range of $H$, the fixed degree-six Legendre map permits a labeling for which

$$
 |\lambda-1|\ll e^{-H/2},\qquad |\lambda^6-1|\ll e^{-H/2}.       \tag{6}

$$
Indeed its only poles are $0,1,\infty$, all of order two; its six labeling transformations permute them. The bounded range is absorbed using the regulator lower bound.

For the corresponding two conjugates of the fundamental unit set
$\gamma=\varepsilon_2/\varepsilon_3$. It lies in the normal closure of $F$, which has degree at most six, and

$$
                    h(\gamma)\le 2h(\varepsilon)=2R_F/3,
                    \qquad \lambda^6=\gamma^{2n}.              \tag{7}

$$
If $\gamma$ is a root of unity, its order is absolutely bounded by its degree. Equation (7) then puts $\lambda$ in an absolutely bounded finite set of roots of unity. The possible $J$'s, their heights, and by (5) the exponents $n$ are absolutely bounded. The same conclusion holds if $\gamma^{2n}=1$.

Otherwise take the principal logarithm of $\gamma$ and choose an integer $k$, with $|k|\le |n|+1$, so that

$$
 \Lambda=2n\log\gamma-2k\log(-1),\qquad
 \operatorname{Im}\Lambda\in[-\pi,\pi].

$$
For (6) sufficiently small, this is the logarithm of $\lambda^6$ near zero. It is nonzero and satisfies $|\Lambda|\ll e^{-H/2}$. The published complex Baker–Wüstholz bound for these two arguments, of degree at most six, gives

$$
          H\ll (1+R_F)\log(2+|n|).

$$
The exact form and its primary reference are recorded in [the cubic regulator theorem, §2](R2119-the-regulator-of-the-original-two-division-cubic-field-and-the-entire-exceptional-level.md). Only the two logarithms in the displayed form are used here. In particular its exponent parameter is $O(1+|n|)$, not a bound on $H$ that introduces an extra $\log R_F$.

Use (5) and the absolute regulator lower bound to divide by $R_F$. This gives

$$
                          |n|\ll \log(2+|n|).

$$
An effective absolute upper bound for $|n|$ follows, proving (1).

## 2. The full attained level and its genuine quotient degree

The [original period bound, R1838 (1)](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md), using the actual quotient compositum, gives

$$
        N/d_T\ll 1+H+\log d_T\ll R_F+\log d_T.                 \tag{8}

$$
Its domain is the same original curve and all its chosen attained prime powers. No artificial common Galois layer is substituted. Since every chosen prime is at least 41,

$$
 d_T\le 2^{\omega(N)}\le N^\eta,\qquad
                 \eta=\frac{\log 2}{\log 41}<1.

$$
Thus $N/d_T\ge N^{1-\eta}$, whereas the last logarithmic term in (8) is $O(\log N)$. For sufficiently large $N$ it can be absorbed into the left side of (8); the bounded remaining values are again absorbed by the positive lower bound on $R_F$. This proves the first inequality of (2).

Multiply it by $h_F$ and use the effective published cubic estimate
$h_FR_F\ll\sqrt{\Delta_F}\log^2(2\Delta_F)$, whose precise Louboutin reference and normalization are given in [the cubic regulator theorem, §3](R2119-the-regulator-of-the-original-two-division-cubic-field-and-the-entire-exceptional-level.md). This gives the second inequality. For the last inequality, if $\Delta_F\ge N^2$ it is immediate. Otherwise $\log(2\Delta_F)\ll\log(2N)$, and the second inequality, with $h_F\ge1$, gives the result. Finally $d_T\le2^{\omega(N)}\ll_\epsilon N^\epsilon$ gives the mixed-level exponent.

These assertions apply only to the stated integral, complex cubic, ordinary-unit situation. Nonintegral pole generators, two-dimensional ordinary unit groups, and the dyadic $S$-unit cases need their own bounds. The remaining varying fields and their possible large regulators still do not give an absolute exceptional-prime bound.
