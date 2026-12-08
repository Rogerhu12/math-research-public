# R1311. One refined quaternionic weight tangent for the full native CM period

The [source proof](../notes/2026-12-07-one-refined-quaternionic-weight-tangent-for-the-full-native-cm-period.md) gives the complete argument below.

Keep the original $A=E_{-72}$, the order $R=\mathcal O_K+\mathcal O_Kj$ in the definite $D=K+Kj$ with $K=\mathbf Q(\sqrt{-3})$, the finite old group $G=(R/CR)^\times$, and the split matrix at the inert study prime of the [full transfer calculation](../notes/2026-12-07-a-contracting-two-step-transfer-for-the-entire-native-cubic-derivative.md). We enlarge $C$ by $3$ if necessary and exclude its prime divisors. The odd prime satisfies $p\equiv5,23\bmod24$. Fix the angular logarithm $L_\gamma$ of valuation one. The actual coefficient is the signed theta derivative $Q'_A(1)$ of the [oriented even-sphere comparison](../notes/2026-12-07-the-oriented-algebraic-logarithm-on-every-even-quaternion-sphere.md). This note realizes it as a derivative in the ordinary polynomial-weight parameter, at one of the two nonordinary refinements. The eigenprojection used here is the full spectral cluster specializing to that root. Neither simplicity in the entire old space nor a global family through a prescribed eigenline is assumed.

## Two exact finite projectors

Let $f=c_A$ denote the old right $\eta$-toric average. Let $f^-$ be its right finite sign projection, averaging over $\mu_6$ with sign $+1$ and over $\mu_6j$ with sign $-1$. The angular logarithm $\ell(x)$ for $x=a+bj$ is unchanged by right $\mu_6$: the ratio acquires only a root of unity. Right $j$ sends $a/b$ to $-b/a$ and negates the logarithm. Since right translation permutes the full integral primitive sphere at every depth, $f^-$ gives exactly the same $\ell$-weighted characteristic-zero sphere values as $f$. It is still left $\Gamma=R^\times$-invariant. In particular $f^-(p)=0$ since the left and right $j$ actions at the scalar $p$ have opposite signs. These are finite old actions and commute with the spherical study Hecke operator.

The character $J(g)=\chi_{-3}(N g)$ is well defined on $G$, and right multiplication by any old quaternion unit of norm one preserves it. Set $f_*=(1+J)f^-/2$, using pointwise multiplication. On every even sphere the reduced norm is $p^{2r}$ and $J=1$. Thus $f_*$ again gives exactly the same signed derivative. It has $T_p f_*=0$, since every norm-$p$ neighbor flips $J$ and the original $T_p f^-=0$. It vanishes at the center $p$ and on all norm-$p$ first vertices. These projections do not discard either of the two original $p$-angles through an assumed local period comparison.

## The weight family on the directed disks

Take the $p+1$ directions $\xi\in k=\mathbf F_{p^2}$ with $N\xi=-1$ and a choice $z=c+dj$ of one norm-$p$ quaternion for each left unit class; its direction is $w_z=c/d\bmod p$. As before the allowed steps on disk $\xi$ are the $p$ with $w_z\ne\xi$, and
$$
 \phi_z(v)=\frac{\bar c v+\bar d}{c-dv},\qquad
 \phi_z'(v)=\frac{p}{(c-dv)^2}.
$$
The new direction is the reduction of $\phi_z$ and is independent of $v$ on the disk. It is the direction of the omitted next backtrack, represented by $z^\#$. This follows either by matrix multiplication or by reducing $\phi_z$ and using $N(c)+N(d)=p$.

