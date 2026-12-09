# Positive period differentials for both original coefficients at the same derivative order

Let $v=-4t^3/27$, $W=(1-v)^{-1}$, and take $A,B$ with Gauss parameters $(1/12,7/12;2/3)$ and $(5/12,11/12;4/3)$, respectively. Set $K=tB$, $Z=K/A$, $Y(Z)=t^6f_2(v)A(v)$ and $y_i=[Z^i]Y$, with $y_i=0$ for $i<0$. Here $f_2$ is the complete oriented old function of the coefficient-225 curve. We retain its polynomial section, the full 648-element old marking and all six isogeny terms as normalized in [the two Euler ladders](2026-12-09-the-two-fixed-euler-ladders-their-ordinary-parent-trace-and-nonzero-block-hankel-minors-of-linear-size.md). The Wronskian in the $t$-coordinate gives $dZ/dt=W/A^2$. Fix a sufficiently large good prime. Put $\epsilon=1$ at inert primes and $\epsilon=-1$ at split primes, and set $r=p+\epsilon$, $h=r/3$, $n=h-2$.

Both marked coefficients can be recovered to any fixed precision from the same derivative order $p$ on a finite family of algebraic vector fields. The input coordinates and one-forms use nonnegative powers of the periods. The same formula applies simultaneously to polynomial tests of any prescribed degree.

## The coordinate changes and their exact coefficients

Fix integers $k,L\ge1$. For $j=2,\ldots,k+1$ put
$$
 \begin{split}
 c_j&=(-1)^{j-2}(j-1)\binom{k+1}{j},\\
 z_j&=tA^{Lj-1}B^{j+1},\\
 \omega_{j,\epsilon}&=t^{6-\epsilon} f_2 W A^{Lj-1+\epsilon}B^{j-\epsilon}\,dt .
 \end{split}                                                       \tag{1}
$$
We have $z_j=t+O(t^2)$. For a polynomial $P$ with integral coefficients let
$$
 g_{j,\epsilon,P}=\frac{P(Z)\omega_{j,\epsilon}}{dz_j},
 \qquad \mathcal D_j=(D_tz_j)^{-1}D_t,\qquad D_t=d/dt .
$$
If $\deg P\le2L-2$, all powers of $A$ and $B$ in $P(Z)\omega_{j,\epsilon}$ are nonnegative, for both signs. Each numerator belongs to a fixed finite-dimensional differential module over the algebraic base. Indeed $A$ and $K$ are the elliptic period solutions, $B=K/t$, and products belong to tensor powers over the finite algebraic field of the old marking. Integrating such a differential adjoins one primitive. The reparametrized derivative acts as a rational vector field on the period frame; this operation is distinct from differentiation in the linear module over the original base.

In these notations
$$
 [Z^r]\,P(Z)Y(Z)\ \equiv\
 \frac1{p!}\sum_{j=2}^{k+1}c_j\,(\mathcal D_j^p g_{j,\epsilon,P})(0)
 \pmod {p^k}.                                                       \tag{2}
$$
Every term divided by $p!$ on the right is separately integral. The operators and weights are common to all the stated tests. In particular $L=1$ reads the original coefficient. With $L=m$ and $P=Z^{a+b}$ the same formula holds for every entry of $(y_{r-a-b})_{0\le a,b<m}$.

To check all factors, $(\mathcal D_j^p g)(0)/p!$ is the $z_j^p dz_j$ coefficient of $g\,dz_j$, or equivalently the residue of $g\,dz_j/z_j^{p+1}$. The physical left side is the residue of $P(Z)Y(Z)dZ/Z^{r+1}$. In the $t$ chart the latter is
$$
 [t^{r-6}]\ P(Z) f_2W A^r B^{-r-1}.                               \tag{3}
$$
Substitution of (1) in the former residue gives exactly (3) with the additional factor
$$
                             (A^L B)^{-jp}.                          \tag{4}
$$
In particular the exponent of $A$ in (3) is $r$: $Y$ contributes a factor $A$ and the Wronskian contributes $A^{-2}$.

All the coefficients of the periods, their unit inverses and the old marking needed through $t^{r-6}$ are integral. For the periods this only uses the range through $v^n$, strictly before the first possible denominator at $h$. The algebraic old series is integral outside a fixed finite set. In this truncated ring $(A^L B)^{-p}=1+e$, $e\in pR$: all nonconstant powers after reduction and Frobenius have $t$-degree at least $3p$. The $c_j$ are the Lagrange interpolation weights at zero for the nodes $2,\ldots,k+1$. Hence $\sum c_j=1$ and $\sum c_j\binom jd=0$ for $1\le d<k$. Expansion of (4) as $(1+e)^j$ proves (2).

A second positive differential uses the shorter index $p-2$. For the constant test define
$$
 \widetilde z_j=t/(AB^{j-1}),\qquad
 dH_j=t^{3-\epsilon} f_2W A^{2+\epsilon}B^{2j-3-\epsilon}\,dt,
 \qquad H_j(0)=0 .
$$
Taking the residue of $dH_j/\widetilde z_j^{\,p-2}$ gives
$$
 (p-2)[\widetilde z_j^{\,p-2}]H_j
 =[t^{r-6}] f_2W A^r B^{(j-1)p-\epsilon-1}.
$$
The additional factor relative to (3) is $B^{jp}$. The same interpolation weights again give $y_r$ modulo $p^k$.

## The derivation on the algebraic frame

