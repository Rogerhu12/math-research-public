# R1309. A contracting two-step transfer for the entire native cubic derivative

The [source proof](../notes/2026-12-07-a-contracting-two-step-transfer-for-the-entire-native-cubic-derivative.md) gives the complete argument below.

Let $K=\mathbf Q(\sqrt{-3})$, $A:y^2=x^3-72$, $D=K+Kj$ with $j^2=-1$ and $jv=\bar v j$. Fix the actual right toric average $f=c_A$ on the old finite matrices as in the [oriented even-sphere formula](../notes/2026-12-07-the-oriented-algebraic-logarithm-on-every-even-quaternion-sphere.md). The fixed tame level and old coefficient denominators are prime to a sufficiently large inert $p$; one may restrict to $p\equiv5,23\bmod24$ as in the [original two-neighbor comparison](../notes/2026-12-07-the-oriented-two-neighbor-cauchy-formula-for-the-original-cubic-first-digit.md). Write $C$ for a fixed integer through which the old test factors, $R=\mathcal O_K+\mathcal O_K j$, and $G=(R/CR)^\times$. With fixed harmless tame scalings understood, $f$ is integral and the rational center acts trivially. On the tree the sum of its values over all $p+1$ neighbors of any vertex is zero by $a_p(A)=0$. All the sums use the original $\eta$ torus mark, including the values at old nonprimitive matrices if the old test is presented before the unit-group reduction. Products of norm-$p$ integral quaternions are invertible at $C$. Put $L_\gamma=\log_p(\gamma/\bar\gamma)$ with its original generator, of valuation one, and write $\ell(a+bj)=\log_p(a\bar b/(\bar a b))$ when $ab$ is a $p$-unit.

The full signed limit has the following expression in terms of norm-$p$ representatives:
$$
 Q'_A(1)=-\frac{1}{2L_\gamma}\,
    E\,(1+\mathcal T^2/p)^{-1}\big(A_0+\mathcal T B_0/p\big).             \tag{1}
$$
The operator $\mathcal T$, the evaluations $E$, and the two functions $A_0,B_0$ are defined below. The inverse in (1) is on an integral ideal on which its Neumann series converges with one digit of precision per term. In contrast to evaluating unrelated angular logarithms, each local logarithm in this construction is taken on $1+p\mathcal O_{K,p}$ and has an explicit argument depending on just one chosen norm-$p$ matrix and the current variables. All operators act trivially on external old coefficients.

## The radial ideal and its transfer

Use the $p+1$ residue directions $\xi\in\mathbf F_{p^2}$ with $N\xi=-1$. For each such direction take the closed bidisk
$$
 v=[\xi]+pX,\qquad v'=[\bar\xi]+pX',\qquad |X|,|X'|\le1.
$$
Brackets denote the Teichmüller lifts; the coordinates $X,X'$ are independent, with evaluation at actual quaternions restricted to $v'=\bar v$. Let $\mathcal H$ be the product over these bidisks and $g\in G$ of their integral Tate algebras, extended to a complete integral coefficient ring for $f$. Write $I=\rho\mathcal H$, $\rho=1+vv'$, with the Banach lattice norm transported from $\mathcal H$ by multiplication by $\rho$. On each disk $\rho$ is a nonzero divisor and belongs to $p\mathcal H$ since $[\xi][\bar\xi]=-1$. In particular $I$ is complete with this norm.

Choose one representative $z=c+dj$ of each left $R^\times$-class of norm $p$. The $p+1$ residues $w_z=c/d\bmod p$ describe each norm-$(-1)$ direction once. Indeed left units do not change this residue: for $j$ the ratio becomes $-1/\bar w$, equal to $w$ modulo $p$. The kernel of the rank-one split matrix corresponding to $z$ is given by $w_z=-\lambda\bar t/t$ for a column $t$ and a fixed $N\lambda=-1$, and the norm-$p$ vertices are in bijection with these kernel lines. Both entries of $z$ are $p$-units. On the disk for $\xi$ sum only over $w_z\ne\xi$. The allowed branches are
$$
 \phi_z(v)=\frac{\bar c v+\bar d}{c-dv},\qquad
 \phi_z'(v')=\frac{c v'+d}{\bar c-\bar d v'}.
