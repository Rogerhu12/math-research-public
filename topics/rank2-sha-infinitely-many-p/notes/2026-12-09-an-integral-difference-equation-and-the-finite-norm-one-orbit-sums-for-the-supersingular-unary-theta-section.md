# An integral difference equation and the finite norm-one orbit sums for the supersingular unary theta section

Let $E:y^2=x^3+225$. Use the marked inert prime $p$, the elliptic coordinate curve $C$, the two symmetric lines and the reduced first-slot section $U$ of [the complete first Hamilton shell](2026-12-09-the-complete-first-hamilton-shell-in-the-connected-theta-group-and-its-reduction-to-a-fixed-space-of-sections.md). All assertions are at the sufficiently large inert primes specified there. In particular the fixed old character projectors and the two unit cutoffs at seven remain in the identity state $U\otimes V$. We work over a finite unramified coefficient integer ring $\mathcal O$ containing the original good data and $\mathcal O_{K,p}$, where $K=\mathbf Q(\delta)$ and $\delta^2=-3$. In the true sixfold second-slot sum $V^{(6)}(0)$ is a fixed unit and $U(0)=0$. All logarithms use the marked $p$-adic branch.

Write $t$ for the Néron parameter of $C$, $e$ for an integral algebraic frame of the first line at zero with rigidified value one, and $\mathcal M$ for its integral formal sections $\mathcal O[[t]]e$. The reduced analytic frame over the additive parameter $z$ represents $e$ by a formal series $e_{\rm hol}(z)$ of constant term one. The symbols $S_{\rm hol}(z)$ and $(S/e)(R)$ below denote, respectively, the reduced additive series of $S$ and its scalar in the integral frame at a formal point $R$. We write $S(R)$ in an evaluation formula when the latter frame is understood.

Let $\mathscr T=\mu_{p+1}$ and choose a topological generator $g$ of the principal norm-one units of $\mathcal O_{K,p}$. Put
$$
      c=-\frac{\log_p g}{p\delta}\in\mathbf Z_p^\times,\qquad
      \lambda=2\delta c=-\frac{2\log_p g}{p},\qquad r=p+1 .
$$
For $a\bar a=1$ there is an integral action $\rho(a)$ on $\mathcal M$ in which the reduced representative of $\rho(a)S$ is $S_{\rm hol}(az)$. Write $T=\rho(g)$ and $U_{\mathscr T}=\sum_{\epsilon\in\mathscr T}\rho(\epsilon)U$. We prove the following criterion. The usual $p$-primary group of $E/\mathbf Q$ is infinite if and only if there exists $F\in\mathcal M$ with $F(0)=0$ satisfying
$$
  (T-1)F=\lambda U_{\mathscr T},\qquad
       \sum_{j=0}^{p^{2h-1}-1}(T^j F)(R)=0
                   \quad (h\ge1,\ R\in C[p^h]).                       \tag{1}
$$
All points are evaluated in the chosen algebraic closure. There is at most one candidate with this initial value, even as a formal section over the fraction field. Its series is
$$
             F_{\rm hol}(z)=\lambda r\sum_{a\ge1}
                       \frac{u_{ar}z^{ar}}{(ar)!(g^{ar}-1)},\qquad
                       u_k=U_{\rm hol}^{(k)}(0).                       \tag{2}
$$
The orbit condition in (1) uses the action on the line as well as that on points.

## The integral norm-one action

For a ratio $a=c_0/\bar c_0$ with $c_0\in\mathcal O_K$ prime to $p$, the two pullbacks of the fixed symmetric line by $c_0,\bar c_0$ are canonically identified after rigidification. Indeed both identify with the same tensor power of the line, with exponent $\mathrm N(c_0)$, after the fixed even calibration. Division by $[\bar c_0]$ is an integral formal automorphism. Accordingly the action $\rho(a)$ on scalar series at $R$ is pullback by $[a]$ times the unit
$$
       \frac{[c_0]^*e}{[\bar c_0]^*e}([\bar c_0]^{-1}R).
$$
In the reduced additive frame this is exactly $S_{\rm hol}(az)$, by the equality of the two multipliers and the rigidified value at the origin. Such ratios are dense in the local norm-one group by Hilbert 90 and approximation at $p$. In characteristic zero every Taylor coefficient of $S_{\rm hol}(az)/e_{\rm hol}(z)$ in the parameter $t$ is continuous in $a$. Its values on the dense set are integral. This proves the required integral action on all of $\mathcal M$, including its group law. In the $e$ frame it has the form $K_a(R) (S/e)([a]R)$ for an integral unit $K_a$ independent of $S$.

