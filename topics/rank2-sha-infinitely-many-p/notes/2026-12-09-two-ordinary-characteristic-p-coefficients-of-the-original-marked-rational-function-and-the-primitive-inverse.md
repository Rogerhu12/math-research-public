# Two ordinary characteristic-p coefficients of the original marked rational function that detect a short primitive inverse

Use $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $M=90$, and the original conductor-$90$ character $\chi$. In the marked differential $dz=dx/(2y_E)$ let $G=\frac16\sum_{C=b\Omega/M}\chi(b)Z(z+C)$ and $f=DG$. Fix a sufficiently large ordinary prime $p$ split in $K$ and its connected marking $\pi$. Write $k=(p-1)/6$. The following test uses the reduction of a fixed rational function and coefficient extractions through degree $4k-1$. It avoids a choice of ordinary period in the test. Its conclusion concerns the usual primary group of this original rank-two curve.

Put $w=x^{-1/2}$ with $w=z+\cdots$ and $t=w^6$. Let $\mathcal A$ be the original 648 marked torsion points, the representatives with $\chi=1$ modulo the six rotations. With $S_A=x(A)^3$ and $H_A=x(A)^2 y_E(A)$, set
$$
  g(t)=-t\sum_{A\in\mathcal A}\frac{H_A}{1-S_A t},\qquad
  g'(t)=-\sum_{A\in\mathcal A}\frac{H_A}{(1-S_A t)^2}.
 \tag{1}
$$
This is exactly $G(z)=g(t)$, with the original $G(0)=0$. Indeed the zeta addition formula gives the nonconstant term $(y_E(z)-y_E(C))/(x(z)-x(C))$ in addition to $Z(z)$, whose old character sum is zero. For $C=\epsilon A$ the weight is $\epsilon$. The $y_E(z)$ parts cancel under $\epsilon\mapsto-\epsilon$, and averaging the remaining terms gives $-H_A/(x(z)^3-S_A)$. All denominators in (1) have constant term one in good reduction.

Write $D(t)=(1+225t)^{-1/2}=\sum d_i t^i$, and work through degree $4k$ over the residue field. Define
$$
 H=\bar d_k,\qquad V^\circ(t)=
 \sum_{\substack{0\le i\le4k\\ i\ne k}}
       \frac{\bar d_i}{6i+1}t^i,\qquad
 Z(t)=V^\circ(t)-Ht^k\log Z(t),\quad Z(0)=1.                       \tag{2}
$$
The logarithm in (2) is the formal logarithm of a unit with constant term one, truncated in degrees at most $4k<p$. All its denominators are units. The factor $t^k$ makes this equation triangular and uniquely defines $Z$. Set
$$
       A_j=\frac1{jk}[t^{jk-1}]\,\bar g'(t) Z(t)^j,
                  \qquad 1\le j\le4.                                \tag{3}
$$
Then $A_1=A_2=0$. If $A_3$ or $A_4$ is nonzero, the usual group $\Sha(E/\mathbf Q)[p^\infty]$ is finite. More precisely the first nonzero $A_j$ in this range occurs at $j=d+1$, where $d$ is the order of the reduced Iwasawa series of the **first physical multiplier** on the tame branch $\omega_p^{-1}$. Thus (3) captures exactly the alternatives $d=2,3$; when all four vanish this reduction does not determine the characteristic-zero order.

## The additive germ of a multiplicative branch

Use integral ordinary multiplicative coordinates temporarily to identify measures. Let $\gamma=1+p$ and $\mathcal T=\mu_{p-1}\subset\mathbf Z_p^\times$. The units-only Amice germ of the actual $f$-measure reduces to $\bar f$ by the division formula
$$
       f(z)-\chi(\pi)^{-1}(\pi/\bar\pi)f([\pi]z).
$$
This uses the exact factors in [the primitive inverse calculation](2026-12-09-the-primitive-inverse-of-the-first-elliptic-multiplier-and-the-residue-primes-in-its-denominator.md). Let $\eta=\omega_p^{-1}$. The $\eta$-component of measures on the units is free of rank one over the measures on $1+p\mathbf Z_p$, with generator
$$
   e_\eta=(p-1)^{-1}\sum_{u\in\mathcal T}\eta(u)^{-1}\delta_u.
