# R1761 — The cyclotomic filtration of the minimum orbit index and every cyclic capitulation factor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-cyclotomic-filtration-of-the-minimum-orbit-index-and-every-cyclic-capitulation-factor.md)。以下保留全部证明正文。

# The cyclotomic filtration of the minimum orbit index and every cyclic capitulation factor

Use the setting of [the cyclic orbit index theorem](../notes/2026-12-10-the-minimum-index-of-one-actual-heegner-orbit-in-the-entire-cyclic-trace-kernel.md) and [the point norm and capitulation theorem](../notes/2026-12-10-exact-largest-cyclic-capitulation-and-smallest-point-norm-at-every-depth.md). Thus $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$, and $p$ is a sufficiently large prime split in $F$ and $\mathbf Q(\sqrt{-3})$. Write
$$
 T=\Sha(E/\mathbf Q)[p^\infty]\simeq(\mathbf Q_p/\mathbf Z_p)^\delta
                 \oplus\bigoplus_{i=1}^f(\mathbf Z/p^{a_i})^2,\qquad
     a_1\le\cdots\le a_f,\quad s_i=\sum_{l=1}^i a_l,\quad
     s_0=0,\quad w=s_f .
$$
Take the full rational orbit fields $D/F$ of degree $p^B$ from those results, with $G=\langle\sigma\rangle$. Put $v=\sigma-1$, $z=(\sigma-\sigma^{-1})/2$, $N=\sum_{g\in G}g$, and $M_L=E(L)^\wedge_p$. Write
$$
     J_D=\ker(N:M_D\to M_F)/\mathbf Z_p[G]P_D,\qquad
     C_D=\ker(T\to\Sha(E/D)[p^\infty]),\qquad U_D=NM_D/p^B M_F
$$
with $P_D$ the actual conductor trace. Set $d=2+\delta+2f$.

For **every** $B\ge1$, without any bound on $\delta+2f$ relative to $p$, we have
$$
 \boxed{\qquad j_B:=\min_D \operatorname{length}_{\mathbf Z_p}J_D
                   =B\delta+2\sum_{i=1}^f\min(B,s_i).\qquad}        \tag{1}
$$
On an attaining tower chosen by the alternating path of the index theorem, the dual of the quotient $J_D$ has a filtration with successive factors, in order of successive quotients from the top,
$$
        \mathbf Z_p[\zeta_{p^b}]/(\zeta_{p^b}-1)^{m_b},
             \qquad m_b=\delta+2\#\{i:s_i\ge b\},\quad 1\le b\le B.
                                                                    \tag{2}
$$
These factors give lengths even when individual factors have exponent greater than $p$. We make no splitting assertion about this filtration. With $j_0=0$, the differences $j_b-j_{b-1}=m_b$ recover every finite partial sum $s_i$ by its drop at $s_i+1$, and their eventual value is the divisible corank.

Put
$$
  u_i=\min(B,s_{i+1})-\min(B,s_i)\quad (0\le i<f),\qquad
  u_f=B-\min(B,w).
$$
Along the same tower, choose the last free residual vector outside the old point plane when $\delta>0$, as in the capitulation theorem. Then
$$
 \boxed{\quad
 C_D\simeq\begin{cases}
       \displaystyle\bigoplus_{i=0}^{f-1}\mathbf Z/p^{u_i} &\delta=0,\\[4pt]
       \displaystyle\bigoplus_{i=0}^{f}\mathbf Z/p^{u_i}   &\delta>0.
                \end{cases}
 \qquad U_D\simeq\begin{cases}
             \mathbf Z/p^{u_f}&\delta=0,\\
             0&\delta>0 .
                   \end{cases}
     \quad}                                                        \tag{3}
$$
All these formulas hold at every depth up to an arbitrary prescribed maximum depth in a single cyclic tower. In particular the finite factors enter the maximally attained restriction kernel one at a time, each attaining its full length before the next starts.

## Removing one cyclotomic factor

Let $\mathcal O=\mathbf Z_p[[v]]$, $\phi_b=\Phi_{p^b}(1+v)$ and $\nu_B=\prod_{b=1}^B\phi_b$. Thus $R=\mathbf Z_p[G]/(N)=\mathcal O/(\nu_B)$. Use the monomial ideal
$$
 \widetilde I=(p^{s_i}z^{2(f-i)}:0\le i\le f)\ \subseteq\mathcal O,\qquad
 \mathfrak a_t=(\widetilde I:p^t)\quad(t\ge0).
$$
We may replace $z$ by $v$ in the ideal since they differ by a unit. Membership of a series in $\mathfrak a_t$ requires exactly that the coefficient of $v^k$ be divisible by $p^{\max(e_k-t,0)}$, with
$$
                  e_k=s_{\max(f-\lfloor k/2\rfloor,0)} .
