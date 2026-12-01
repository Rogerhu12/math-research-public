# A square obstruction from fixed Gaussian torsion for the supersingular quadratic coefficient

**已证明。** 取充分大的 $p\equiv3\bmod 8$，$d=137$，$F=\theta(\psi_1^p)$。固定导子的绝对收敛临界比值
$$
 J_p=d^{p-1}\sqrt d\,L(F\otimes\chi_d,p)/L(F,p)
$$
属于 $p^2\mathbf Z_{(p)}$。若原 $E_{137}$ 正号二阶系数模 $p$ 为零，则 $\chi_d(p)J_p/p^2$ 的剩余是平方（容许零）。因此，若该剩余是非平方，原通常 $\Sha(E_{137}/\mathbf Q)[p^\infty]$ 有限。$J_p$ 可直接用同一固定 lemniscatic 曲线的一组 $d$-除点表示，公式只含一个与 $p$ 同变的微分阶。尚未得到无穷多个这样的非平方。

Put $h=(p-1)/2$. Use the single real period $\Omega_F^+=-4L(F,1)$ and the symbols $S_j(M,\chi)$ of the [two-critical-value comparison](R1082-two-critical-values-on-one-supersingular-gaussian-eigenform-detect-the-original-plus-quadratic-coefficient.md). Write
$$
 b_p=S_h(p,\chi_{-p}),\qquad b_{dp}=S_h(dp,\chi_{-dp}),\qquad S_0=S_0(d,\chi_d).
$$
The full Steinberg-symbol calculation at the ramified circle gives $b_p\equiv(-1)^h(1-p)/4=-1/4\bmod p$. For $d=137$ the same calculation gives $b_{dp}\equiv0\bmod p$: at the bottom the tame sum is the real Gauss sum times $L(E_{137},1)/\Omega_{E_1}^+=0$. This uses both genuine plus cycles. The exact input for the quadratic coefficient is
$$
 p^2 U_p=-\chi_d(p)(1+p^{p-1})(1-32^{-h})S_0+2b_{dp},\qquad
 U_p\equiv -2h^2[T^2] L^+_{E_{137}}\pmod p,\qquad S_0=-J_p/4.
 \tag{1}
$$

### The square at the two negative fundamental discriminants

There is a rational number $r_p$ such that $b_{dp}=b_p r_p^2$. This requires a rational theta line admitting both Fourier evaluations and a nonzero reference coefficient. For this purpose apply Sirolli and Tornaría, *Math. Z.* **302** (2022), Theorem 9.2, formula (9.3), with $g=F$, $N=32$, $k=h$. The level is nonsquare, the central character is trivial and $2+2h=p+1$. The two negative fundamental discriminants $-p,-dp$ have the same real sign and the same dyadic squareclass, since $d\equiv1\bmod8$. Both are prime to 32. Their common twisting sign is positive, as witnessed by the nonzero $b_p$. Consequently they satisfy (9.1) for the same type. In the paper's rational construction the quaternion algebra ramifies at 2 and infinity and one uses an order of discriminant 32. In the usual quadratic-character convention the auxiliary discriminant $l=1$ already works: both negative discriminants are $5\bmod8$, hence inert at 2; the auxiliary discriminant is positive and split there. The required untwisted central value of $F$ is nonzero by the $d=1$ tame, minus-symbol calibration in the [full comparison](R1082-the-supersingular-steinberg-symbol-of-the-full-wild-circle-and-the-original-plus-second-coefficient.md). Equivalently one can use the existence assertion in Theorem 9.2 without prescribing $l$.

The coefficients may be taken rational up to one scalar. Indeed the harmonic homogeneous polynomials of degree $h$ on the rational trace-zero ternary space are defined over $\mathbf Q$ (the Laplacian of its norm is rational). The finite quaternionic class space with those coefficients and all its Hecke operators are defined over $\mathbf Q$: impose the finite stabilizer relations on each representative and use rational conjugation for ideal neighbors. The eigenvalues of $\theta(\psi_1^p)$ are rational. The unique line fixed by the order units in its Jacquet–Langlands transfer therefore has a rational generator; see the paragraph preceding Lemma 6.7. In (4.11), (4.15) and (5.10), the only possible weight of type II is given at 2 by the real odd quadratic character of conductor four, as specified after Theorem 9.2. Weights of type I at any auxiliary prime are quadratic. The evaluations of rational polynomials and the finite stabilizer factors are rational. The holomorphic conversion in Proposition 2.3 for the rational field preserves these real coefficients. This gives rational Fourier coefficients $c_p,c_{dp}$ in the same normalization. No primitivity assertion about an independently selected half-integral weight lattice is necessary.

