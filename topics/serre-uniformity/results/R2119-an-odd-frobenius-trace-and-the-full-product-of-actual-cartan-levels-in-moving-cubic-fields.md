# An odd Frobenius trace, the full product of actual nonsplit levels, and a moving family of two-division cubics

Let $E/\mathbf Q$ be non-CM. Suppose the splitting field $L=\mathbf Q(E[2])$ of the three nonzero two-torsion points is a totally real $S_3$-extension. Write $k=L^{A_3}$, $D=\operatorname{disc}k>0$, and $i=\chi_{-4}$. Every product below is formed from any finite set of genuine exceptional primes $p>37$ of this same $E$, with any attained nonsplit-normalizer exponents $a_p\ge1$. Put $N=\prod p^{a_p}$, and denote the actual rotation characters by $\varepsilon_p$. No integrality, relative class-number or unit-group condition is imposed. Constants in the fourth-power estimates inherit the possible ineffectivity of the Siegel bound in [R2090](R2090-the-fourth-power-two-division-discriminant-and-all-eligible-cartan-depths.md).

1. Suppose $q\equiv3\bmod4$ is prime and $E[2]$ is unramified there with Frobenius a three-cycle. There is a quadratic twist with good reduction over $\mathbf Q_q$. If $A_q$ is its trace, then $A_q$ is odd, $0<|A_q|\le2\sqrt q$, and
   
$$
       \prod_{\varepsilon_p(\mathrm{Fr}_q)=-1}p^{a_p}\mid A_q,
       \qquad
       \frac{N}{\gcd(N,|A_q|)}\ll_\epsilon D^{1/4+\epsilon}.
       \tag{1}
   
$$
   In particular at $q=3$ one has $N\ll_\epsilon D^{1/4+\epsilon}$, including a supersingular good twist at three, where $A_3=\pm3$. More generally the loss is absent if $|A_q|$ is smaller than every coefficient prime in the specified product. Each $A_q$ here is the trace of one curve, common to all the coefficient primes. The absolute value is independent of the choice of good quadratic twist.

2. The same estimate without the trace factor holds if the inertia of $E[2]$ at three contains a three-cycle and the local quadratic character of $k$ on $G_{\mathbf Q_3}$ differs from $i$. This includes both the split and the ramified local quadratic algebra for $k$. The equality of local Cartan and two-division signs on this wild cubic branch is already proved in [R2102, “One local conjugation action”](R2102-the-complete-dyadic-table-and-simultaneous-fourth-power-depths.md). The conclusion here uses a common Frobenius lift in its kernel for all the levels.

3. For an integer $t\ge4$, let $F_t=\mathbf Q(\theta)$, where
   
$$
                        \theta^3+t\theta^2-t=0.
   
$$
   Suppose $4t^2-27$ is nonsquare, and that a field of definition of one nonzero point of $E[2]$ is isomorphic to $F_t$ over $\mathbf Q$. Either of the following conditions suffices:
   * $3\nmid t$;
   * $3\mid t$, and either $3\nmid v_3t$ or $t/3^{v_3t}\not\equiv\pm1\bmod9$.

   Then, with $D=\operatorname{disc}\mathbf Q(\sqrt{4t^2-27})$, one has
   
$$
                          N\ll_\epsilon D^{1/4+\epsilon}
                              \ll_\epsilon t^{1/2+\epsilon}.             \tag{2}
   
$$
   This also applies to a single residual prime without a second level. For instance for any fixed $\delta>0$ there is a bound depending on $\delta$ beyond which $p$ cannot be exceptional on **any** non-CM $E$ with these two-division data and $t\le p^{2-\delta}$. In particular one may take $t=2p$ for $p\equiv11\bmod12$. The discriminant grows with this parameter. The estimate is uniform over all the rational $j$-invariants with the specified two-division field, including all their actual pole configurations.

## A single group element for every indicated level

