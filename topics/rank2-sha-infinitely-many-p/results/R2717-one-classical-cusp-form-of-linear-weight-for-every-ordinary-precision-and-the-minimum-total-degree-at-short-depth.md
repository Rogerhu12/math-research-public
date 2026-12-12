# R2717 — One classical cusp form of linear weight for every ordinary precision and the minimum total degree at short depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-classical-cusp-form-of-linear-weight-for-every-ordinary-precision-and-the-minimum-total-degree-at-short-depth.md)。以下保留全部证明正文。

# One classical cusp form of linear weight for every ordinary precision and the minimum total degree at short depth

Use $M=720$, $T$, $\mathcal H_{h,P}$ and $F_0^{\rm ord}$ of [the exact moving Hecke series](../notes/2026-12-12-all-moving-variables-and-all-old-translates-in-the-exact-cm-hecke-series-of-the-angular-table.md). Use the identity old label throughout. Let $p$ be any sufficiently large split prime of $K=\mathbf Q(\sqrt{-3})$, choose the direction completion at $(\pi)$, put $L=p-1$ and $a=a_p(E_1)$ for $E_1:y^2=x^3+1$. In particular $a$ is a unit. Write $A=E_L(q)$ for the normalized weight-$L$ Eisenstein series, so $A\equiv1\bmod p$ by von Staudt–Clausen. None of the following requires $p$ in the strong old ray.

For $H\ge1$ define
$$
    K_H=\max\{j\ge1:j-\lfloor\log_p j\rfloor\le H\},\quad
    b=\lfloor\log_p K_H\rfloor,\quad
    R=\left\lceil\frac{H+1+b}{L}\right\rceil,\quad
    N=2R+K_H .
$$
Compared with [the divided polynomial](../notes/2026-12-12-one-divided-polynomial-on-the-prime-shell-and-linear-weight-recovery-of-the-ordinary-angular-logarithm-at-all-depths.md), this cutoff can be larger because of multiplication by a series before truncation. Still $K_H\le H+\lfloor\log_p(2H)\rfloor$ since $\lfloor\log_p j\rfloor<j/2$ for $p\ge5$. Define rational $d_{ij}$ by
$$
   D(P,Q)=\sum d_{ij}P^iQ^j
      =(PQ)^R\left[\frac{\log P-\log Q}{(PQ)^R}\right]_{\le K_H},
                                                                    \tag{1}
$$
where brackets truncate in total degree in $P-1,Q-1$. Every monomial used has $i,j\ge R$ and $i+j\le N$. Form the single classical cusp form
$$
    \mathcal C_{p,H}(q)=\frac1{12pL}
        \sum_{i,j} d_{ij}\,a^{-i-j}\,A^{N-i-j}
                            \mathcal H_{1,X^{iL}Y^{jL}}(q).         \tag{2}
$$
It has weight $2+NL$ on $\Gamma_1(3M^2)$. It can also be assembled directly from ordinary unary derivatives and CM cusp forms via (3) of the moving Hecke series. In particular division by $p$ in (2) is applied to the combined expression.

Let $\mu$ be the physical Amice measure of $T$ and put
$$
   \Omega_p=\int_{(\mathbf Z_p^\times)^2}
                      \frac{\log_p(X/Y)}{p}\,d\mu .
$$
Then $\mathcal C_{p,H}$ is integral at the chosen prime in its full Fourier expansion and
$$
 \boxed{\qquad
     \mathcal C_{p,H}\equiv \Omega_p\, A^N F_0^{\rm ord}\pmod{p^H}.
 \qquad}                                                           \tag{3}
