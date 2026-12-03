# One fixed rational Coleman unit realizes the smaller original Mellin order

**已证明。** There is a single rational function $R_*$ on $E_1:y^2=x^3-x$, over the fixed field $L=\mathbf Q(i,\sqrt{137},\sqrt{219})$, which is a genuine Coleman norm-fixed unit at every sufficiently large inert prime. On the original weight-one tame branch its normalized primitive Mellin function $M_{J,p}$ satisfies
$$
 \operatorname{ord}_{U=0}M_{J,p}
 =\min\{\operatorname{ord}_{U=0}M_{137,p},
          \operatorname{ord}_{U=0}M_{219,p}\}.                    \tag{1}
$$
The functions on the right belong to the complete original Robert units on the two original curves. The first nonzero coefficient on the left also has precisely the smaller valuation of the original leading coefficients at the minimum order, after the specified normalizations. Thus a zero order at most three on the left is sufficient for at least one original usual primary group to be finite. No assertion about the frequency of this upper bound is made.

## The fixed marked functions

Use the complete signed orbits of [Astra-2Sha R3](../../Astra-2Sha-a091f83b-20261203/results/R3-one-fixed-marked-function-for-two-critical-values.md). In detail put $I=\mathbf Q(i)$, $\lambda=(1+i)^3$, and let $\beta>0$ be the primitive real period of $dx/(2y)$ on $E_1$. On $E_1$ put $v=y/x$ and $T_0=(0,0)$. For $d=137,219$ and the nonzero Jacobi terms indexed by $b\in\mathbf Z[i]/d$, put
$$
 P_{d,b}=\frac{\beta(1+\bar\lambda b)}{d\bar\lambda},\qquad
 \gamma_{d,b}=\left(\frac{N(1+\bar\lambda b)}d\right),\qquad
 u_{d,b}=v(P_{d,b})/\bar\lambda .
$$
Define
$$
 G_d(Y)=\sum_b\frac{\gamma_{d,b}u_{d,b}}{1-u_{d,b}^2Y^2},
 \quad G=G_{137}+(1+i)G_{219},
 \quad F_d(Y)=\prod_b
       \left(\frac{1+u_{d,b}Y}{1-u_{d,b}Y}\right)^{\gamma_{d,b}}.
                                                               \tag{2}
$$
These are finite products and sums, retaining repeated terms with their original multiplicities. The cited result proves $G_d\in\sqrt d\,\mathbf Q(Y)$, with nonempty disjoint pole sets for the two values of $d$. Direct differentiation gives
$$ d\log F_d=2G_d(Y)\,dY,\qquad F_d(0)=1,\qquad F_d(-Y)=F_d(Y)^{-1}. \tag{3} $$
Consequently $F_d\in\mathbf Q(\sqrt d)(Y)$: any automorphism fixing this field fixes its logarithmic derivative, and the ratio of the two functions is constant with value one at zero. An automorphism negating $\sqrt d$ instead sends $F_d$ to $F_d^{-1}$, by the same argument.

Now pull back to $E_1$ by the fixed rational function
$$ Y=-\bar\lambda/v. $$
Write $R_d=F_d(Y)\in I(\sqrt d)(E_1)^\times$ and define the actual rational function
$$ \boxed{\quad R_*=R_{137}\,R_{219}\,([i]^*R_{219}).\quad}       \tag{4} $$
There are no nonintegral exponents in this definition. All three factors equal one at $O$. Their zeros and poles are fixed prime-to-$p$ torsion points for $p\nmid2\cdot3\cdot73\cdot137$. Indeed the fibers of $v$ over $v(P)$ are $P,T_0-P$, and over $-v(P)$ they are $-P,T_0+P$, as follows from the degree-two deck involution $P\mapsto T_0-P$. Thus the factors in (2) have exactly these torsion supports after pullback. The possible multiplicities in these fibers do not change their support or the signed permutation arguments below.

## Literal Coleman norm identities