By [R2090 (2090.2)](R2090-the-fourth-power-two-division-discriminant-and-all-eligible-cartan-depths.md), for any one $s\in G_{k(\sqrt{-1})}$ the product of the levels on which $\varepsilon_p(s)=-1$ is $\ll_\epsilon D^{1/4+\epsilon}$. This hypothesis uses an element fixing the entire biquadratic field, including $\sqrt{-1}$. Complex conjugation $c$ fixes $k$, and $i(c)=\varepsilon_p(c)=-1$ for every coefficient prime because all the actual Cartan fields are imaginary. We construct another element $g$ from one decomposition group such that $s=cg$ fixes $k(\sqrt{-1})$.

On the unramified three-cycle branch let $q$ be as in part 1. Potentially multiplicative reduction is impossible: the quadratic twist to a Tate curve preserves the mod-two representation, and the Tate curve has its subgroup $\mu_2$ rational. This is incompatible with the irreducible local Frobenius on $E[2]$. For potentially good reduction, the finite geometric inertia acting trivially on $E[2]$ is contained in $\{\pm1\}$. Indeed the kernel of reduction modulo two on $T_2(E)$ is pro-two. An element of order four acting by $I+2B$ would have square $I\bmod4$, although an order-four elliptic automorphism has square $-I$. In characteristic $q\ne2$ the only possible involution is $[-1]$. This also handles $q=3$ and does not presume tame inertia there. If the nontrivial scalar inertia occurs, the scalar quadratic character on odd-residual-characteristic inertia is tame and is removed by ramified quadratic twist. The unramified Tate-module criterion gives the asserted good model. Any further twist preserving good reduction is unramified, so it changes the trace at most by sign.

The good Frobenius still has order three on the two-torsion, hence odd integral trace $A_q$. At the odd prime $q>37$ itself a good quadratic twist at an exceptional coefficient would have to be supersingular, by the own-coefficient normalizer alternative. Its trace would be $0\bmod q$ and hence zero by the Hasse bound, contradicting odd trace. Thus $q$ is not a coefficient in the product. At every coefficient the twist is scalar and does not change the rotation character or its unramifiedness at $q$. At an attained level an element outside the nonsplit Cartan has trace zero over $\mathbf Z/p^{a_p}$ (the semilinear map $x\mapsto u\bar x$ has trace zero). Consequently every $p^{a_p}$ with negative Frobenius value divides the one nonzero integer $A_q$, and their product divides it as well.

Take $g$ to be a degree-one Frobenius lift at $q$. Its sign on $k$ is positive by the original three-cycle, and $i(g)=-1$ because $q\equiv3\bmod4$. Thus $cg$ is the promised element, negative on exactly the split-Cartan-character slots. The result of R2090 and the preceding divisibility give (1). For $q=3$ the nonzero absolute odd trace is 1 or 3, and neither has a coefficient factor. In comparison, [R2102](R2102-the-complete-dyadic-table-and-simultaneous-fourth-power-depths.md) already gives the whole-product fourth-power bound at $v_2J=8,12$, at several other dyadic rows, and at the specified good ordinary three-adic row. Here the unramified two-division three-cycle works also for the good supersingular three-adic twist. No conclusion on the trace-zero supersingular twist is used.

On the wild branch, the nontrivial order-three subgroup in the inertia of $E[2]$ again precludes a quadratic twist of a Tate curve. Good reduction after extension identifies this subgroup with the projective wild $C_3$ in the automorphism group of the good special fiber. Its action on both the actual two-torsion and the projective $p$-torsion is faithful: it acts by a three-cycle on the former and by a determinant-one non-scalar element on the latter. Thus conjugation by $D_3$ on it gives the same character on every module, namely $\chi_k=\varepsilon_p$ on $D_3$, exactly the wild part of R2102 cited above. Since $i$ is nontrivial and differs from $\chi_k$ there, it is nontrivial on $\ker(\chi_k|D_3)$. Choose $g$ in that kernel with $i(g)=-1$. Then $cg$ fixes $k(\sqrt{-1})$ and is negative at **every** original level, as required.

## Verifying the cubic fields and the local input

