# R40 supplement. The saturated Hecke quotient and common original integer readings

The symbols $\pi,\bar\pi,a_p$ retain R36's actual CM Fourier-root normalization. Signed representatives in the quaternion sphere have the same even-degree operator but do not replace these Fourier roots; see the explicit convention in [R40](R40-native-quadratic-digit-in-the-ordinary-cm-weight-two-p-lattice.md).

**Proved intermediate result.** The two original ordinary digits are read from two explicit integers with one common unit denominator. A horizontal upper valuation bound on their numerators remains unproved.

Use the joint fixed sources $G_{d,m},H^\pm_{d,m}$, $p=\pi\bar\pi$, $m=p-1$, $n=2m$, $S=\mathbb Z_p[X,Y]_n$, and the unmarked $Z=Z_n\in S^*$ normalized as in [(J1) of the common-vector supplement](R40-supplement-one-unmarked-cm-vector-for-both-fixed-rows.md). Here $\mathcal H_2=\mathcal H\otimes\mathbb Z_2$ is the maximal Hurwitz order at 2 and $\mathcal H_2^\times$ is its unit group. Distinguish the unmarked Brandt operator $A_p$ on $S^*$ from its transpose $T$ on $S$. Thus
$$
 (TP)(X,Y)=\sum_{\alpha\ {\rm primary},\,N\alpha=p}
                        \sigma(\alpha)P(g(\alpha)(X,Y)),\quad
 \langle Z,TP\rangle=\lambda\langle Z,P\rangle,\quad
 \lambda=\pi^{2p-1}+\bar\pi^{2p-1}.
$$
The two original integer readings can be evaluated in the same saturated rank-one quotient.

**Smith and projector.** On $S^*/p$, $E=\mathrm{span}\{e_a:a\in\mathbb P^1(\mathbb F_p)\}$ contains the image. On $D(1),K(1)$ in $E$ the equations are $A_pD=aD-K,\ A_pK=0$, where $a=a_p(E_1)$. These vectors are independent for large $p$: $D(1)_b=\sigma_b=\pm1$, $K(1)_b=1$, and all $p+1$ signs cannot be the same as their sum $a$ is within $2\sqrt p$. On the quotient of $E$ by their span, $A_p^2=1$. Since $a\not\equiv0,\pm1\bmod p$, the eigenvalue $a$ has algebraic multiplicity one on the whole $S^*/p$. The complementary generalized space has minimal polynomial dividing $h(X)=X^2(X^2-1)$: the zero on $S^*/E$ contributes one further factor $X$, and $X(X^2-1)$ kills the complementary part of $E$. The same facts hold on the transpose $S/p$.

Over $\mathbb Z_p$, the characteristic polynomial of $T$ is $(X-\lambda)P(X)$, $P(\lambda)\in\mathbb Z_p^\times$, by the characteristic-zero CM lift and this simple residual root. The two factors are relatively prime over $\mathbb Z_p[X]$, hence the integral lattice splits as the direct sum of the rank-one $\lambda$-line and its $P$-primary complement $C$. On the latter $T-\lambda$ is invertible. In particular its Smith factors are units on $C$ and zero on the line. Its full integral image is
$$
        (T-\lambda)S=\{x\in S:\langle Z,x\rangle=0\}.
$$
Here $Z$ is a primitive eigenfunctional, so its restriction to the rank-one summand is a unit. The four exact extreme zero sources $H^\pm_{d,m}$ already belong to this saturated image. They impose no further linear relation on the rank-one quotient.

Let $e$ be the exact projector onto that line. On it $h(T)=h(\lambda)$, a $p$-unit; on $C$, $h(T)C\subset pC$ by the preceding annihilator modulo $p$. Therefore
$$
               e\equiv h(T)^3/h(\lambda)^3\quad\bmod p^3
$$
as an integral operator, with no bound needed for any congruence index.

**A common ordinary integer pair.** For any line $b$ write $e_b$ for its evaluation on a chosen representative. To test the output at the Gaussian axis use $\mathbf e_1=(1,0)$. Equations (J1) and $\sigma(\pi)=\sigma(\bar\pi)=1$ show $\langle Z,X^n\rangle\equiv a-1\bmod p$; among projective evaluations of $X^n$, all but the vertical axis are 1. The dual-to-polynomial intertwiner
$$
             j(u)=\big\langle u,\,(X\,Y'-Y\,X')^n\big\rangle_{X',Y'}
$$
sends $Z$ to a $\lambda$ eigenpolynomial over $\mathbb Z_p$. Indeed $\det(gx,y)=\det(x,g^\dagger y)$ for the adjugate $g^\dagger$, and the primary shell with its signs is invariant under $\alpha\mapsto\alpha^\dagger$. Evaluated at a projective line $b\bmod p$, one has $j(Z)(b)\equiv\sum_{a'\ne b}(\sigma_{a'}-a^{-1})=a-\sigma_b\bmod p$. In particular it is a unit at every line; it generates the integral $\lambda$-line. Also $\langle Z,j(Z)\rangle\equiv a^2-1\bmod p$, by summing all $w_bw_c$ with $b\ne c$, $w_b=\sigma_b-a^{-1}$. These formulas pay the denominator in the following ordinary quotient:
$$
 B_p=(h(T)^3X^n)(1,0)\in\mathbb Z[i],\qquad
 A_{d,p}=(h(T)^3G_{d,m})(1,0)\in\mathbb Z[i].