Equation (9.3) has the weight factor $|D|^{-h-1/2}$ and no ramified factor $2^{\omega(D,32)}$ for either discriminant. In their ratio this cancels exactly the $|D|^{h+1/2}$ in the Mellin formula for $S_h(|D|,\chi_D)$. In particular $c_p\ne0$ follows from $b_p\ne0$. Taking $r_p=c_{dp}/c_p$ proves the assertion, also when $c_{dp}=0$. The residual comparison $b_{dp}=0\bmod p$ and $b_p\in\mathbf Z_{(p)}^\times$ now give $r_p\in p\mathbf Z_{(p)}$.

### The fixed-torsion test

In (1), $(1+p^{p-1})(1-32^{-h})\equiv2\bmod p$, since $(2/p)=-1$. Thus $S_0=-J_p/4$ belongs to $p^2\mathbf Z_{(p)}$. With $\bar r$ denoting the reduction of $r_p/p$, substitution in (1) gives, including the two unit constants,
$$
 2U_p\equiv \chi_d(p)J_p/p^2-\bar r^2\pmod p.
 \tag{2}
$$
The claimed obstruction and the conclusion for the full usual group follow from (1) and the signed main-conjecture implication in the full comparison. In particular neither a mod-$p$ nonzero central value at another genus nor the archimedean sign of a square has been used to decide the residue of $J_p/p^2$.

Here is a finite geometric expression independent of the moving conductor $dp$. Let $\mathcal O=\mathbf Z[i]$, $\lambda=(1+i)^3$, $\mathscr E=\mathbf C/\Omega\mathcal O$, with $\Omega$ chosen for a lemniscatic Weierstrass model. Put
$$
 P_*=\Omega/\bar\lambda,\qquad P_b=\Omega(1+\bar\lambda b)/(d\bar\lambda)
       \quad(b\in\mathcal O/d\mathcal O).
$$
These are the whole $d$-division fiber of $P_*$. On the uniformization write $\wp$ for the Weierstrass function and $\partial=d/dz$ for the invariant derivative. Then
$$
 J_p=\frac1{\sqrt d}
   \frac{\displaystyle\sum_{b\in\mathcal O/d\mathcal O}
        \chi_d\!\left(N(1+\bar\lambda b)\right)\,(\partial^{p-2}\wp)(P_b)}
        {(\partial^{p-2}\wp)(P_*)}.
 \tag{3}
$$
Indeed, the primary generator of each ideal prime to 2 is uniquely specified by $\alpha\equiv1\bmod\lambda$. At the endpoint $s=p$ its primitive Euler summand is $\alpha^p/N(\alpha)^p=1/\bar\alpha^p$. The factor $\chi_d(N\alpha)$ is extended by zero at nonunits. In the twisted sum split the conjugate-primary progression into classes $1+\bar\lambda b\bmod d\bar\lambda$. On either lattice use $\sum_{\omega\in\Omega\mathcal O}(z+\omega)^{-p}=(-1)^{p-2}(\partial^{p-2}\wp)(z)/(p-1)!$. The denominator lattice scale is $\Omega^p/\bar\lambda^p$ and the numerator scale is $\Omega^p/(d\bar\lambda)^p$. The ratio gives (3). Absolute convergence justifies the splitting, and the denominator is nonzero by the Euler product. All torsion points, signs and the differential in the ratio are fixed before choosing $p$. Formula (1) gives the rational normalization of (3), so computing its reduction requires the quotient through the indicated power $p^2$. Divisibility by $p^2$ alone leaves (2) undecided.

### The original single-curve normalization

In fact the reference denominator in (3) can be removed from the nonsquare test. Write $\beta=\Omega_{E_1}^+$ and use the Coates–Liang–Sujatha rational normalization
$
 c_p^+(A)=(\Omega_A^+)^{-p}L(\bar\psi_A^p,p)
$
for either $A=E_1$ or $E_d$. Conjugating the ideals does not change the complete Hecke series. Since $p$ is odd, $\psi_{E_d}^p=\psi_1^p(\chi_d\circ N)$, with primitive Euler factors at $2,d$, and $\Omega_{E_d}^+=\beta/\sqrt d$. It follows in characteristic zero that
$
 J_p=d^h\,c_p^+(E_d)/c_p^+(E_1).
 \tag{4}