For $R$ of order dividing $p^h$, the action on the line at $R$ factors through norm-one units modulo $p^{2h}$. To verify the scalar on a stabilizer, take a $p^h$-division point $P$ of $R$ in $C[p^{2h}]$. Formula (11) of the complete first-shell proof is the functoriality of the symmetric theta lift: in this frame $K_a(R)$ is the quotient of the rigidified first-slot evaluations of the lifts at $[a]P$ and $P$. Its proof applies to $[p^h]^*\mathcal L_1$ with arbitrary $h$ by the same rigidified pullbacks. It is also valid for any norm-one $a$ by approximation with $c_0/\bar c_0$ modulo $p^{2h}$ and continuity of evaluation. In particular $K_a(R)=1$ whenever $a\equiv1\bmod p^{2h}$. This proves the factorization with the full theta multiplier.

## Extracting the integrality on each shell

Take $n=p^m$, $L=p^{m-1}$, and a norm-exact $t_*$ as in the first-shell proof with $2t_*\bar t_*=-1$ and $\log_p(t_*/\bar t_*)=0$. Parametrize the coarse slopes modulo $n$ by
$$
                t_0=t_*\epsilon^{-1}g^{-j},\qquad
                \epsilon\in\mathscr T,\quad 0\le j<L .
$$
Write $B\in C[n]$ for the second-slot character and $R=B/t_*$ for the first-slot variable. Refining a slope by $t=t_0\exp(n\delta k)$ changes its theta vector at $B$ by $\xi_m(B)^k$, where $\xi_m(B)$ is the marked quadratic Weil character of equation (3) in the complete first-shell proof. It is an integral regular function on $C[n]$: it is a study-unit power of the Weil pairing $e_n(B,[\delta]B)$ in the given polarization, since both expressions have the same nonzero constant times the CM norm in a Tate basis. The character equals one precisely at those points of order $p^h$ with $2h\le m$, including the origin. If $m=2h$ the exponent $p^{2(m-h)}$ is divisible by $p^m$, so equality belongs to this case.

Here are the scalar functions whose integrality is tested by the finite flat trace. Remove the common scalar $24(-1)^m$ of the $24$ original generators and the even spherical coefficient. The canonical angular reps in the full depth $2m$ shell may replace the original ones modulo $p^{2m}$ in the original integral section. For the character $B$ extract its coefficient using the translated isogeny trace, divide by $n$ as in that proof, and divide out the common first-slot theta lift above $R$. Its remaining second-slot factor is exactly $V^{(6)}$, and one may read its scalar using its unit value at zero. The resulting function $F_m(R)$ on geometric points has the following two formulas:
$$
\begin{aligned}
 F_m(R)&=\frac{2\delta}{\xi_m(B)-1}\sum_{j=0}^{L-1}(T^jU_{\mathscr T})(R)
                                            &&(\xi_m(B)\ne1),\\
 F_m(R)&=\frac1n\sum_{j=0}^{L-1}
       (-2j\log_p g+\delta n(n-1))(T^jU_{\mathscr T})(R)
                                            &&(\xi_m(B)=1).
\end{aligned}                                                        \tag{3}
$$
Indeed the angular labels are $\log_p(t_0/\bar t_0)+2n\delta k$ and the refined vectors carry $\xi_m(B)^k$. Summing the $n$ refinements and the $(p+1)L$ coarse slopes gives (3) by the two geometric sums of that calculation. In applying the first-slot evaluation to a translate with first displacement $\epsilon g^jR$, its factor relative to the common lift is exactly $K_{\epsilon g^j}(R)$. This follows by the functoriality above on $C[n^2]$, and accounts for the $\rho$ rather than just the pointwise pullback in (3).

For completeness the same refinement law gives
$$
       (T^L S)(R)=\xi_m(B)^c S(R)\qquad(S\in\mathcal M,\ R=B/t_*).
                                                                        \tag{4}
$$
Multiplication of the first displacement by $g^L$ fixes its point modulo $n$. On the graph it corresponds to replacing the slope by $t\exp(n\delta c)$, since $g^{-L}=\exp(n\delta c)$. The second displacement is fixed. The half-Weil ratio of the two graphs is the phase $\xi_m(B)^c$ of the refinement law. After division by the common lift the remaining scalar is precisely $K_{g^L}(R)$, and the scalar acts on every section in that fiber. Using integral residues of $c$ modulo $p^m$ gives the same identity.