A rational root of the monic polynomial would be an integer $r$. The equation $r^3=t(1-r^2)$, together with $\gcd(r,1-r^2)=1$, excludes $|r|\ge2$. None of $0,\pm1$ is a root. The discriminant is $t^2(4t^2-27)>0$. It follows that the splitting field is totally real of group $S_3$ under the nonsquare hypothesis and its sign field is the one asserted. Since $4t^2-27$ is odd and $1\bmod4$, its squarefree part is $1\bmod4$ and $D\le4t^2-27$.

For $3\nmid t$, the values of the polynomial at $0,1,-1\bmod3$ are $-t,1,-1$; the polynomial is separable and irreducible there. The first test therefore applies. Write $t=3^ju$ with $j\ge1$ and $u$ a three-adic unit. If $3\nmid j$, the Newton polygon is the single segment of slope $-j/3$; all three roots have valuation $j/3$, forcing a ramification index divisible by three. For $j=1$ the sign squareclass is $4u^2-3$, a square in $\mathbf Q_3$. For $j\ge2$ the valuation of $4t^2-27$ is three and $k$ is ramified there. In particular its character is different from the unramified nonsplit $i$ in either case. If $j=3b>0$ and $u\not\equiv\pm1\bmod9$, replace $X$ by $3^b Z$. The resulting polynomial is $Z^3+3^{2b}uZ^2-u$. Translating $Z$ by the sign $v=\pm1$ congruent to $u\bmod3$ makes this polynomial Eisenstein: its constant has valuation one from $v-u\bmod9$, and both other nonleading coefficients are multiples of three. This is another actual wild cubic case. We claim no automatic wild ramification when $3\mid j$, $j>0$, and $u\equiv\pm1\bmod9$. This proves the asserted family bound.

## An actual two-division parametrization with supersingular reduction at three

Here is a local scope check where the old $v_2J=8,12$ and ordinary $v_3J=0$ rows do not apply. Let $p>37$, $p\equiv11\bmod12$, and $t=2p$. The polynomial at $p$ is Eisenstein, and $4t^2-27\equiv-27\bmod p$ is nonsquare. Choose an integer $s$ odd, $s\equiv t\bmod3$ and $9s\equiv6t+9p^2\bmod p^3$. Let $\theta_i$ be the three roots, $\beta_i=\theta_i^2+s\theta_i$, and $\mathcal E_s:y^2=\prod_i(x-\beta_i)$. From
$\beta_i-\beta_j=(\theta_i-\theta_j)(s-t-\theta_k)$ the discriminant $D_s$ of the monic cubic is

$$
 D_s=t^2(4t^2-27) f_t(s-t)^2,\qquad f_t(X)=X^3+tX^2-t.

$$
No two $\beta_i$ coincide, and Galois permutes them exactly as it permutes the $\theta_i$. Their first symmetric function is $t^2-st$, and their second is $2t^2-3st$. Hence

$$
     J_s=256 C_s^3/D_s,\qquad
     C_s=t\{\,t(t-s)^2-6t+9s\,\}.                                  \tag{3}

$$
At two, $v_2 C_s=1,\ v_2D_s=2$. At three, $v_3C_s=1$ and $D_s$ is a unit. At $p$, the specified residue for $s$ gives $v_pC_s=3,\ v_pf_t(s-t)=1,\ v_pD_s=4$. It follows that

$$
                        v_2J_s=9,\qquad v_3J_s=3,\qquad v_pJ_s=5.   \tag{4}

$$
The good quadratic twist at three has $j=0\bmod3$ and its odd trace is $\pm3$, not a nonzero ordinary trace. Its three-cycle remains unramified on $E[2]$. The parameter $s$ may vary in an infinite arithmetic progression. The function (3) has a pole at each pair collision and tends to a finite value as $s$ tends to infinity; it is nonconstant. There are therefore infinitely many nonintegral rational $J_s$ on that progression, yielding non-CM curves. These are realizations of the local hypotheses and two-division fields; no exceptional prime or satisfaction of every necessary pole condition is asserted for the examples. Result (2) concerns all curves with that two-division field, not just (3) or the particular calculation (4).

The bounds continue to depend on the underlying cubic field. They do not give an absolute bound for arbitrary $E[2]$.