Let $p\equiv3\pmod4$ be prime to the fixed marking orders and put $m=-p$. Then $m\equiv1\pmod{\bar\lambda}$, and multiplication by $m$ permutes the retained primary numerators modulo $d\bar\lambda$. It preserves $\gamma_{d,b}$ since $N(m)=p^2$ is a square modulo each odd factor of $d$. It also fixes $T_0$. The preceding description of the fibers therefore proves the equality of divisors
$$ [m]_*\operatorname{div}(R_d)=\operatorname{div}(R_d). $$
The norm of a rational function along the isogeny has the pushed-forward divisor, so $\operatorname{Norm}_{[m]}R_d/R_d$ is a constant. Evaluate it at $O$. No point in $E_1[p]$ lies in the tame divisor. The nonzero points in $E_1[p]$ pair as $P,-P$, and (3) makes each pair's contribution one. The remaining value at $O$ is one. It follows, including its normalization, that
$$ \operatorname{Norm}_{[-p]}R_d=R_d.                             \tag{5} $$
The isogenies $[i]$ and $[-p]$ commute. Norm commutes with pullback by this automorphism, and is multiplicative. Equations (4) and (5) give
$$ \operatorname{Norm}_{[-p]}R_*=R_* .                           \tag{6} $$
Away from finitely many fixed denominators, every $u_{d,b}$ is integral at the places under consideration. Thus (2), its inverse, and all pullbacks are integral units on the formal disk, with constant one. Equations (5) and (6) are the full Coleman norm identities on this disk, at every level, for these actual rational functions.

The same argument also records their global distribution relation. If $\alpha\in\mathbf Z[i]$ is prime to $2\cdot137\cdot219$ and $\alpha\equiv1\pmod{\bar\lambda}$, define $\sigma_\alpha\in\operatorname{Gal}(L/I)$ by
$$ \sigma_\alpha(\sqrt d)=\left(\frac{N\alpha}d\right)\sqrt d. $$
Multiplication by $\alpha$ changes the divisor's sign by that quadratic character. The kernel of $[\alpha]$ has odd cardinality, so evaluation at $O$ again consists of the value one and pairs $P,-P$. Hence
$$ \operatorname{Norm}_{[\alpha]}R_d=R_d^{\sigma_\alpha},
 \qquad \operatorname{Norm}_{[\alpha]}R_*=R_*^{\sigma_\alpha}.    \tag{7} $$
In (5), $\sigma_{-p}$ is the identity. This verifies the source independently of any identification of two local Fourier periods.

## Every required moment is the original combined value

Use the fixed inverse-logarithm series from the cited result:
$$
 W(Y)=\left(\sum_{j\ge0}\binom{-1/2}{j}
             \frac{4^j(-Y^4/64)^j}{4j+1}\right)^{-1},
 \qquad Z=Y/W(Y)=\bar\lambda z_E ,
$$
where $dz_E=dx/(2y)$. The equality holds in the formal neighborhood of $O$ and $Z([i]P)=iZ(P)$. For a function $R$ let
$$ h_n(R)=[Z^{n-1}]\frac{d\log R}{dZ}. $$
Changing the coefficient residue from $Z$ to $Y$ in (3) gives the exact identity
$$ h_n(R_d)=2[Y^{n-1}]G_d(Y)W(Y)^n.                              \tag{8} $$
The chain rule under $[i]$ supplies the factor $i^n$, including the differential factor $i$. Thus
$$ h_n(R_*)=2[Y^{n-1}]
       \{G_{137}+(1+i^n)G_{219}\}W^n.                          \tag{9} $$
For $n\equiv1\pmod4$ this is $-4J_n$, where
$$
 J_n=-\tfrac12[Y^{n-1}]G(Y)W(Y)^n
     =137^{n/2}c_n(137)+(1+i)219^{n/2}c_n(219),
 \quad c_n(d)=(\beta/\sqrt d)^{-n}L(\bar\psi_d^{\,n},n).         \tag{10}
$$
We use (10) only at odd $n>2$, for which its full primitive lattice calculation is in Astra-2Sha R3. In particular it applies to every $n=1+(p^2-1)p^a$, $a\ge0$. It applies to the entire weight-one tame component, whose indices satisfy $n\equiv1\pmod{p^2-1}$. Equation (9) does not identify other tame components with the same linear combination.