$$
The prime here denotes the second coordinate, rather than differentiation. The denominators are units throughout the disk, and the paired images lie in another indicated bidisk. More precisely the derivative of $\phi_z$ is $p/(c-dv)^2$, and
$$
  1+\phi_z(v)\phi_z'(v')=\frac{p\,\rho}{(c-dv)(\bar c-\bar d v')}.         \tag{2}
$$
In particular substitutions in the integral coordinates $X,X'$ are integral analytic. Define the unnormalized transfer
$$
 (\mathcal T h)(g,v,v')=\sum_{w_z\ne\xi}
       h(zg,\phi_z(v),\phi_z'(v')).
$$
Equation (2) implies $\mathcal T I\subset pI$. Thus $(\mathcal T^2/p)I\subset pI$ and the inverse in (1) is well defined, without any semisimplicity condition.

For an allowed $z$ use the exact ratio $w=c/d$ and put
$$
 \begin{split}
 \Delta_z(v,v')={}&\log\left(1+\frac{\rho}{vv'(w/v-1)}\right)\\
 &-\log\left(1+\frac{\rho}{vv'(\bar w/v'-1)}\right).
 \end{split}                                                             \tag{3}
$$
Both logarithms converge in $I$. Indeed $\rho^n/n$ divided by $\rho$ tends to zero integrally. Define
$$
 A_0(g,v,v')=\sum_{w_z\ne\xi} f(zg)\Delta_z(v,v'),\qquad
 B_0(g,v,v')=f(g)\sum_{w_z\ne\xi}\Delta_z(v,v').                         \tag{4}
