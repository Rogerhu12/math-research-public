# The connected division polynomial gives a four-digit weight descent for the original derivative with a phase-free fixed old Fermat term

Keep $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $f=90$, the invariant parameter $dz=dx/(2y)$ and the actual rationally calibrated source
$$
              G(z)=\sum_{P}r_P E_1^*(z+P),\qquad G(0)=0 .
$$
Here $P$ ranges over the primitive old translation labels, so $r_P$ is the residue at $-P$. Their row is a single multiplicative character times a constant. Write $J_n=\partial^n G(0)$, $\partial=d/dz$, and choose the genuine connected Frobenius generator $a$ of norm $p$, where $p=6m+1$ is sufficiently large and ordinary. Let $\sigma(z)$ be the Weierstrass sigma function with $\sigma'(0)=1$ on the physical lattice $\Lambda$, $S(z)=\sigma(z)/z$, $L(z)=\log S(z)$ and $V(z)=z\,\partial G(z)$. Define
$$
             T_j(p)=[z^{p-1}]V(z)L(z)^j,\qquad j=1,2,3 .
$$
These three coefficients use only the original weights $6,12,\ldots,p-7$ because $L$ starts in degree six. The second input consists of a finite set of fixed nonzero algebraic numbers $W_P$ independent of $p$. Fix $U=(0,15)$ and put
$$
 \Psi_a(z)=\frac{\sigma(az)}{\sigma(z)^p},\quad
 d_{a,P}=E_1^*(aP)-\bar a E_1^*(P),\quad
 q_P=\frac1p\log\left(\frac{\operatorname{Fr}(W_P)}{W_P^p}\right).
$$
The Frobenius is arithmetic at a chosen place of one fixed old normal field containing the $W_P$. All $q_P$ are integral there. The following congruence holds with all terms in that unramified completion:
$$
 \begin{split}
 \frac{J_{p-1}}{p(p-2)!}
 \equiv {}& T_1(p)-\frac p2T_2(p)+\frac{p^2}6T_3(p)\\
 &-\Psi_a(U)\sum_P r_P d_{a,P}
                   \left(q_P+\frac p2q_P^2+\frac{p^2}6q_P^3\right)
                    \pmod {p^3}.                                        \tag{1}
 \end{split}
$$
The factor $\Psi_a(U)$ is a unit, with its indicated canonical sigma normalization. If the right side is nonzero modulo $p^3$, the entire usual $p$-primary of the original rank-two curve is finite by the [original critical-value and corank bound](2026-12-13-one-fixed-power-series-and-its-prime-index-cubic-divisibility-test-for-the-whole-usual-primary-on-the-original-rank-two-curve.md). Formula (1) isolates the fixed old multiplicative contributions and does not require division by the elliptic logarithm in the varying-weight convolutions. Infinitely many failures of the cubic congruence are not established.

## The exact descending-weight identity

Since the lattice has six units, the quasiperiod map for $\sigma$ is $\lambda\mapsto\bar\lambda/A_\Lambda$ with $A_\Lambda=\operatorname{area}(\mathbf C/\Lambda)/\pi_{\rm real}$. The exponential factors in $\sigma(az)/\sigma(z)^p$ therefore cancel under lattice translation. The signs cancel as well: the sign of a translation depends on whether the lattice vector lies in $2\Lambda$, and $a$ acts invertibly on $\Lambda/2\Lambda$. The quotient $\Psi_a$ is even. It has a pole of order $p-1$ at $0$ and one zero at every nonzero $a$-division point. Its leading Laurent coefficient is $a$. It is precisely the polynomial over $K$
$$
            \Psi_a(x)=a\prod_{T\in(E[a]\setminus\{0\})/\{\pm1\}}
                                         (x-x(T)).
$$
The same formula with integer $n$ of odd degree uses $\sigma(nz)/\sigma(z)^{n^2}$. For the complex derivative,
$$
             \frac1a\,\partial\log\Psi_a(z)
               =E_1^*(az)-\bar a E_1^*(z).                              \tag{2}
$$
Indeed the holomorphic part is $\zeta(az)-\bar a\zeta(z)$ and the linear antiholomorphic terms cancel.

At the origin the Laurent expansion of $\Psi_a/a$ is $z^{1-p} S(az)S(z)^{-p}$. All subsequent powers advance by six. For every $s=p-1-6k>0$ occurring here one has $s\ge6$, and $\partial^{s-2}x/(s-1)!$ is an elliptic function with sole principal term $z^{-s}$ and no poles away from $0$. Subtract the sum of these polynomials with coefficients $c_{k,p}=[z^{6k}]S(az)S(z)^{-p}$. The remainder is constant. On taking $\partial$ and applying the old residue row, $\sum r_P\partial^{s-1}x(P)=-J_s$ since $\partial E_1^*=-x$. By (2) this proves the exact equality
$$
          [z^{p-1}]S(az)S(z)^{-p}V(z)
                       =-\sum_P r_P d_{a,P}\Psi_a(P).                   \tag{3}