At an inert prime $p$, the completion at any place of $L$ is $\Phi=\mathbf Q_{p^2}$: every rational $p$-adic unit has a square root in this unramified quadratic field. The scalars $c_n(d)$ are rational. The ratio of the two prefactors in (10) has residue Frobenius quotient
$$ -i\left(\frac{137\cdot219}p\right)\ne1. $$
The two residual directions are therefore independent over $\mathbf F_p$. Dividing by the smaller power of $p$ before reduction proves, as in the cited result,
$$ v_p(J_n)=\min_d v_p(c_n(d)) .                                \tag{11} $$

## The original scales and their three separate limits

Put $q=p^2$, $N=q-1$, $m=p^a$, $n_a=1+Nm$, and
$$ Q_a=\frac{p^{m-1}}{\binom{qm-1}{m-1}},\qquad D_a=Q_aJ_{n_a}. $$
For each original curve use its original complete odd Robert unit $g_d$, conductor generator $f_d$ and fixed smoothing integer $u_d$. The [complete original logarithmic-coordinate formula](../../../rank2-sha-infinitely-many-p/results/R1082-two-logarithmic-coordinates-of-the-original-supersingular-unit-and-the-fixed-cartier-coefficient.md), with the conductor and original unit verified for 219 in [R2](R2-e219-integral-usual-selmer-bound-at-every-depth.md), is
$$ h_n^{(d)}=24f_d^n(u_d^2-u_d^n)c_n(d).                         \tag{12} $$
Write $A_{d,a}=Q_ah_{n_a}^{(d)}$. Exclude the fixed primes dividing $24f_du_d(u_d-1)$, and the other fixed exceptions in those comparisons. Since $n_a\equiv1\pmod{p-1}$, all extra factors in (12) are units. Also the binomial coefficient in $Q_a$ is a unit, for example by the base-$p$ digit formula with $m=p^a$. Equations (11) and (12) give the exact equality
$$ v_p(D_a)=\min_d v_p(A_{d,a})=m-1+v_p(J_{n_a}).                \tag{13} $$

For each $d$ let $M_d$ be the original primitive Mellin function, with its own Fourier period $\Omega_{d,p}$. The [primitive supersingular Mellin construction](../../../rank2-sha-infinitely-many-p/results/R1082-the-primitive-supersingular-mellin-moment-and-the-finite-order-of-the-original-arithmetic-zero.md) applies on every actual norm-coherent local column and gives
$$
 A_{d,a}=H_{d,a}M_d(p^a),\qquad
 H_{d,a}=\frac{p^{m-1}\Omega_{d,p}^{Nm}}
 {(1+p^{Nm-1})(Nm)!\binom{qm-1}{m-1}},\qquad
 H_{d,a}\longrightarrow p.                                    \tag{14}
$$
Its proof is the local Schneider–Teitelbaum Fourier transform and the complete norm identity. R2 supplies precisely the same integral local frame and physical norm-coherent column on 219. The scale limit is proved in that source using the norm-fixed test polynomial $\beta_0-w$, $\beta_0^N=1+p$, in the strict frame; changing the primitive dual generator multiplies the scale by $\epsilon^{Np^a}\to1$.

Apply the same construction now to the genuine unit $R_*$ in (4). On $E_1$ at $p\equiv3\pmod4$, Frobenius squared is $[-p]$; one can see trace zero directly by pairing $x$ and $-x$ in the point count. In the $Y$ coordinate $[-p](Y)\equiv Y^{p^2}\pmod p$. The formal group is a Lubin–Tate group for $-p$ and has the strict coordinate with tangent $Z$ used in the cited local construction. Take the weight-one tame component of $d\log R_*/dZ$, and let $M_{R_*}$ be its actual primitive locally $\Phi$-analytic Mellin function. Define
$$ M_J=-\tfrac14 M_{R_*}. $$
Equation (9) on the specified tame branch and the local identity (14) give
$$ D_a=H_{*,a}M_J(p^a),\qquad H_{*,a}\longrightarrow p,          \tag{15} $$
with its own primitive Fourier period $\Omega_{*,p}$. This is the third scale limit. No equality of these periods or of the three finite-$a$ scale factors is assumed.