$$
The coefficient series $\Theta(Y)$ for this generator uses $Y=[\gamma]-1$. Its values on primitive finite characters are $\Theta_f(\nu)$ in the indicated convention. The original rank-two condition gives a zero of order at least two in this series at the inverse first-power character, with wild coordinate $\gamma^{-1}-1\in pW$. Here $W$ is the unramified coefficient ring of the chart. Equivalently it is the branch of $x$ times the original unit measure of $G$, whose zero is at the trivial character before that multiplication; this is the numerator in the [single native fourth-order criterion](2026-12-09-a-single-cyclotomic-fourier-coefficient-detecting-the-fourth-order-ordinary-condition-on-the-curve-with-coefficient-225.md). Translation by a member of $pW$ preserves integral formal expansions and takes that point to the origin. Consequently $Y^2\mid\bar\Theta$. More generally $d=\operatorname{ord}_Y\bar\Theta$ is at least the native characteristic-zero order $h_p$. Its finiteness follows from the private old poles in the primitive inverse calculation.

For any integral ordinate $y=w+O(w^2)$ on which $\mathcal T$ acts linearly, the additive transform of $e_\eta$ in the special fiber starts with a nonzero coefficient times $y^{p-2}$. In a multiplicative coordinate $T$ it is the sum of $(1+T)^u$ times $u/(p-1)$. Up to degree $p-2$ one may use the polynomial $\binom{u}{i}$ in $\mathbf F_p[u]$; all power sums vanish prior to $i=p-2$ and the top term then gives $1/(p-2)!$. Passing to $y$ preserves the order and a unit leading coefficient. In $y$ the operator $Y$ acts on germs by
$$
            B(y)\longmapsto B([\gamma]y)-B(y).
$$
On an ordinary elliptic curve $[p]y=h y^p+\cdots$ with $h\ne0$. The formal group law shows $[\gamma]y=y+h y^p+\cdots$. Applying $Y$ to a germ starting in degree $n$ with $p\nmid n$ moves the leading degree to $n+p-1$ and multiplies its leading coefficient by $nh$. If $p\mid n$ the increase is at least $p-1$. These statements apply to arbitrary series, so powers tending to infinity converge in the $y$-adic topology. In particular for $0\le i\le4$ the leading degree of $Y^i e_\eta$ is precisely $(i+1)(p-1)-1$, since all the preceding multipliers are prime to $p$. As $y$ is tame-linear, its projection onto this branch just takes the degrees congruent to $-1\bmod p-1$. It follows that the coefficients
$$
             [y^{j(p-1)-1}]\bar f,\qquad 1\le j\le4,                 \tag{4}
$$
are zero up to $j=d$ and nonzero at $j=d+1$ if that index occurs. This conclusion for the first nonzero coefficient is independent of the higher terms of the chosen tame-linear ordinate.

## An integral ordinary ordinate directly on the given Weierstrass model

We construct the coordinate needed to evaluate (4) with fixed algebraic coefficients. In $w$ the differential and its logarithm are
$$
  dz=D(w^6)\,dw,\qquad z(w)=\sum_{i\ge0}d_i\,w^{6i+1}/(6i+1).
$$
Write $z(T)=\sum_{n\ge1}b_n T^n/n$, with $b_1=1$. There is an integral change $w=\tau(y)$ with derivative one for which
$$
             z(\tau(y))=\sum_{a\ge0} b_{p^a}y^{p^a}/p^a.             \tag{5}
$$
One can obtain it using the formal group law of this elliptic curve without any comparison of complex and ordinary periods. In that group form the sum, for integers $n\ge1$ prime to $p$, of the formal curves
$$
    [\mu(n)/n]\left(\mathop{\sum\nolimits^{E}}_{\zeta^n=1}(\zeta y)\right).
$$
The rational multipliers here are in $\mathbf Z_p$; multiplication by $n$ is an integral automorphism of the formal group. The inner sum is invariant under permutation of the roots, descends to the unramified base, and begins in degree at least $n$, as is seen by applying $z$. Thus the infinite formal sum is coefficientwise defined and integral. Taking logarithms retains exactly the exponents which have no prime-to-$p$ divisor greater than one, by Möbius inversion. This proves (5). It is a strict change of formal coordinate. For every Teichmüller $u$, its right hand side scales by $u$ under $y\mapsto uy$, hence $[u]$ acts linearly in this coordinate. It is also equivariant under the six actual CM rotations, so $\tau^{-1}(w)/w$ is a series in $t=w^6$.