One can form $D_t$ in the differential field of $A,K$, their first derivatives and the algebraic old function. The elliptic Picard–Fuchs system determines its action over the algebraic base. The rational expressions involving $K/t$ are evaluated along the original marked arc with $K/t=1$ at the origin. Formula (3) justifies the required evaluation of its integral jets.

In the rational function field of the good frame in characteristic $p$ one has
$$
 \mathcal D_j^p H=(D_t z_j)^{-p}
       \left(D_t^p H-\frac{D_t^p z_j}{D_t z_j}D_t H\right).         \tag{5}
$$
Indeed the $p$th power of a derivation is a derivation. Expanding $(fD_t)^p$ by the product rule shows that $(fD_t)^p-f^pD_t^p$ has order at most $p-1$. Since this difference is a derivation, all terms of orders $2,\ldots,p-1$ vanish: if the highest such order is $a$, the $a$-fold commutator with multiplication by $t$ reads $a!$ times its leading coefficient. There is no order-zero term. Evaluating the remaining multiple of $D_t$ on $z_j$, with $\mathcal D_j z_j=1$, proves (5). The derivation $D_t^p$ kills $t$ and the finite separable algebraic base over the residual rational function field, so it is vertical for the period connection. Equation (5) concerns the characteristic-$p$ operator. Equation (2) divides an actual characteristic-zero evaluation by $p!$ of valuation one and retains its higher integral digits.

For $k=4$ the resulting sum reads both original coefficients to their first distinguishing precisions. On the inert side $v_p(y_{p+1})=1+2v_p(N_p(1))$ in the physical normalization; on the split side $v_p(y_{p-1})=2v_p(u_{p-1})$ with the spherical derivative $u_{p-1}$. The Euler-ladder comparison gives two extra powers in each lower bound under the corresponding infinite-usual-primary hypothesis. The constant test inherits these bounds. The polynomial-test identity identifies the other entries without claiming those extra powers for them.

## Removal of the first inert period from the transverse input

Write $G=f_2 W/B$, $U=A/B$, $H_+=W/B^2$, $C=W/(AB)$, and $\theta=v\,d/dv$. Define $T_+=(3\theta+5)^{-1}(GU)$ and $S_0=(3\theta+6)^{-1}G$ with their Taylor constants specified by these equations. The Wronskian says $U-3\theta U=H_+$. Consequently
$$
 D_+=T_+-US_0=(3\theta+5)^{-1}(H_+S_0),\qquad
 P_{1,+}=CT_+=CD_++(3\theta+5)D_+ .                               \tag{6}
$$
The right-hand definition of $D_+$ uses no $A$. At $3n+5=p$, Euler integration by parts gives the exact marked coefficient relation
$$
       [v^n]P_{1,+}U^p=(p+1)[v^n]C D_+ U^p .                       \tag{7}
$$
Indeed $3\theta U^p=p(1-C)U^p$. Moving $3\theta$ from $D_+$ to $U^p$ in the coefficient in (6) gives $[v^n](3\theta+5)D_+\,U^p=p[v^n]CD_+U^p$.

## The small integral block of the Gauss comparison

For the comparison $M_F$ of [the first-pole calculation](2026-12-09-two-explicit-gauss-determinants-and-the-complete-first-pole-lattices-and-residue-digits-of-the-original-euler-kernels.md), take $F=A$ at inert primes and $F=B$ at split primes. Since $a+b=c$ the exact Gauss coefficients simplify to
$$
 \lambda_i=\frac{(a+i-1)^2(b+i)^2}
 {(c+2i-2)(c+2i-1)^2(c+2i)}.
$$
The first nonnegative $j$ with $c+j=0\bmod p$ is $h-1$: $c+h-1=p/3$ in both cases. Neither numerator vanishes for $1\le i\le h$ for all sufficiently large $p$. Indeed for the $A$ parameters and $p=5,11\bmod12$ the first numerator congruences, after clearing $12$, correspond to the positive multipliers $5,11$ of $p$ in one order or the other. For the $B$ parameters and $p=1,7\bmod12$ the same two multipliers occur. Thus the first index is at least $(5p-11)/12>h$ for large $p$. Since $h$ is even and $2h<p$, the sole negative valuation through $i=h-1$ occurs at $i=h/2$ and is $-2$. The exact product formula gives
$$
 v_p\det H_m(M_F)=
 \begin{cases}0&m\le h/2,\\ h-2m &h/2<m\le h.\end{cases}
$$
In the first range the entire matrix is integral and invertible. In the second it has exactly $2m-h$ elementary divisors of valuation $-1$ and $h-m$ of valuation zero. In fact the first pole coefficient of $M_F$ occurs at $h-1$, with valuation $-1$ by the logarithmic-derivative formula and $pF_h$ a unit. Through $2h-2$ all its coefficients have valuation at least $-1$: $F,F^{-1}$ are integral below $h$ and have at most one denominator up to $2h-1$, and the first denominator from $F'$ occurs at $h-1$. The bottom right block of size $2m-h$ is $p^{-1}$ times an integral invertible matrix by its first anti-diagonal. The cross blocks are integral. Its Schur complement is integral, and the displayed determinant valuation makes that complement a unit. This determines the comparison throughout the first band. The corresponding small Schur block for the actual $P_1$ still depends on the earlier genuine marked Hankel moments. Arithmetic nonvanishing of the marked coefficient for infinitely many study primes remains open.