$$
They both lie in $I$. In fact $B_0\in pI$. Reducing $\Delta_z/\rho$ modulo $p$ gives $(vv')^{-1}J(s)$ for $s=w/\xi$, $J(s)=(s+1)/(s-1)$ on the norm-one circle with $s\ne1$. The $p$ such $s$ exhaust the circle with $1$ omitted. Inversion negates $J$, so their sum is zero. This cancellation uses the same $f(g)$ throughout (4). It need not apply to $A_0$.

When $y=a+bj$ is a primitive integral vertex of norm $p^k$, $k\ge1$, set $v_y=-\bar a/b$, $v_y'=\bar v_y$, $g_y=y\bmod C$. Then $\rho_y=p^k/Nb$ has valuation exactly $k$. In the output use
$$
                        Eh=\sum_{N(y)=p\,/\,R^\times} h(g_y,v_y,\bar v_y),
$$
where the notation means the same $p+1$ chosen left-unit representatives. The condition $w_z\ne v_y\bmod p$ is exactly primitivity of $zy$: its second entry is $d b(w_z-v_y)$ and the norm forces its first entry to vanish modulo $p$ when its second does. The returning neighbor is the unique excluded one. Direct multiplication gives $v_{zy}=\phi_z(v_y)$ and
$$
 \frac{a_{zy}/b_{zy}}{a_y/b_y}
       =1+\frac{p^k}{N(a_y)(w_z/v_y-1)}
       =1+\frac{\rho_y}{N(v_y)(w_z/v_y-1)} .
$$
To check the sign, $a_{zy}b_y-b_{zy}a_y=-p^kd$ and $a_y b_y v_y=-N(a_y)$. Thus (3) at the vertex is exactly $\ell(zy)-\ell(y)$. Recursive choices of representatives enumerate every nonreturning path once; a change of left-unit representatives permutes continuations, and the original finite vertex sums below prove independence of (1) from these choices.

## Summing all remaining edges on the actual eigenvector

For an oriented edge from $u$ to $v$ let $F_m(u,v)$ be the sum of $f$ over endpoints $m$ steps beyond $v$, with immediate reversal to $u$ excluded and with all subsequent steps nonreturning. The trivial central action identifies an inward step with the old value at the parent. Then
$$
 F_{2h}(u,v)=(-p)^h f(v),\qquad F_{2h+1}(u,v)=-(-p)^h f(u).              \tag{5}
$$
Here $F_0=f(v)$, $F_1=-f(u)$ by the full Hecke eigenrelation, and summing these formulas over the $p$ available children proves the general identities inductively. This step requires the actual $A$ eigenvalue, not just the eigenvalues of an angular convolution.

For an even sphere of depth $2r$, decompose each $\ell(x)$ into its value on the first edge and the consecutive differences (3). The first-edge contribution is zero. By (5) it is a common multiple of $f(1)\sum_{N(y)=p/R^\times}\ell(y)$. Simultaneous conjugation of the two entries reverses $\ell$ and permutes the classes. The logarithm is also exactly left-unit invariant: left $j$ sends $a/b$ to $-1/\overline{a/b}$, and left $\mu_6$ leaves the ratio unchanged.

Write $S_{2r}$ for the full old-weighted sphere sum of $-\ell/(2L_\gamma)$ over vertices. At even depth $k=2s$, (5) makes the sum of the new increments $(-p)^{r-s}E\mathcal T^{2s-2}A_0$. At odd depth $k=2s+1\ge3$ it gives $-(-p)^{r-s-1}E\mathcal T^{2s-1}B_0$. There are $r$ even and $r-1$ odd contributions. Hence there is an exact identity in characteristic zero
$$
 -2L_\gamma(-p)^{1-r}S_{2r}
 =E\left(\sum_{s=1}^r(-\mathcal T^2/p)^{s-1}A_0
       +\sum_{s=1}^{r-1}(-\mathcal T^2/p)^{s-1}\mathcal T B_0/p\right).     \tag{6}
$$
The original signed interpolation gives $(-p)^{1-r}S_{2r}\equiv Q'_A(1)\pmod {p^r}$. Equation (2) lets us pass to the limit in (6) to obtain (1). Conversely evaluation $E$ carries $I$ into $p\mathcal O$. The first omitted even term of (6) lies in $p^rI$, and the first omitted odd term also lies in $p^r I$ because $B_0\in pI$. Thus (6) computes the same native derivative to precision $p^r$ directly from the single transfer and the first sphere. Its reduction gives precisely the previously derived norm-$p$ Cauchy formula, with the factor $1/N(a_y)$ obtained from $\rho_y/(p N(v_y))$.

This gives an all-depth comparison for a prescribed sufficiently large study prime. The remaining arithmetic condition is that the bounded solution in (1) have nonzero sum over the prescribed $p+1$ initial evaluations for infinitely many $p$. Invertibility of the transfer resolvent alone does not give that scalar nonvanishing.

## A single variable and the two images of a fixed divisor

Write $v_0=-1/v'$ and let $\phi_z$ keep its preceding meaning. It satisfies $\phi_z(v_0)=-1/\phi_z'(v')$. The two variables $v,v_0$ belong to the same residue disk. On each allowed disk use the rational differential
$$
 \omega_z=d\log\frac{\phi_z^*(dv/v)}{dv/v}
  =\left(\frac1v+\frac1{w-v}-\frac{\bar w}{1+\bar w v}\right)dv .
                                                                            \tag{7}
$$
Indeed the quotient inside the logarithmic derivative is $p\,v/[N(d)(w-v)(1+\bar wv)]$. All its variable factors are units on this disk. In particular (7) has an analytic primitive there, obtained using the $p$-adic logarithm of the three units. Algebra gives
$$
   \Delta_z(v,v')=
     \log_p\frac{v}{(w-v)(1+\bar wv)}
     -\log_p\frac{v_0}{(w-v_0)(1+\bar wv_0)}
     =\int_{v_0}^{v}\omega_z .                                             \tag{8}
$$
For the first equality the rational arguments of the difference in (3) have quotient
$v(1+w v')(\bar w-v')/[v'(1+\bar wv)(w-v)]$. Constant factors in the logarithms cancel in (8). In particular the usual composition rule is exact at the level of differentials: the logarithmic derivative of the pullback of $dv/v$ divided by $dv/v$ for a composite equals the sum of the corresponding differential and the pullback of the next one.

Here is a bounded single-variable construction that also justifies termwise integration without assuming integration is bounded on an arbitrary closed unit Tate disk. On each disk use forms $h(g,t)dv$ with $h(g,t)\in\mathcal O[[t]]$ and $t=v-[\xi]$, with bounded integral coefficients; take the product over disks and $g$ with the uniform coefficient norm. The ring is complete for this norm. Along an allowed branch every positive-degree coefficient of $\phi_z([\xi]+t)-[\xi_{\rm new}]$ is divisible by $p$, by the displayed Möbius formula, and its constant is also divisible by $p$. Thus pullback of the series converges for the coefficient norm. Define $\mathcal T_1$ to sum the ordinary pullbacks with the old argument $zg$. Since $d\phi_z=p\,dv/(c-dv)^2$, it sends the integral module of these forms into $p$ times itself.

Set
$$
  A_1(g)=\sum_{w_z\ne\xi} f(zg)\omega_z,\qquad
  B_1(g)=f(g)\sum_{w_z\ne\xi}\omega_z,\qquad
  \Xi=(1+\mathcal T_1^2/p)^{-1}(A_1+\mathcal T_1B_1/p).
$$
These forms are integral. For $y=a+bj$ of norm $p$, the two endpoints $\phi_y(0)=\bar b/a$ and $\phi_y(\infty)=-\bar a/b$ are in the same disk and differ by $-p/(ab)$. Integration of the bounded Taylor series between them takes integral forms into $p\mathcal O$: every monomial primitive at either endpoint has order at least $(n+1)-v_p(n+1)\ge1$, tending to infinity with $n$. Thus integration is continuous for the coefficient norm. Combining (6), (8), and functoriality of integration on these disks gives the exact univariate identity
$$
                  -2L_\gamma Q'_A(1)=
              \sum_{N(y)=p/R^\times}\int_{\phi_y(0)}^{\phi_y(\infty)}
                                 \Xi(g_y,v).                                \tag{9}
$$
In (9) the global divisor being moved in each initial integral is literally $(\infty)-(0)$. All finite old coefficients of the two functions and the actual branch maps are retained. Finite truncations in the construction of $\Xi$ give integral precision estimates by the same contraction. No antiderivative constants or torus coordinates must be matched between different disks.

The unweighted part in (9) has a characteristic-$p$ vanishing order which can be calculated on the whole disk. Specifically divide $B_1$ by the displayed scalar $f(g)$ in its definition, meaning take the unweighted sum even if $f(g)=0$. Over the residue field $\bar w=-1/w$. The logarithmic derivatives in (7) become $1/v+2/(w-v)$, and the $p$ allowed values of $w$ are the roots of $w^{p+1}=-1$ other than $\xi$. Consequently
$$
 \sum_z \frac{\omega_z}{dv}
 =2\left(\frac1{v-\xi}-\frac{v^p}{v^{p+1}+1}\right)
 =\frac{2\xi(v-\xi)^{p-2}}{(v^{p+1}+1)/(v-\xi)}
                      \quad \text{in }\mathbf F_{p^2}[[v-\xi]].           \tag{10}
$$
The power is exact since the remaining denominator is a unit at $\xi$. The original $A_1$ is weighted and does not in general have this gap. At $v=\xi$, its kernel is $\xi^{-1}J(w/\xi)$, and the endpoint displacement $-p/(ab)$ recovers the $p/N(a)$ normalization of the original first digit. Equations (9) and (10) isolate the global weighted sum whose cross-prime nonvanishing remains open.