$$
In particular all signs refer to the original translation labels.

## Fixed algebraic units and the removal of the old phases

Fix once for all a lift $z_P\in f^{-1}\Lambda$ of each of the finitely many old primitive points, their possible permutations, and $U$. Define
$$
  s_P=\exp(-|z_P|^2/(2A_\Lambda))\sigma(z_P),\qquad W_P=s_P/s_U .
$$
Under a lattice change of lift, $s_P$ is multiplied by a root of unity of order dividing $2f$. This follows from the preceding quasiperiod formula, since the imaginary part of $\bar\lambda z_P/A_\Lambda$ is a rational multiple of $\pi_{\rm real}$ with denominator dividing $f$. For any fixed odd integer $n>1$ with $n\equiv1\bmod f$, the nonzero algebraic division-polynomial value $\Psi_n(P)$ is a root of unity times $s_P^{1-n^2}$. This proves $s_P\in\overline{\mathbf Q}^\times$ with no transcendental scale left. In particular all $s_P,W_P$ are units at all sufficiently large study primes. Choose a fixed normal field containing them, $K$, the old torsion coordinates and the phase roots.

For any $a$ of norm $p$, the nonholomorphic exponential factors cancel identically in the division-polynomial identity for reduced sigma values. It follows that
$$
   \frac{\Psi_a(P)}{\Psi_a(U)}\,
      \frac{W_P^p}{\operatorname{Fr}(W_P)}
       =\epsilon_{a,P}\,
         \frac{s_{aP}/s_{aU}}{\operatorname{Fr}(W_P)},                 \tag{4}
$$
where $\epsilon_{a,P}$ belongs to a fixed finite group of roots of unity. As $p,a,\operatorname{Fr}$ vary, the right side belongs to a fixed finite set of nonzero algebraic numbers.

The left side of (4) reduces to $1$ at the marked place. The Frobenius part does so by definition. For the other part all nonzero $a$-division points are in the ordinary connected formal group and have parameter valuation $1/(p-1)$. This follows from the height-one formal group and its simple first-layer Newton polygon. Hence their $x$-coordinates have valuation $-2/(p-1)$. The displayed polynomial product shows that $\Psi_a(U)$ is a unit because $x(U)=0$. The ratio at any fixed old $P$ is $\prod_T(1-x(P)/x(T))$, which reduces to $1$. A member of a fixed finite set of algebraic numbers different from $1$ can reduce to $1$ at only finitely many primes. Consequently (4) is exactly $1$ for all sufficiently large $p$, simultaneously in the old labels:
$$
                     \frac{\Psi_a(P)}{\Psi_a(U)}
                             =\frac{\operatorname{Fr}(W_P)}{W_P^p}.      \tag{5}
$$
This argument fixes the root of unity in the actual division-polynomial values. Changing the initially fixed lifts of $P,U$ changes $W_P$ only by an old root of unity, whose Frobenius-to-$p$-power quotient is $1$ at the large primes in question.

## Four digits on both sides

The series $V$ starts in degree at least six, by unit symmetry and $G(0)=0$, and has integral coefficients through degree $p-1$: its coefficients are $J_n/(n-1)!$ with $n<p$, evaluated at a fixed regular section by an integral derivation. We need $S,L$ only through degree $p-7$. Those coefficients are integral. One verification is to use $w=x^{-1/2}$ and $dz=(1+225w^6)^{-1/2}dw$. Through the necessary degree its integration and series reversion have denominators $<p$. Substituting into $x=w^{-2}$ gives the regular terms of $x(z)$ through degree $p-9$. Integrating $\zeta'=-x$ and $L'=\zeta-1/z$ uses only nonzero denominators $<p$; exponentiating to this degree is integral as well. The coefficients of $S(az)-1$ through this range are multiples of $a^6$. Thus in (3) one may replace $S(az)$ by $1$ modulo $p^4$, and
$$
      [z^{p-1}]S(az)S(z)^{-p}V(z)
       \equiv \frac{J_{p-1}}{(p-2)!}-pT_1+\frac{p^2}{2}T_2
                                  -\frac{p^3}{6}T_3\pmod {p^4}.
$$
At the other end of (3), the zeroth moment $\sum_P r_P d_{a,P}$ vanishes exactly. Indeed both weighted old zeta sums are fixed multiples of $G(0)=0$ because the permutation $P\mapsto aP$ preserves the primitive support and multiplies its character row by a unit. In (5) the quotient is $\exp(pq_P)$. Expansion through degree three, substitution in (3) and division by $p$ give (1). Higher positive weights enter none of the three coefficients $T_j(p)$.