Use the product Banach space of analytic functions of $(g,v)$ on the closed disks $|v-[\xi]|\le |p|^{1/2}$, where $[\xi]$ is the Teichmüller lift. Extend the coefficient field by $\sqrt{-p}$, so this radius is in its value group. The sharp norm contraction of nonconstant terms below uses this radius; the desired endpoints lie in the strictly smaller disks of radius $|p|$. For a unit varying on one such disk, $\langle u\rangle$ denotes $u$ divided by the Teichmüller lift of its residue. The logs and powers at $s$ close to zero converge analytically in the norm of the chosen algebra. Define the two compact operators
$$
 \begin{split}
 (T_s h)(g,v)&=\sum_z
    \left\langle\frac{v\phi_z'(v)}{p\phi_z(v)}\right\rangle^s
                 h(zg,\phi_z(v)),\\
 (\mathcal S_s h)(g,v)&=\sum_z\langle c-dv\rangle^{-2s}
                 h(zg,\phi_z(v)).
 \end{split}                                                              \tag{1}
$$
Both sums use the indicated allowed steps. If $M_s$ multiplies by $\langle v\rangle^s$, then $T_s=M_s\mathcal S_s M_s^{-1}$. The operators at $s=0$ coincide; write $T$ for this operator. The first cocycle comes from the fixed differential $dv/v$. For $h\in\Gamma$, $v\phi_h'(v)/\phi_h(v)$ is $+1$ or $-1$ according as $h\in\mu_6$ or $h\in\mu_6 j$. Thus its principal unit is one. The transfer $T_s$ preserves the ordinary left-unit transformation law for all $s$ (changing a representative permutes the allowed composite branches). Conjugating by $M_s$ gives the corresponding varying polynomial-weight law for $\mathcal S_s$. It is also legitimate to perform the spectral calculations on the full finite product before restricting to these transformation laws.

The locally constant subspace $V$ is finite-dimensional and $T$ preserves it. On the quotient by $V$, $T$ has operator norm at most $|p|$ for the norm of the nonconstant Taylor coefficients. Indeed in the scaled coordinates its substitution has constant term of norm at most $|p|^{1/2}$; every coefficient of positive degree has norm at most $|p|$, using the explicit derivative or the geometric expansion of $(c-dv)^{-1}$. For each $n\ge1$ the nonconstant part of the $n$th power is therefore bounded by $|p|$. The substitutions have norm strictly less than one, giving compactness by finite Taylor truncations. In particular at $\zeta^2=-p$ the whole generalized $\zeta$-eigenspace of $T$ is contained in $V$. The unweighted one-form pullback $T_1^{\rm diff}$, which sums $\phi_z^*$ with the same old matrices, has norm at most $|p|$ on forms written as a bounded analytic coefficient times $dv$.

For clarity, the eigenprojection $P_\zeta^T(s)$ near zero is well defined even when several finite old components share $\zeta$. At zero split the finite restriction on $V$ into its generalized $\zeta$-primary space $V_\zeta$ and its complementary primary spaces. On the quotient by $V_\zeta$ the operator $T-\zeta$ is invertible, by the finite decomposition and the preceding bound on the quotient by $V$. Consequently $V_\zeta$ has a closed $T$-stable complement: for example apply $(T-\zeta)^d$, where $d$ kills the finite Jordan block, to any complement; the induced quotient operator is invertible. To deform the two complementary stable spaces, write the nearby operator in their two-by-two blocks. The invariant graph from $V_\zeta$ to the complement satisfies
$T_{21}+T_{22}X=X(T_{11}+T_{12}X)$; at $s=0$ its linearization is $T_{22}X-XT_{11}$ and is invertible, since $T_{22}-\zeta$ is invertible and $T_{11}-\zeta$ nilpotent. The inverse is a finite geometric sum. The reverse graph has the analogous invertible linearization. The analytic implicit function theorem now gives the nearby two graphs and the commuting projection onto the first one. This also proves its uniqueness among nearby projections deforming this spectral decomposition. Write $P_\zeta(s)$ for the corresponding projector for $\mathcal S_s$; then $P_\zeta^T(s)=M_s P_\zeta(s)M_s^{-1}$.

## Differentiating and taking a single refinement

For state $(g,\xi)$ let $z_\xi$ be the unique blocked representative, and put $g_0(g,\xi)=f_*(g)$, $g_1(g,\xi)=f_*(z_\xi g)$. These are locally constant. The actual zero adjacency relation gives $T g_0=-g_1$. At a child the next backtracking representative composed with the just used one is $p$ times a left unit, and the rational center acts trivially. The $p$ children therefore give $T g_1=p g_0$. It follows that $F_\zeta=g_0-g_1/\zeta$ has $T F_\zeta=\zeta F_\zeta$.

The differential of the first weight derivative applied to $F_\zeta$ is
$$
   d_v(T'_0 F_\zeta)=A_1-B_1/\zeta,
$$
where $A_1=\sum_z f_*(zg)\omega_z$, $B_1=f_*(g)\sum_z\omega_z$, and $\omega_z=d\log(v\phi'_z/\phi_z)$ as in (7) of the full transfer. Differentiate $T_s P_\zeta^T(s)=P_\zeta^T(s)T_s$ at zero and apply to $F_\zeta$. The part $P_\zeta^T(0)T'_0 F_\zeta$ is locally constant. Hence
$$
 d_v((P_\zeta^T)'(0)F_\zeta)=
          (\zeta-T_1^{\rm diff})^{-1}(A_1-B_1/\zeta).
$$
The inverse exists by the norm bound. Summing with the two coefficients $\zeta/2$ gives $(1+(T_1^{\rm diff})^2/p)^{-1}(A_1+T_1^{\rm diff}B_1/p)$, precisely the integral differential of the full signed transfer (now with $f_*$). The gauge differentiation adds $F_\zeta\,dv/v$ to $d_v(P_\zeta'(0)F_\zeta)$; the remaining projection of the gauge derivative is locally constant. Its weighted sum is $-g_1\,dv/v$. At every initial $y=a+bj$, with $g_y=y\bmod C$ and direction $-\bar a/b$, the blocked representative is left-equivalent to $y^\#$ and hence $g_1=f_*(p)=0$. Thus the gauge adds zero at all the actual initial integrals.

Let $\mathcal E h=\sum_{N(y)=p/\Gamma}(h(g_y,\phi_y(\infty))-h(g_y,\phi_y(0)))$. The evaluations occur on the same disk for each $y$. Multiplication by $J$ on the state gives $J\mathcal S_s J=-\mathcal S_s$ for all $s$, since every branch multiplies the norm by $p$. It also gives $JF_\zeta=F_{-\zeta}$, and uniqueness of the spectral projectors gives $J P_\zeta(s)J=P_{-\zeta}(s)$. On every initial state $J=-1$, so the two signed contributions are equal. For either choice $\zeta^2=-p$ the result is
$$
                    -2L_\gamma Q'_A(1)=
                      \zeta\,\mathcal E(P_\zeta'(0)F_\zeta).              \tag{2}
$$
In particular each of the two pure denominator-weight branches separately carries the complete characteristic-zero coefficient, with its normalization. This conclusion is an equality for this explicit directed operator. It does not assume that an independently constructed unmarked family has the same eigenvector or that its tangent is nonzero.

## An algebraic endpoint functional at positive weights

Define an analytic function of $s$ close to zero by
$$
 \begin{split}
 H_s&=P_\zeta(s)(M_s^{-1}F_\zeta),\\
 \mathcal P_\zeta(s)&=\sum_{N(y)=p/\Gamma}
 \big(\langle -b_y\rangle^{-2s} H_s(g_y,\phi_y(\infty))-
        \langle a_y\rangle^{-2s} H_s(g_y,\phi_y(0))\big).
 \end{split}                                                               \tag{3}
$$
The weight factors are units. At all the initial states both $g_0$ and $g_1$ vanish, so $F_\zeta$ is identically zero there. Therefore $\mathcal P_\zeta(0)=0$, and the weight derivatives of both endpoint factors make no contribution. The additional derivative of $M_s^{-1}F_\zeta$ is acted on by $P_\zeta(0)$, whose range is locally constant, and so its endpoint difference is zero. It follows that $-2L_\gamma Q'_A(1)=\zeta\mathcal P_\zeta'(0)$.

Take a positive integer $d$ divisible by $p^2-1$, with $s=-d$ in this neighborhood. On the actual base-field unit points $\langle v\rangle^{d}=v^d$ and $\langle c-d_zv\rangle^{2d}=(c-d_zv)^{2d}$, where $d_z$ is the second entry of $z$; the identities extend to the indicated analytic disks since the Teichmüller factors are constant on each disk. The seed $M_{-d}^{-1}F_\zeta$ is a polynomial of degree at most $d$ on each directed state. The transfer preserves the finite-dimensional space of polynomials of degree at most $2d$ per state, by the linear fractional formula and the denominator power $2d$. Its spectral projection at $-d$ also preserves this subspace. To see the latter directly, restrict the compact operator to this invariant finite-dimensional subspace and decompose it by eigenvalues. Any generalized eigenvector there belongs to its corresponding full spectral subspace, hence the full cluster projection preserves the finite-dimensional subspace. The same statement follows by the primary polynomial formulas over a splitting field and descent. Thus $H_{-d}$ is given on each terminal disk by a genuine polynomial $H_{y,d}(V)$ of degree at most $2d$.

There is a single polynomial expression at this weight:
$$
 \mathcal P_\zeta(-d)=([X^{2d}]-[X^0])
  \sum_{N(y)=p/\Gamma}(a_y-b_y X)^{2d}
       H_{y,d}\!\left(\frac{\bar a_y X+\bar b_y}{a_y-b_yX}\right).
                                                                            \tag{4}
$$
Indeed the leading coefficient of the $y$th term is $(-b_y)^{2d}H_{y,d}(-\bar a_y/b_y)$ and the constant coefficient is $a_y^{2d}H_{y,d}(\bar b_y/a_y)$. There is no pole at a zero of $a_y-b_y X$ since the degree of the substituted polynomial is at most $2d$. Formula (4) uses every outgoing neighbor from the original initial vertex, including its old marked coefficient. It asserts a polynomial trace on that vertex and does not require a multiplicity-one claim about its decomposition into global classical eigenforms. Positive $d$ as above can tend to zero $p$-adically, yielding a positive-weight interpolation of the very derivative in (2). Nonvanishing of this specified first-order period for infinitely many different study primes remains open.

## A single unswapped highest-weight value

In fact the two endpoint sums in (3) are negatives of one another throughout the weight disk. Right multiplication on $G$ commutes with the branch operators and their unique spectral projections; in particular $H_s(gj,v)=-H_s(g,v)$. For left units $h=\alpha+\beta j$ its transformation law is
$$
      H_s(hg,\phi_h(v))=\langle\alpha-\beta v\rangle^{2s}H_s(g,v).
$$
This follows from the fixed $T_s$ unit law by the gauge $M_s^{-1}$, since $v\phi_h'/\phi_h=\pm1$ has trivial principal unit. It implies that each weighted endpoint sum is separately independent of the chosen left representatives. For example at zero the denominator automorphy factors multiply by
$a_{hy}=a_y(\alpha-\beta\phi_y(0))$. At infinity one has
$-b_{hy}=(-b_y)(\alpha-\beta\phi_y(\infty))$. Both relations follow by multiplying the matrices. Replace the entire first list by $yj=-b_y+a_yj$. This permutes the left classes while interchanging the endpoints because $\phi_j(v)=-1/v$. Its infinity weight $\langle-a_y\rangle^{-2s}$ equals the original zero weight, and the right $j$ acts on the old value with sign $-1$. Hence
$$
        \mathcal P_\zeta(s)=-2\sum_y
           \langle a_y\rangle^{-2s}H_s(g_y,\bar b_y/a_y).                 \tag{5}
$$
Both the sign and the fixed factor two are necessary.

At $s=-d$ as above, the single sum in (5) is the constant coefficient of the polynomial in (4). Equivalently that whole polynomial $V_d$ obeys
$V_d(X)=-X^{2d}V_d(-1/X)$: compose the trace with $j$ and use the same left transformation law and right sign, now in the algebraic polynomial representation. Consequently its extreme coefficients are opposite before taking any derivative. Formula (5) gives one endpoint of the original eigenprojection family, with its full old coefficient. Nonvanishing of a different period in this eigenspace would not determine its order of vanishing at zero.