$$
Consequently the minimum valuation of **all** its Fourier coefficients, truncated at $H$, equals $\min(H,v_p U'_p(0))$, with $U_p$ the original physical ordinary series in the coordinate $[1+p]-1$. It suffices that the cusp form be nonzero modulo $p^H$ at some depth for the whole usual $p$-primary of $E_{225}$ to be finite, and this is necessary as well.

## Homogenizing the angular test

Take the common Igusa derivative $v$ as in the divided polynomial calculation. At this general split prime the formal-group comparison gives $v^L\equiv a\bmod p$. In the ring of integral unramified power series in $q$, set
$$
                 P=\frac{v^L x^L}{aA},\qquad Q=\frac{v^L y^L}{aA}
                        \quad(x,y\in\mathbf Z_p).
$$
For units $x,y$ these are both $1$ modulo $p$. In (1) a homogeneous term of degree $s$ in $P-1,Q-1$ before truncation has coefficients of valuation at least $-\lfloor\log_p s\rfloor$ for $s\ge1$, since the negative binomial expansions are integral. After substitution each term of degree $s>K_H$ has valuation at least $s-\lfloor\log_p s\rfloor\ge H+1$. Thus
$$
          \frac{D(P,Q)}{pL}\equiv
          \frac{\log P-\log Q}{pL}
                   =\frac{\log_p(x/y)}p\pmod{p^H}.                \tag{4}
$$
This equality uses the cancellation of the common factor including the Eisenstein series. If at least one argument $x,y$ is a nonunit, then $D(P,Q)$ is divisible by $p^{RL-b}$ since every $d_{ij}$ has valuation at least $-b$. Hence the left side of (4) is zero modulo $p^H$ there.

For each allowed norm $m$ take the sum of measures $(\bar g)_*\mu_g$ over $Ng=m$, with $\mu_g$ indexed by the old residue, and integrate $A^N D(P,Q)/(12pL)$. Multiply by $q^m$ and add over all $m$. The result before reduction is exactly (2) by the definition of the homogeneous moments: $v^{(i+j)L}$ changes an ordinary measure moment into the corresponding actual derivative. All operations are coefficientwise, with finitely many input norms for each coefficient. The previous uniform estimates imply integrality and (5) of the moving Hecke series gives (3). Each summand of (2) has precisely the stated weight and level, so no projection in a space of divided congruences is needed.

## Reading the original, unshifted primary

For clarity the mass on units in the $S_A$ slot is zero, while in the $S_C$ slot it is $1-u_C^{-1}$ with $u_C$ the unit root for $E_{25}$. Indeed the masses on $p\mathbf Z_p$ are the connected torsion sums divided by $p$ by additive orthogonality. These sums are zero and $\psi_C((\pi))$ respectively, by [the two primal masses in the fixed table](../notes/2026-12-11-one-fixed-integer-brandt-table-and-a-product-of-residue-directions-detecting-every-usual-primary.md). Their total masses are zero and one. The second unit mass is a unit for large $p$, by rational three-torsion and Hasse. In $S_A(z)=(-27/64)s_{225}(2z)$ the rescaling by two contributes no logarithmic translation since the unit mass vanishes. It follows that
$$
         \Omega_p =
          2d\sqrt{-3}\,(-27/64)(1-u_C^{-1})
               \frac{\log_p(1+p)}p\, U'_p(0)
$$
in this physical chart. Here $U_p$ uses the unit restriction of $s_{225}$ before any reference division. The coefficient outside the derivative is a unit at every retained prime. The first coefficient of $A^N F_0^{\rm ord}$ is one. This proves the claim about truncated content, and [the ordinary comparison](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md) proves the finiteness criterion.

## Minimum degree in the range $1\le H\le p-2$

Here $K_H=H$ and $R=1$. Suppose a polynomial $B(P,Q)$ over the local field, divisible by $PQ$, has
$$
                 B(P,Q)\equiv\log P-\log Q\pmod{p^{H+1}}
$$
for every $P,Q\in1+p\mathbf Z_p$. Then $\deg B\ge H+2$, even allowing coefficient denominators. In fact after dividing by $PQ$, use $P=1+px$, $Q=1+py$. At degree $H$ the right side divided by $PQ$ has coefficients at $x^i y^{H-i}$ equal to
$$
            p^H(-1)^{H+1}\big(\mathsf H_i-\mathsf H_{H-i}\big),
                   \qquad\mathsf H_j=\sum_{k=1}^j1/k .
$$
The higher terms vanish modulo $p^{H+1}$ by the same cutoff bound. Two adjacent parenthesized differences differ by $(H+1)/((i+1)(H-i))$, a unit for $0\le i<H$. Choose a unit difference and apply the mixed forward difference of orders $i,H-i$ at $(0,0)$. Lower degrees give zero, and precisely the indicated coefficient times $i!(H-i)!$ survives at degree $H$. Thus a polynomial $B/(PQ)$ of degree below $H$ is impossible. This minimum is for the universal two-variable test with the stated axis factors. It does not exclude a shortcut for the particular measures.

To settle the original infinitude by (2) one still needs infinitely many different $p$ with nonzero truncated form at some $H$.