The marked integral content condition on the original logarithmic section at this $m$ is equivalent to extendibility of $F_m$ to a single regular integral function on the finite flat scheme $C[n]$. Indeed the trace of $[n]$ takes functions into $n$ times the target ring. Applied to a character coefficient it gives $n^2$ times that coefficient. The normalized trace and the symmetric theta lifts therefore give the required integral function if the original section is divisible by $n^2$. Conversely an integral function of these coefficients yields the integral family of translated sections on the graph; summing is the scheme trace and supplies the remaining factor $n$. These are exactly the two implications in the section on integral theta lifts of the first-shell proof. Scalar extraction is reversible here because the full second-slot vector is $V^{(6)}$ times the displayed function and has unit content. The reparametrization $B=t_*R$ is an integral formal automorphism at this inert prime.

## The bounded solution and its orbit means

Suppose all the logarithmic sections have the $p^{2m}$ content. Each $F_m$ in (3) extends integrally and has value zero at $O$. Since $C[p^m]$ is connected in the special fiber, it is cut out in the formal neighborhood by the distinguished equation for $[p^m](t)$. Its ring is a quotient of $\mathcal O[[t]]$. The formulas descend to the stated finite unramified ring: $g,t_*$ are CM-local units, the quadratic Weil character uses its marked CM form, the sums run over the whole specified fibers and all the graph splittings are rigidified. Equivalently one can check the extendibility after a finite flat splitting extension and descend the integral function by uniqueness from its generic values. Lift each $F_m$ to $\mathcal M$ in the $e$ frame. By compactness of the finite-extension integer ring and diagonal extraction, along an unbounded subsequence the coefficients tend to those of a single $F\in\mathcal M$. At any fixed torsion point of $p$-power order these values converge, since its parameter has absolute value strictly less than one and every tail is bounded uniformly. The same is true after any fixed power of $T$. We have $F(0)=0$.

Fix $R\in C[p^h]$ and take $m\ge2h$. On its entire finite $T$-orbit, including the line fibers, $T^L$ acts identically. In the second line of (3) the contribution with constant weight is killed by $T-1$. The identity
$$
       (T-1)\sum_{j=0}^{L-1}jT^j=L-\sum_{j=0}^{L-1}T^j
$$
holds on this orbit. Applying a second $T-1$ and recalling $L/n=1/p$ gives
$$
             ((T-1)^2 F_m)(R)=\lambda ((T-1)U_{\mathscr T})(R).
$$
Take the chosen limit, using evaluations on the finitely many neighboring orbit points and the integral multipliers $K_g$. The resulting equality holds at every $p$-power torsion point. A bounded nonzero scalar series in $\mathcal O[[t]]$ has only finitely many zeros in the open disk by Weierstrass preparation after removing its content. Thus the equality holds in $\mathcal M$. In the reduced additive coordinate every $T$-invariant formal section has constant series: $g$ has infinite order. The invariant section $(T-1)F-\lambda U_{\mathscr T}$ vanishes at zero, proving the first equation of (1) and (2).

Use that equation again at the same $R$. Now the second line of (3) gives the exact formula
$$
              F_m(R)=F(R)-L^{-1}\sum_{j=0}^{L-1}(T^jF)(R)
                         \qquad (m\ge2h).                             \tag{5}
$$
The constant-weight term is zero by telescoping. On this orbit the mean in (5) equals the mean for $m=2h$, by periodicity including the multiplier. As $F_m(R)$ tends to $F(R)$, that single mean must be exactly zero. This proves the second condition of (1). The limiting construction involved only bounded integral series when deducing an identity from values on torsion.

Conversely suppose (1) holds. At $\xi_m(B)=1$ use (5) and the orbit condition to obtain $F_m(R)=F(R)$. At $\xi_m(B)\ne1$ substitute the first equation of (1) into (3) and telescope, using (4). On the complete finite scheme the matching interpolant is
$$
           F_m(R)=
             \frac{\xi_m(t_*R)^c-1}{c(\xi_m(t_*R)-1)}\,F(R).           \tag{6}
