# R2206 — The full local balls of actual reference changes with the target fixed and their global rational realization

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-full-local-balls-of-actual-reference-changes-with-the-target-fixed-and-their-global-rational-realization.md)。以下保留全部证明正文。

# The full local balls of actual reference changes with the target fixed and their global rational realization

Keep the matched geometric interpolation of [the two-type native slopes](../notes/2026-12-12-geometric-weight-interpolation-for-the-native-slopes-and-removal-of-exterior-poles-before-calibration.md). The real degree-$90$ target $C$ for the arithmetic curve $E_{225}$ is fixed throughout. We change just its reference by real rational combinations of rotations on common CM levels. Every rational reading in the resulting prescribed local balls is attained exactly by one genuine reference. The integer obtained by this operation and the original unaltered reading can have different exterior denominators.

Let $\mathcal T$ be a fixed finite set of retained primes including $19$. Take the real reference $B$ with unit ordinary mass at the selected ordinary places as in the previous theorem. One can also use the common formal reference of the integral CM calibration at these places. Let $W$ contain the tame lengths and let $Q,g\in K^1$ be non-torsion, principal at each selected prime, with $K=\mathbf Q(\delta)$, $\delta^2=-3$, $v_p(\log_p Q)=1+v_p(W)$ and $v_p(\log_p g)=1$. Write
$$
 k_j=s+j,\quad n_j=Wk_j,\quad X_j=Q^{k_j}-1,\quad
 t_n=\delta(g^n-g^{-n})\in\mathbf Q,\qquad 1\le j\le s.
$$
Use the operator $\mathcal D=\delta(R_g^{\rm rot}-R_{g^{-1}}^{\rm rot})$, where $R_g^{\rm rot}$ acts by Lie-frame dilation. Its multiplier at the $n$th jet is $t_n$. For a polynomial $P\in\mathbf Q[T]$ with $P(0)=1$ and coefficients integral at $\mathcal T$, the actual reference $P(\mathcal D)B$ is a finite combination on a commensurable level. At each selected prime the two rotations act on the integral local modules. In the zero tame component the central argument of $\mathcal D$ is zero. On the ordinary unit-ball measure the two unit pushforwards preserve the mass. Thus every original native slope, including its normalization and the witness at $19$, stays the same.

Write $R_n=u_n(C)/u_n(B)$ and $L_j(Q)$ for the cardinal coefficients in the geometric interpolation. Its rational reading with this reference is
$$
    Z(P)=\sum_{j=1}^s H_j\,\frac{R_{n_j}}{P(t_{n_j})},\qquad
    H_j=\frac{\delta(1+Q^{sk_j})L_j(Q)}{2(Q^{k_j}-1)}\in\mathbf Q.
                                                                        \tag{1}
$$
All $H_j$ are nonzero since $Q$ is non-torsion. The multipliers $P(t_{n_j})$ are units at $\mathcal T$ since $t_{n_j}\in p\mathbf Z_p$. The original reading is $Z(1)$. Put $B_p(s)=s(1+v_p(W))+v_p((2s)!/s!)$.

## The content of the fixed source in a real coordinate

At a selected $p$ write the bounded native ratio as $F_p(t_n)$, exact on the positive multiples of $W$ at inert places and up to $O(p^n)$ at split places. In the variable $X=Q^k-1$ use
$$
 t(X)=\delta\big((1+X)^c-(1+X)^{-c}\big),\qquad
 c=W\log_p g/\log_p Q\in\mathbf Z_p^\times .
$$
This change of variable has unit linear coefficient $2\delta c$. More precisely
$$
       F_p(t(X))=A_p((1+X)^b-1),\qquad
       b=W\log_p\xi_p/\log_p Q\in\mathbf Z_p^\times ,
$$
with $A_p$ the integral Iwasawa ratio from the geometric interpolation. Both changes of variables are invertible over the local integer ring. Define
$$
 \mu_p=\min_h v_p([T^h]F_p(T)),\qquad
 d_p=\operatorname{ord}_{T=0}\big(p^{-\mu_p}F_p(T)\bmod p\big).