All three functions are analytic on the closed unit $U$-disk and are not identically zero. For $M_d$ evaluate at $U=1$, where the full moment uses the nonzero highest critical value of weight $q>2$, in the domain of absolute Euler-product convergence. For $M_J$, (11) shows $J_q\ne0$ from the same two nonzero values, and (15) at $a=0$ gives $M_J(1)\ne0$.

## Exact minimum order and leading coefficient

Let $e_d=\operatorname{ord}_0M_d$ and $C_d=p[U^{e_d}]M_d\ne0$. Equations (14) and analyticity give
$$
 p^{-ae_d}A_{d,a}\longrightarrow C_d,
 \qquad v_p(A_{d,a})=ae_d+v_p(C_d)\quad\hbox{for all large }a.   \tag{16}
$$
The all-depth usual comparisons, [the registered E137 theorem](../../../rank2-sha-infinitely-many-p/results/R1082-one-complete-supersingular-critical-value-bounds-the-full-usual-selmer-group-at-every-prescribed-integral-depth.md) and R2 for E219, give
$$ v_p(A_{d,a})\ge2(a+1)+\log_p|\Sha(E_d/\mathbf Q)[p^{a+1}]|.  \tag{17} $$
In particular $e_d\ge2$. Put $e_* =\min_d e_d$. Equation (13) with (16) implies, for large $a$,
$$ v_p(D_a)=ae_*+\min_{d:e_d=e_*}v_p(C_d).                     \tag{18} $$
On the other hand (15) gives the same asymptotic formula with the finite order of $M_J$. Comparing slopes proves (1).

One can recover the exact leading coefficient, not merely its order. Set $t_{137}=1$, $t_{219}=1+i$, $r_d=\sqrt d/f_d$ and for $x\in\mathcal O_\Phi^\times$ set
$$ P_x(U)=\exp(U\log(x^N)),\qquad
 b_d(U)=\frac{t_dr_dP_{r_d}(U)}{24(u_d^2-u_dP_{u_d}(U))}.        \tag{19} $$
Here $x^N\in1+p\mathcal O_\Phi$, so each $P_x$ and $b_d$ is an analytic unit on the closed unit disk. The denominator is a unit since its reduction is $u_d^2-u_d$. Equations (10) and (12) give $D_a=\sum_db_d(p^a)A_{d,a}$ exactly. Divide by $p^{ae_*}$ and use (16):
$$
 C_J:=p[U^{e_*}]M_J
    =\sum_{d:e_d=e_*}\frac{t_d\sqrt d}{24f_d(u_d^2-u_d)}C_d,
 \qquad v_p(C_J)=\min_{d:e_d=e_*}v_p(C_d).                       \tag{20}
$$
Indeed the convergent sequence on the left has eventually this fixed finite valuation by (18), so its limit is nonzero and has exactly that valuation. This proves leading-term noncancellation without a common-period assumption.

## The weaker arithmetic target retained by this unit

Since $e_J\ge2$,
$$ \lim_a\frac{D_a}{p^{2a}}=p[U^2]M_J. $$
It is nonzero exactly when an original second coefficient $pM_d''(0)/2$ is nonzero. If this limit is zero, both original orders are at least three, and
$$ \lim_a\frac{D_a}{p^{3a}}=p[U^3]M_J $$
is nonzero exactly when one of the original cubic coefficients is nonzero. In either case choose $d$ with $e_d=e_J\le3$. Formula (16) yields $v_p(A_{d,a})<4(a+1)$ for every sufficiently large $a$, so (17) and the registered all-depth threshold imply finiteness of the full usual $\Sha(E_d/\mathbf Q)[p^\infty]$.

Consequently failure of the desired infinite-prime statement would force the second and third coefficients of this single genuine primitive Mellin source to vanish at every sufficiently large inert prime. Proving that they do not both vanish for infinitely many such primes remains open here.

Although its geometric carrier is $E_1$, the fixed function (4) retains the two original nontrivial quadratic characters in its coefficients and torsion divisors: the two projections under $\operatorname{Gal}(L/I)$ are the 137 and 219 components. The ordinary rank-zero arithmetic of the trivial component of $E_1$ does not apply to these two projections. The arithmetic implication above instead follows from the exact original-value comparison (13) and the original usual Selmer bounds (17).