To the required degree the right hand side of (5) is $y+(d_k/p)y^p$: $p^2>4(p-1)+1$. Put $y=w Z_0(t)$ over the unramified integers. In the terms through $w^{4(p-1)+1}$ the unique denominator in $z(w)$ divisible by $p$ occurs at $w^p$. Indeed an exponent there is $1\bmod6$ and the next positive multiple of $p$ with that property is $7p$. The equation for the change of coordinate is therefore
$$
      Z_0=V^\circ_{\rm lift}-d_k t^k (Z_0^p-1)/p
                      \pmod {t^{4k+1}},
$$
using the same truncation and the unremoved rational coefficients for the lift of $V^\circ$. For a series with constant one, $(Z_0^p-1)/p\equiv\log Z_0\bmod p$ through degrees smaller than $p$. This follows by expanding $(1+D)^p$, whose coefficient of $D^i/p$ after division of the binomial coefficient reduces to $(-1)^{i-1}/i$ for $1\le i<p$. The degree-$p$ term is beyond the window. Thus the reduction of $Z_0$ is exactly (2). Ordinarity also gives $H\ne0$ here: $\binom{-1/2}{k}$ reduces to $\binom{(p-1)/2}{k}$, and $225$ is a unit.

The sixth power of the change of variable is $y^6=t Z_0(t)^6$. Lagrange inversion first over characteristic zero, then in the degrees $jk<p$, gives
$$
 [y^{j(p-1)}]\bar G
    =\frac1{jk}[t^{jk-1}]\,\bar g'(t)Z(t)^{-j(p-1)}=A_j.
$$
For the last equality $Z(t)^{pj}=1+O(t^p)$ in the residue field. Finally (5) gives $dz/dy=1+d_k y^{p-1}+\cdots$ up to the required degree. Since $dG/dy=f\,dz/dy$, writing $B_j$ for (4) gives
$$
        j(p-1)A_j=B_j+H B_{j-1},\qquad B_0=0.                        \tag{6}
$$
All four diagonal multipliers in (6) are units. Equations (4)–(6) prove the claimed identification with $d$ and the sufficient condition for finiteness. A nonzero value for infinitely many ordinary primes is still required.

If explicit algebraic extractions with no implicit series are desired, use a variable $v$ and put $V=V^\circ(t)$. The expression in (3) can use
$$
 Z^j=V^j+\sum_{a=1}^{j-1}\frac{j(-H t^k)^a}{a!}
  \left(\frac{d}{dv}\right)^{a-1}\!\bigl(v^{j-1}(\log v)^a\bigr)_{v=V}
                  \pmod{t^{jk}}.                                     \tag{7}
$$
This is formal inversion of $Z=V-Ht^k\log Z$ with respect to $-Ht^k$. The logarithms are expanded at $v=1$ and only degrees below $p$ occur. Formulas (1), (2) and (7) keep every one of the original 648 marks, the ordinary Hasse coefficient, and the one term removed from the elliptic logarithm.

## Joint detection of the moving jets on the split seven-division tower

There is a distinction between the two evaluations (3) at $O$ and their values after a conductor change. It can be quantified on the original elliptic curve. On the ordinary special fiber set
$$
       U_i(V)=[y^{i(p-1)}]\,\bar G(V+\tau(y)),\qquad 0\le i\le4 .
$$
These are rational functions: translate the fixed rational function in the group law over the function field and take its indicated regular local coefficient. In this normalization they are defined over $\mathbf F_p$ for a split $p$. Indeed the field of the original rational function is $K$ (equivalently use the arithmetic CM character on the whole marked orbit), the differential and the parameter in (5) are defined over the good base, and $K$ splits at $p$. Every $U_i$ is invariant under the six actual units. At any old pole of $G$ it has a pole of exact order $i(p-1)+1$: in two copies of the same local ordinate the group law begins with the sum of its two arguments and $\tau$ has derivative one. The coefficient of order $n$ in the translation of a unit times a simple pole has leading polar coefficient $(-1)^n$ times that unit. This follows also by expanding the reciprocal of the local parameter of $V+\tau(y)$: the order $n+1$ pole uses exactly $n$ copies of its linear term in $y$. The other terms have smaller polar order. Consequently every nonzero linear combination of the five $U_i$ has a pole, and its polar degree is at most $3888(4(p-1)+1)$, where $3888=6\cdot648$ counts the whole original grid of poles.