$$
The constant is zero. These integers are finite, with $\mu_p\ge0$ and $d_p\ge1$. Indeed all positive six-divisible target jets are nonzero by the [fixed $19$ calculation](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md). At inert places they give actual ratio values, while at split places the exact connected trace identifies the zero-tame unit moments on the corresponding positive multiples with the full target jets times nonzero Euler factors and the common period. In particular the branch is nonzero at either type.

The coefficients of $F_p$ in this coordinate lie in $\mathbf Q_p$. For each positive multiple $n_0$ of $W$, let other positive multiples tend to $n_0$ $p$-adically and to infinity as integers. The corresponding $t_n$ converge to $t_{n_0}$; the rational ratio values converge to the local model there, including at split places by the $O(p^n)$ estimate. Thus $F_p(t_{n_0})\in\mathbf Q_p$. Taking nonzero such $t_{n_0}$ tending to zero, successively subtracting known lower terms and dividing by powers of $t_{n_0}$ proves the coefficient assertion. The invertible coordinate changes and the original unit reference leave the content of the target Iwasawa coordinate unchanged.

At $19$ the linear coefficient in its Iwasawa parameter is a unit, since the ordinary derivative has valuation one and the reference has unit mass. Hence $\mu_{19}=0$. At every sufficiently large inert prime one likewise has $\mu_p=0$. Indeed the theorem on [all coefficient subsequences of the original integral angular quotient](../notes/2026-12-08-the-exact-newton-weights-of-the-supersingular-derivative-and-its-original-coefficient-subsequences.md) gives a unit coefficient of the actual zero-tame quotient at the origin in the degree-$360$ chart. Its reference is an integral unit, so the corresponding target projection is nonzero modulo $p$. For this curve the target in that chart is $C(2z)$ up to a fixed unit outside fixed exclusions, as specified in the [scalar-five comparison](../notes/2026-12-08-the-same-scalar-five-theta-rows-in-all-angular-weights-divisible-by-six.md). The pullback by $[2]$ commutes with the tame average and is an automorphism of the formal disk. The pullback of an integral degree-$90$ frame differs from the chosen integral frame in degree $360$ by a unit. This proves nonvanishing modulo $p$ of the degree-$90$ target projection. In its free angular Iwasawa module the generator $E_0$ identifies reduction of the projection with reduction of its coordinate. Dividing by the unit reference gives the claimed content.

## Exact local image at large order

Allow $P$ first to range over $\mathbf Z_p[T]$, with $P(0)=1$. For all sufficiently large $s$, at each $p\in\mathcal T$ its image is exactly
$$
             \{Z(P)\}=Z(1)+p^{B_p(s)+\mu_p}\mathbf Z_p .               \tag{2}
$$
Use $s\ge d_p$, enlarging it at the finitely many places for the ordinary estimates below.

For the inclusion use both orientations $Q$ and $Q^{-1}$ in (1). In the $Q$ coordinate the model of the change before cardinal interpolation is the series
$$
        F_p(t(X))\,\big(P(t(X))^{-1}-1\big)/X .
$$
All its coefficients are divisible by $p^{\mu_p}$, and its constant is zero because both factors before division vanish at zero. The interpolation error for any integral power series at the nodes $X_i$ is divisible by $\prod_i X_i$, of valuation $B_p(s)$. On a monomial $X^{s+l}$ the error divided by the product is, up to sign, a homogeneous integral polynomial of degree $l$ in the nodes, by monic division. Thus after normalization only degree $s$ affects the reduction modulo $p$. The same argument applies at $Q^{-1}$. The actual ordinary error, including the change of reference, has valuation at least $\min_j(n_j-v_p(X_j))$. This exceeds $B_p(s)+\mu_p$ for large $s$ at fixed $p,W$, since $W\ge18$, $v_p(X_j)=1+v_p(W)+v_p(k_j)$ and $B_p(s)\le s(1+v_p(W)+2/(p-1))$. All reference multipliers at the nodes are units. This proves the inclusion for the actual readings.

For the reverse inclusion use the one-parameter reference
$$
                         P(T)=1+aT^D,\qquad D=s+1-d_p\ge1 .