$$
More explicitly the preceding evaluations give $B_p\equiv h(a)^3(a-1)/(a+1)=a^6(a-1)^4(a+1)^2\pmod p$. Thus $B_p$ is a unit at $\pi$, $A_{d,p}\in p^2\mathbb Z_p$, and both original digits satisfy
$$
  2\bar\pi\, s_d\equiv
             -(a-1)\, A_{d,p}/(p^2 B_p)\pmod p .
$$
This follows by taking the ratio of the two projected vectors at $(1,0)$ and applying (J3). In particular only the single numerator for each original row matters. Modulo $p^3$, each $T^j$ here equals the indicated full norm-$p^j$ primary Hecke shell, since the repeated backtracking terms have scalar $p^{n+1}$. The operator $h(T)^3=T^{12}-3T^{10}+3T^8-T^6$ thus involves four specified shells with fixed coefficients.

**Rank of the native middle pairing.** On degree $m$ binary forms let $B_Z(F,G)=\langle Z,FG\rangle$. Modulo $p$, evaluation $F\mapsto (F(b))_b$ identifies their $p$-dimensional space with $\sum_b x_b=0$ in $\mathbb F_p^{p+1}$: each monomial of degree $p-1$ sums to zero on the projective lines, and a nonzero such polynomial cannot vanish on all $p+1$ lines. The form is the diagonal with weights $w_b=\sigma_b-a^{-1}$, restricted to that hyperplane. All weights are nonzero; the restriction is nonsingular if and only if $\sum_b1/w_b\ne0$, because the orthogonal complement to the hyperplane for the full diagonal is generated by $(1/w_b)_b$. The sum equals $a(a^2+1)/(a^2-1)\bmod p$. If $a^2+1\equiv0\bmod p$, then $\pi\mid\bar\pi\pm i$. Its Gaussian norm is $p+1\pm2\Im\pi$. For split primes $p>5$ the odd difference from $p$ is nonzero and has absolute value less than $p$, which excludes divisibility by $p$. Thus $B_Z$ has full rank $p$ for every sufficiently large split prime. It is a signed form and this full rank does not imply that either of the two specific old middle functionals is nonzero at the divided order. The horizontal valuation bound on the actual integers $A_{d,p}$ is still open.

## Ordinary integer coefficients

In fact $A_{d,p}$ and $B_p$ lie in $\mathbb Z$. Write $\gamma=z+w j$, so quaternion conjugation by the Hamilton unit $j$ gives
$j\gamma j^{-1}=\bar z+\bar w j$, with $g(j\gamma j^{-1})=\overline{g(\gamma)}$ entrywise. Conjugation affects just the signs of the second and fourth Lipschitz coordinates, so it preserves each chosen old parity gauge. Its old image tuple is $j y$. Uniqueness of the integral, parity-adjusted generator up to $\pm1$ therefore gives $j\gamma_yj^{-1}=\pm\gamma_{j y}$.

The split old weight is fixed under $u\mapsto-1/u$, since both 73 and 137 are $1\bmod4$. At 3 the unit $j$ normalizes the nonsplit torus, and sends its base line $(1:0)$ to $(1:1)$, of norm 2 modulo 3. Thus $v_{137}(j y)=v_{137}(y)$ and $v_{219}(j y)=-v_{219}(y)$. For the dyadic signs write $\gamma_y^{-1}=c_d k_y$ with $k_y\in J_2$. The character $\sigma$ is fixed by conjugation by $j$; in the coordinates $x+yi+zj+wk$ this replaces $w$ by $-w$, which preserves $(-1)^{(z+w)/2}$ for even $w$. Hence $W_d(j y)/W_d(y)=\sigma(c_d^{-1} j c_d j^{-1})$. For 137 this is $+1$. For 219, writing $r=1+i+j$, $c_d=r^{-1}$, direct quaternion multiplication gives
$$
        c_d^{-1}j c_dj^{-1}
          =r(1-i+j)^{-1}=(1+2i-2k)/3.
$$
The sign is $-1$ since the last coordinate divided by two is $-1/3$, odd in $\mathbb Z_2$. Central signs do not affect $\sigma$. Thus $\xi_{j y}=\xi_y$ in both original rows. The polynomial $G_{d,m}$ is invariant under coefficient conjugation: $y\mapsto jy$ conjugates the two linear forms and their product, with any simultaneous sign erased. Its coefficients are Gaussian integers and hence ordinary integers. The same conclusion holds for $H^\pm_{d,m}$. The norm-$p$ primary sphere is stable under $\alpha\mapsto j\alpha j^{-1}$ with its sign $\sigma$. Therefore $T$ preserves $\mathbb Z[X,Y]_n$. Evaluating its stated integral polynomial at $(1,0)$ proves the assertion about both numerator and its common denominator. In particular common bad reduction forces divisibility of both ordinary numerators by $p^3$; their absolute size is not bounded by this argument.


The fixed involution signs were also verified independently against the complete enumeration in [R38](R38-unit-first-neighbor-energies-of-both-original-old-projections.md): on the 136 and 288 nonzero old supports the two ratios $v_d(jy)/v_d(y)$ and $W_d(jy)/W_d(y)$ were respectively $+1,+1$ and $-1,-1$. The signed product was invariant at every old direction, including the zero-weight axes. This finite check is supplementary to the explicit character proof above.