$$
Indeed $((1+Y)^c-1)/(cY)$ belongs to $\mathbf Z_p[[Y]]$ with constant term one. Substitution of $Y=\xi_m-1$ converges on the complete finite ring because its reduction is nilpotent. The resulting power agrees with the indicated power on all characteristic-zero points and the factor equals one at the origin of the cyclotomic coordinate. This proves integral extendibility simultaneously for all the character coefficients. By finite flat trace (6) supplies the full content $p^{2m}$ at every $m$, including the error of replacing the original angular labels. The geometric input in the forward implication is the whole-section congruence of [the balanced finite elliptic section, equation (9)](2026-12-09-a-finite-elliptic-section-forced-by-all-balanced-conductor-seven-tests-on-one-hamilton-shell.md).

To pass back from this content condition to the usual group it suffices to evaluate at the trivial seven branch. At zero the six rotations give six identical terms. The even-shell determinant calculation [in the balanced comparison, equation (8)](2026-12-09-a-family-of-definite-toric-periods-fixing-the-curve-with-coefficient-225-and-the-oriented-euler-factor-at-seven.md) is
$$
        Z_m'(1)=p^{m-1}B_{\rm cut}'(0)\pmod {p^{2m-1}} .
$$
The angular logarithm contributes the fixed principal-generator logarithm of valuation one. The mass is zero, and the $24$ generators and six rotations are study units. Thus content $p^{2m}$ at all $m$ forces $B_{\rm cut}'(0)=0$. Its factor relative to the original signed derivative on this branch is nonzero, with local factor $(1-z_7)(1-z'_7)/(1-1/7)$ from the balanced comparison. The signed derivative vanishes exactly when the usual group is infinite by [the supersingular mixed regulator and signed Bockstein, (S4)](2026-12-09-the-supersingular-mixed-regulator-and-the-signed-bockstein-of-the-coefficient-225-curve.md). This proves the equivalence in (1) for the original curve.

## A zero forced in the interpolation of the positive-angle coefficients

Use $b$, $w_n$, and the bounded analytic function $N_p=N_p^U$ of [the curvature recurrences and all multiples of the supersingular angle](2026-12-09-the-curvature-recurrences-of-the-original-unary-theta-section-and-all-multiples-of-its-supersingular-angle.md). One consequence of (1) applies at every sufficiently large inert prime with infinite usual primary group:
$$
       N_p^U(X)\in p X\,\mathcal O\langle X\rangle,\qquad N_p^U(0)=0.
                                                                       \tag{7}
$$
For the proof the only new section needed is the integral formal $F$ just obtained. Its reduced representative is $e_{\rm hol}(z)(F/e)(t(z))$. The proof of the scaled sigma estimate (3) in the linked note applies to it: the fixed algebraic frame $e$ gives $e_{\rm hol}(z)=(\sigma(z)/t(z))^d h_e(t(z))$ with $h_e$ an integral unit, and $F/e$ is integral. Both the formal group coordinate $t(z)$ and the corrected exponential are integral on the same scaled disk. Thus (3) and (4) there construct $N_p^F\in\mathcal O\langle X\rangle$ with the same $b$ and $r$; the zero constant of $F$ is required here. Comparing the two exact interpolations using (2) gives
$$
      N_p^U(X)=\frac{g^{rX}-1}{\lambda r}\,N_p^F(X).                 \tag{8}
$$
It holds first at all positive integers and then as a restricted series. Since $v_p(\log g)=1$, $(g^{rX}-1)/(pX)$ is a unit in that ring. This proves (7). In particular the previous lower bound for the actual derivatives becomes
$$
  v_p(u_{ar})\ \ge\
       v_p((ar)!)-a+2-v_p((a-1)!)+v_p(a),\qquad a\ge1 .             \tag{9}
$$
Furthermore $N_p^F(X)$ has constant reduction by its own interpolation, so $N_p^U(X)/(pX)$ has constant reduction. Applying the precision-two formula for $N_p^U(0)$ and $w_{2r}=u_{2r}/(2r)!-(b/p)u_r/r!$ yields
$$
            \frac{2u_r}{r!}-\frac{p}{b}\frac{u_{2r}}{(2r)!}
                           =0\pmod {p^2}.                             \tag{10}
$$
The terms of (10) together have an integral value with this normalization.

A nonzero $N_p^U(0)$ at any finite precision now suffices to prove finiteness of the usual primary group at that inert prime. It is the exact limit of the normalized fixed derivatives $u_{(p+1)p^h}$ in the preceding note. Equivalence (1) has the additional integral-section and orbit-mean conditions. Whether the fixed characteristic-zero sequence violates (7) at infinitely many inert primes remains open.