$$
Every two steps the positive threshold drops by at least one until reaching zero. Consequently for every $b\ge1$,
$$
                   (\mathfrak a_t:\phi_b)=\mathfrak a_{t+1}.
                                                                    \tag{4}
$$
Indeed $\phi_b=p\,U+v^{p^{b-1}(p-1)}$ with $U(0)=1$ an integral unit, by reduction modulo $p$ and the value at zero. Dividing by $U$, the multiplier becomes $p+v^l V$ with $l\ge2$ and $V$ integral. If $x$ is in $\mathfrak a_{t+1}$ then both terms times $x$ are in $\mathfrak a_t$. Conversely if the product is in $\mathfrak a_t$, compare its coefficients in increasing order. At degree $k$ the part from $v^l Vx$ already meets the threshold by the induction hypothesis through degree $k-l$, so the term $p x_k$ does as well. This proves (4). Moreover
$$
                  (z^\delta\mathfrak a_t:\phi_b)
                             = z^\delta\mathfrak a_{t+1},
$$
since $\phi_b$ has nonzero constant and hence does not increase the order in $v$.

By the index theorem the minimum is attained with dual $R/(z^\delta I)$, $I$ the image of $\widetilde I$ in $R$. Starting with this module, for $b=1,\ldots,B$ apply the exact sequence
$$
 0\to\mathcal O/(z^\delta\mathfrak a_b,\prod_{r>b}^B\phi_r)
    \xrightarrow{\ \phi_b\ }
    \mathcal O/(z^\delta\mathfrak a_{b-1},\prod_{r\ge b}^B\phi_r)
    \longrightarrow\mathcal O/(z^\delta\mathfrak a_{b-1},\phi_b)
    \to0 .
$$
The colon formula proves injectivity. In the cyclotomic ring $\mathcal O/(\phi_b)$ the valuation of $v$ is one and that of $p$ is $p^{b-1}(p-1)$. At $t=b-1$ the least valuation of the image of $\mathfrak a_t$ is attained at the smallest $k$ with $e_k\le t$. Indeed increasing $k$ by two while $e_k>t$ saves at least $p^{b-1}(p-1)>2$ in the coefficient valuation, and odd $k$ cannot improve upon the previous even $k$. The first vanishing threshold occurs at $2\#\{i:s_i>t\}$. This proves (2), and summing gives (1).

## Individual coordinates of the descended group

In the notation of the capitulation theorem use the alternating path and its columns
$$
          H=\sum_{i=0}^f m'_i h_i,\qquad m'_i=p^{s_i}z^{2(f-i)} .
$$
Write $Y$ for the image of the matrix kernel over $R$ under reduction modulo $z$ in $(\mathbf Z/p^B)^{d+1}$. By (2) and (5) of that theorem it has order $p^B$, and every element has the form
$$
                \sum_{i=0}^f (r m'_i)(0)h_i(0)\pmod{p^B},
                    \qquad rI\subseteq R
$$
for some $r\in R\otimes\mathbf Q_p$. The constants $h_i(0)$ are independent modulo $p$.

We show that the order of $m'_i$ in $I/zI$ divides $p^{u_i}$. For $i<f$ the next lower power of $z$ among the monomial generators gives the bound $p^{a_{i+1}}$. For every $i$ we have in addition
$$
                  p^{\max(B-s_i,0)} m'_i\in z I.                   \tag{5}
$$
In the formal ring multiply $\nu_B$ by $p^{\max(s_i-B,0)}v^{2(f-i)}$. Its initial term is $p^{\max(B,s_i)}v^{2(f-i)}$. The term $j$ degrees later, for $j\ge1$, has coefficient of valuation at least $\max(B,s_i)-v_p(j+1)$. Membership of this later term in $v\widetilde I$ requires valuation $s_{\max(i-\lfloor(j-1)/2\rfloor,0)}$. This follows from $v_p(j+1)\le\lfloor(j-1)/2\rfloor$ when the required valuation is positive, and holds automatically otherwise. Reduction modulo $\nu_B$ and the unit change from $v$ to $z$ prove (5). Combining the two bounds gives the assertion for each $u_i$.

Multiplying by $r$ and evaluating at zero gives the inclusion
$$
                 Y\subseteq
           \bigoplus_{i=0}^f p^{B-u_i}(\mathbf Z/p^B) h_i(0).
$$
The sum is direct by residual independence. It has order $p^B$ since $\sum_i u_i=B$, so equality holds. When $\delta=0$ the last summand is precisely the point intersection by the capitulation theorem. For the indicated choice with $\delta>0$ the point intersection is zero. The point intersection is $U_D$ and its quotient in $Y$ is $C_D$. This proves (3).