$$
Let $v$ be the first nonzero coefficient of $p^{-\mu_p}F_p\bmod p$, at degree $d_p$. In the integral power series in $T$ and coefficient parameter $a$ the reduced change before division by $X$ has no degrees below $d_p+D=s+1$ and its coefficient at that degree is $-va$. In fact the change factor is $-aT^D/(1+aT^D)$. After substituting $t(X)$ and dividing by $X$, degree $s$ therefore has coefficient $-va(2\delta c)^{s+1}$ modulo $p$. In the opposite orientation $c$ changes sign. The node product changes by $(-1)^s\prod_i Q^{-k_i}$, whose last factor is one modulo $p$. Hence the two leading contributions are negatives of one another, and their difference times $\delta/2$ is still a unit times $a$. All other terms vanish after reduction by the preceding homogeneous remainder argument.

More precisely, $(Z(P)-Z(1))/p^{B_p(s)+\mu_p}$ is a restricted analytic function in $a$ over $\mathbf Z_p$ with reduction $ua$ for a unit $u$. Integrality and the reduction just computed hold for its coefficients: at the finitely many nodes $(1+a t_{n_j}^D)^{-1}$ is in the restricted algebra, and the same interpolation argument works over that coefficient algebra. The ordinary replacement errors have the stated bound in its Gauss norm. The rational combinations (1) show that the normalized function is over $\mathbf Q_p$. For each desired value in $\mathbf Z_p$, choose a solution modulo $p$ using $u$ and lift it by Hensel's lemma since its derivative is a unit. This proves (2), including for even $s$ and without changing the target.

## A single rational reference for every simultaneous admissible reading

For $z\in\mathbf Q$ there exists one $P\in\mathbf Q[T]$ integral at all of $\mathcal T$, $P(0)=1$, with $Z(P)=z$, if and only if
$$
                 z-Z(1)\in p^{B_p(s)+\mu_p}\mathbf Z_p
                              \quad(p\in\mathcal T).                  \tag{3}
$$
Necessity follows from (2). For sufficiency take at each $p$ the local Hensel solution $P_p(T)=1+a_p T^{s+1-d_p}$ above. Its ratio vector $y_j^{(p)}=R_{n_j}/P_p(t_{n_j})$ has nonzero coordinates and lies on the rational affine hyperplane $\sum H_jy_j=z$. The original target jets are nonzero by the fixed $19$ calculation. Approximate these local vectors on that hyperplane by a single rational vector $(y_j)$. Explicitly choose its first $s-1$ coordinates by weak approximation and solve for the last since $H_s\ne0$. For $s=1$ the hyperplane is a point. Approximation to sufficient precision makes all the rational coordinates nonzero.

Interpolate $P(0)=1$ and $P(t_{n_j})=R_{n_j}/y_j$ by the unique polynomial of degree at most $s$. The nodes here are rational, nonzero and distinct: equality of two $t_n$ gives $(g^n-g^m)(1+g^{-n-m})=0$, impossible for distinct positive indices. At each place its coefficient vector depends continuously on the chosen $y_j$ near the nonzero local vector, by inversion of the fixed Vandermonde matrix. Interpolation of the local vector returns exactly $P_p$, since its degree is at most $s$. Thus sufficiently close approximation keeps every coefficient in $\mathbf Z_p$, an open condition. This supplies one actual integral reference at the entire finite set and proves (3). Weak approximation in the rational affine hyperplane avoids requiring a common rational root of the separate local nonlinear equations. The selected polynomial may have denominators elsewhere.


## The exact minimum number of positive ratios that must be allowed to change

Put $d_*=\max_{p\in\mathcal T}d_p$ and take $s\ge d_*$. The full local balls (2) and the entire simultaneous image (3) can still be realized if all but **any prescribed $d_*$ nodes** are required to keep their original positive-weight ratios exactly. The number $d_*$ is minimal.

Indeed let $J$ be the permitted set with $|J|=d_*$. At each place use
$
     P_p(T)=1+aT^{d_*-d_p+1}\prod_{i\notin J}(T-t_{n_i}).