$

We compute the reference residue with its real period. The rectangular period lattice of $y^2=x^3-x$ is $\beta\mathbf Z[i]$: the least positive real period is $\beta$, the CM action is multiplication by $i$, and the curve has three real nonzero 2-torsion points (the rotated square lattice with real generator $\beta$ instead has only one). Choose $\Omega=\beta$ in (3). Write $E_j(z)=\sum_{\omega\in\beta\mathcal O}(z+\omega)^{-j}$ for $j>2$, and let $E_1^*(z)$ be the Eisenstein-summed first Kronecker function, the Weierstrass zeta function minus its real-linear quasi-period term. Splitting the primary progression as in (3) gives
$
 c_p^+(E_1)=\bar\lambda^{-p}E_p(P_*),
 \qquad c_1^+(E_1)=\bar\lambda^{-1}E_1^*(P_*)=\tfrac14 .
$
For the first-order identity one may initially sum $(\bar\omega+\bar z)|\omega+z|^{-2s}$ with $\Re(s)>3/2$, group the primary progression, and then continue to $s=1$. This gives exactly $E_1^*(z)$ with no unit-count factor, because each odd ideal has one primary generator. The last equality is the original real modular symbol on the path $\infty$ to $0$.

For a direct computation at the supersingular prime, take a fixed odd integer $r>1$ with $rP_*=P_*$, for instance $r=5$. On the complex curve the function
$
 R_r(z)=\sigma(rz)/\sigma(z)^{r^2}
$
is the division function up to a fixed nonzero factor. Its divisor is $[r]^*(0)-r^2(0)$ and it is an algebraic rational function up to scalar. For the invariant derivation $\partial$ its logarithmic derivative is
$
 g=\partial R_r/R_r=r E_1^*(rz)-r^2 E_1^*(z).
$
The real-linear corrections cancel. These functions and the evaluations below are integral at $P_*$ outside a fixed finite set of primes (for the division function this follows from its fixed algebraic model and from $rP_*=P_*\ne0$). The values $E_p(P_*)$ are integral there for all study primes by the derivative expression with denominator $(p-1)!$.

In characteristic $p$ the invariant derivation of this supersingular elliptic curve has $\partial^p=0$, the restricted $p$-power formula for the Hasse invariant. Conjugating $\partial$ by the rational function $R_r$ gives $\partial+g$. Evaluating its $p$-th power on $1$ yields $\partial^{p-1}g+g^p=0$. Indeed the other terms in $\partial^pR_r/R_r$ are the Bell polynomial terms indexed by partitions of $p$ other than $p$ or $1+\cdots+1$, whose integer coefficients are all multiples of $p$. In characteristic zero $\partial^{p-1}g=(p-1)!(r^p E_p(rz)-r^2 E_p(z))$. Wilson's congruence and $rP_*=P_*$ give
$
 (r^p-r^2)E_p(P_*)\equiv(r-r^2)^p E_1^*(P_*)^p\pmod p.
$
Discard the finitely many prime divisors of $r(r-1)$. We obtain $c_p^+(E_1)\equiv c_1^+(E_1)^p=1/4\bmod p$. Equations (2) and (4) and $\chi_d(p)d^h\equiv1$ give the single-curve conclusion
$
 c_p^+(E_{137})\in p^2\mathbf Z_{(p)},\qquad
 2U_p\equiv 4\,c_p^+(E_{137})/p^2-\bar r^2\pmod p .
 \tag{5}
$
In particular a nonsquare residue of $c_p^+(E_{137})/p^2$ suffices. The auxiliary square in (5) is allowed to vanish. Coates–Liang–Sujatha define $c_p^+$ in (19) of their first paper and prove their Selmer bound there for split ordinary primes; (5) uses the supersingular full-symbol comparison for its Selmer conclusion.

Further source: [Coates–Liang–Sujatha, §2, (19), (23) and the complex multiplication formula following (23)](https://arxiv.org/pdf/0901.3832).

Reference: [Sirolli–Tornaría, *Effective construction of Hilbert modular forms of half-integral weight*, §§4–6 and Theorem 9.2](https://arxiv.org/pdf/2107.04483), [published version](https://doi.org/10.1007/s00209-022-03140-2).