Fix either prime $\mathfrak l$ over seven, $P_e$ a generator of $E[\mathfrak l^e]$ in the special fiber, and any multiplicative character $\theta$ of exact conductor $7^e$ that is trivial on the six actual units. The five numbers
$$
         \sum_{a\in(\mathbf Z/7^e)^\times}\theta(a)\,U_i([a]P_e),
                 \qquad 0\le i\le4,                                  \tag{8}
$$
where the character is read in $\overline{\mathbf F}_p$, are linearly independent over $\mathbf F_p$ whenever
$$
        w_7=v_7(p^6-1),\qquad
       7^{e-2w_7}>3888(4(p-1)+1),\quad p>7.                          \tag{9}
$$
This includes both CM directions individually and uses the same prime $p$ as in (3).

For the proof take any nonzero $\mathbf F_p$-linear combination $U$ of the five functions. If (8) for $U$ vanishes, Frobenius to the sixth power, acting by a scalar on $E[\mathfrak l^e]$, propagates its vanishing to all twists of $\theta$ by characters of the quotient by $\mu_6(1+7^{e-w_7}\mathbf Z_7)$. The wild part of $\theta$ is primitive and $p^6$ generates $1+7^{w_7}\mathbf Z_7$. Fourier inversion on this quotient is permitted in characteristic $p$. The tame group at seven is exactly the image of $\mu_6$, and it acts trivially on every $U_i$. Setting $T=[7^{e-w_7}]P_e$ and $\zeta=\theta(1+7^{e-w_7})$, the resulting equation is
$$
        \sum_{b\bmod 7^{w_7}}\zeta^b U([s]P_e+[b]T)=0
                 \quad(s\equiv1\bmod 7^{w_7}).
$$
As a rational function of $[s]P_e$ the left side has a noncancelling pole: the $7$-power translates have disjoint copies of the old pole grid. Its polar degree is at most $7^{w_7}\cdot3888(4(p-1)+1)$, while the displayed coset contains $7^{e-w_7}$ distinct regular points. This contradicts (9). The same argument allows coefficients in $\mathbf F_{p^a}$ on replacing $w_7$ by $v_7(p^{6a}-1)$.


The first two of the five rows admit an instructive calibration in the same field. The invariant derivation satisfies $D^p=H D$: its $p$th power is again invariant, and $Dy=(1+Hy^{p-1}+\cdots)^{-1}$ gives $D^p y(O)=H$ by $(p-1)!=-1$. Since $z=y+O(y^p)$ at the identity, translation and the order $p-1$ Taylor coefficient give $U_1=-D^{p-1}\bar G$. The function $D^{p-1}\bar G-H\bar G$ is a $p$th power in the function field over the perfect residue field, by applying $D$. At an old pole of residue $r$ its leading term is $-r w^{-p}$. Every such $r$ lies in $\mathbf F_p$, since $p$ splits in $K$, and its $p$th root has precisely the same principal part as $-\bar G$. The two functions differ by a constant, which is zero by $G(O)=U_1(O)=0$. Therefore
$
                  U_1=\bar G^p-H\bar G.                              \tag{10}
$
In particular, if arithmetic Frobenius at $p$ acts by $b_p$ on $E[\mathfrak l^e]$, the ratio of the $i=1$ to the $i=0$ entry in (8) is exactly $\theta(b_p)^{-1}-H$. This is consistent with their independence over $\mathbf F_p$: the multiplier lies in the character field, and need not belong to its prime field. It also identifies explicitly a component of the moving nonvanishing already supplied by the old Frobenius action.

For comparison, the complete unweighted sum on the same exact-order sphere is the difference of the two full division sums on $E[\mathfrak l^e]$ and $E[\mathfrak l^{e-1}]$. For a generator $\lambda$ of $\mathfrak l$, the full sum of $G(z+T)$ on $E[\lambda^b]$ is $\lambda^b\chi(\lambda)^{-b}G([\lambda^b]z)$, using the shifted-zeta distribution and the entire old character. This identity has good reduction at $p$. Since $[\lambda^b]$ commutes with every tame scalar, the coefficient of $y^{i(p-1)}$ here depends only on the coefficients of $G$ in the same tame branch up to that degree. If $A_1,\ldots,A_4$ vanish, all the complete unweighted sums of the $U_i$ in this range therefore vanish, including $i=0$ because $G(O)=0$. The independent values (8) are genuine nontrivial one-sided character projections. A comparison preserving the fixed factor for $E_{225}$ would have to identify one of these projections with such a factor; the complete sphere sum itself has the different behavior just computed.