$
It is identically one at the protected nodes. Since all $t_{n_i}$ at that place reduce to zero, its reduction in the coefficient algebra is precisely $1+a T^{s+1-d_p}$. The normalized degree-$s$ computation and the unit derivative in the proof of (2) are therefore identical. Its degree is still at most $s$. For the simultaneous proof fix the protected coordinates at their original rational values and apply weak approximation in the hyperplane on the remaining coordinates indexed by $J$. This hyperplane always has a nonzero last coefficient, including when it is zero-dimensional. Interpolating the full vector gives the exact protected values and again approximates the specified integral polynomials.

Conversely, if only $r<d_p$ nodes can change, any allowed local polynomial has $P(t_{n_i})=1$ at every protected node since $R_{n_i}\ne0$. Thus $P-1$ is divisible over $\mathbf Z_p[T]$ by $T\prod_{i\notin J}(T-t_{n_i})$. One may first divide over $\mathbf Q_p[T]$ using the distinct roots and then use monic division integrally. Modulo $p$ its order at zero is at least $s-r+1$. After division by $p^{\mu_p}$ the true source has first degree $d_p$, so the change before dividing by $X$ has degree strictly greater than $s+1$ in the residue field. The degree-$s$ correction after that division is therefore zero. The proof of (2) places all such readings in the proper smaller ball of relative depth at least one. This holds for every choice of the $r$ nodes, and proves the minimality assertion, both locally with threshold $d_p$ and simultaneously with threshold $d_*$. In particular the height result below can preserve exactly the original ratios at $s-d_*$ specified sample positions in addition to the whole fixed target and all its center slopes.

## Integer and unaltered heights

Put $M_s=\prod_{p\in\mathcal T}p^{B_p(s)+\mu_p}$. The original $Z(1)$ is integral on $\mathcal T$. Consequently (3) says that the attainable integer readings are one complete class modulo $M_s$. Choose the centered representative $z_s$ in that class. It satisfies
$$
  z_s\ne0,\qquad |z_s|\le M_s/2,\qquad
  \log M_s=\sum_{p\in\mathcal T}
     \big(s(1+v_p(W))+v_p((2s)!/s!)+\mu_p\big)\log p .
$$
The nonzero assertion uses the unit reading at $19$. Compared with the precision of the original geometric interpolation the entire additional log modulus is the fixed sum $\sum_p\mu_p\log p$, independent of $s$. This sum vanishes for a set comprising only retained inert study places and the witness. The lower inclusion of (2) shows why a positive Iwasawa content, if present at another place, persists for this family of reference changes.

For the original unaltered reading the elementary matched-node bound is
$$
 h(Z(1))\le h([1:R_{n_1}:\cdots:R_{n_s}])+O_Q(s^2+1).
$$
Indeed the geometric coefficients in (1) have a common denominator of logarithm $O_Q(s^2+1)$: evaluated Gaussian products are integral Laurent polynomials of degree and negative exponent bounded by $O(s^2)$, and the product of the $s$ possible extra denominators $Q^{k_j}-1$ has logarithmic height $O_Q(s^2)$. Conjugation contributes the same bound. At infinity the cardinal coefficients grow only exponentially in $s$, and $|Q^{k_j}-1|^{-1}\le\exp(O_Q(s))$ by writing $Q=\alpha/\bar\alpha$ with $\alpha$ integral. The previous geometric note gives the sharper exterior-pole bound with error $O_Q(s+1)$ when its fixed-node total-weight enlargement and normalization are used.

For the present matched construction let $D_s=Z(1)-z_s$. Its positive reduced denominator equals exactly that of $Z(1)$ because $z_s$ is an integer. Moreover $h(D_s)\ge h(Z(1))-\log\max(1,|z_s|)-\log 2$ by the height inequality for addition. Thus the small integer reading preserves the actual numerator source, but its new reference absorbs all the old exterior denominator and any excess height in this difference. Neither the unaltered reading nor the rational reference coefficients have been bounded by the local modulus. The center conditions remain compatible with vanishing of every study slope other than the witness.
