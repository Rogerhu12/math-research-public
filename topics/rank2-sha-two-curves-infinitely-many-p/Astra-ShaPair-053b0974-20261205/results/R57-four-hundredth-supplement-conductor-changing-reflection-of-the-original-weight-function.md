# R57.400. A conductor-changing reflection of the original weight function at every large inert prime

Write $N=p+1$ for a sufficiently large inert prime. Take $a=1,3,137,219$ and denote by
$$
  X_{ap}(s)=\frac{4\sqrt{ap}\,\pi^s}{\Omega^{2s+1}}
       L_K(\psi_{ap}^{\,2s+1},s+1)
$$
the **primitive** value in the common real period of R389. Here $s$ will be odd; in particular the finite character at two is the conjugate of the one in R391. Use
$$
  4\mid r,\quad 0\le r\le p-3,\qquad
  w=m+\tfrac12,\quad m\in\mathbf Z_{\ge0},\qquad
  s=Nw-r-1\ge0 .
$$
We prove a reflection from conductor prime to $p$ to conductor divisible by $p$. The functions $J_{r,a}$ are precisely R397 (1) in its original normalization. Then
$$
 v_p X_{ap}(s)=\tfrac12-pw+r+v_p\binom{w-1}{s}
                           +v_p J_{r,a}(-w).                            \tag{1}
$$
In particular no unknown power of $p$ depending on a toric test vector occurs. Zeros are allowed with infinite valuation. The formula includes the carries in the half-integral binomial.

In the sector $r=0$ take the same $(d,b)$ as in R398. The two denominators $X_{bp}(s)$ never vanish there, and
$$
 \begin{split}
 v_p\frac{X_{dp}(s)}{X_{bp}(s)}
    &=v_p\frac{\mathscr L_d(X(-w))}{\mathscr L_b(X(-w))}\\
    &\ge (2+c_d(p))(1+v_p(2m+1)),\qquad
        X(W)=\rho_1(\gamma)^{NW}-1 .                                 \tag{2}
 \end{split}
$$
The functions on the right are the original **unramified-curve** signed Rubin functions of R396. For example, if G1 fails then for **all** sufficiently large inert $p$, both $d$, and all $m$, the left side is at least $4(1+v_p(2m+1))$. This gives an entire second family of constraints, starting already at exponent $2s+1=p$ instead of $2p+3$, and with the study prime inside the primitive quadratic twist. At $2m+1=p^t$, for $t$ sufficiently large, the left side is exactly $2m_{d,p}(1+t)+2b_{d,p}$ with the *same* constants as R398 (1). In particular the change of conductors here preserves the extra-order test, even for a nonunit height.

## 1. The two markings on the correspondence

Use the marked curve, old torsion sections and two normalized horizontal periods of R389 §§4–5. We use $z=B(x)/A(x)$ for its centered period ratio; this is $U(x)$ in R389. Below $u$ instead denotes the Gross–Hopkins integral deformation parameter, with $S=-u^N/p$. These conventions separate the three local coordinates. For clarity, define $F_a^+=\sqrt a\, G_a$ with the mark $\bar\epsilon$ at two and the Jacobi symbol of the Gaussian norm at $a$. Define $F_{ap}^-$ with $\epsilon$ at two, the norm character at $ap$, and factor $\sqrt{ap}$, with denominator $4ap$ in the lattice sum. The primitive norm character at $p$ is $(N\alpha/p)$, because changing a rational square class by $-1$ is immaterial over the Gaussian field.


The calculation of R389 §4 gives
$$
 [z^\ell] A F_a^+= X_a(\ell)\quad(4\mid\ell),\qquad
 [z^s] A F_{ap}^-=(-1)^s X_{ap}(s).                                   \tag{3}
$$
Indeed in the second case $2s+1\equiv3\bmod4$, so the conjugate finite part in the regularized lattice sum is $\epsilon$ times the two norm characters. The computation with the four associates applies without any change to this matching character, and gives the sign from the geometric expansion. Both sides in the second formula are rational by the Galois argument of R391: at the dyadic part the multiplier of the conjugated character is still 1 (the reference with the minus sign is the difference of the same two rational square-root series); at the odd part the cyclotomic Gauss sign is canceled by $\sqrt{ap}$, over $K$. Reality then gives rationality.

For an order-$p$ subgroup $L$ at the canonical center mark its sign by $\xi(L)=(N\alpha/p)$ for any nonzero $\alpha$ in the corresponding line in $\mathbf F_{p^2}$. There are equally many of each sign and each sign is well-defined; this is the unique character of order two of $\mathbf F_{p^2}^\times/\mathbf F_p^\times$. Extend the labels along the separate branches of the correspondence locally at the source. With $\lambda_L$ the pullback multiplier on differentials, the actual identity on that neighborhood is
$$
 F_{ap}^-({\rm in})=
       \frac{\varepsilon_{a,p}}{\sqrt p}
            \sum_L \xi(L)\lambda_L F_a^+({\rm out}_L),                 \tag{4}
$$
with $\varepsilon_{a,p}$ a fixed unit common to the branches.


To verify (4), use CRT on the labels modulo $4ap$. Splitting a mark as an old mark plus a point of $E[p]$ scales the two finite labels by fixed rational units at their respective levels, contributing fixed units to the characters. Sum first over each line. Its missing origin can be inserted because $\sum_L\xi(L)=0$. The sum of the completed zeta at $Q+T$, $T\in L$, is $\lambda_L$ times the completed zeta at the image of $Q$; the two sides have the same poles, residues and antiholomorphic derivative on the complex elliptic curve, and their difference is odd. This algebraic torsion identity continues on the correspondence (R389 §4, R394 §2). The remaining normalization ratio is $\sqrt p/p$. On the special fiber all quotient maps are relative Frobenius in the common special framing. On old Gaussian labels this is $\alpha\mapsto\beta\bar\alpha$ for a single invertible old scalar $\beta$, since Frobenius intertwines $i$ with $-i$ and the marked module is free of rank one. Its permutation is the same on all lifts by finite étaleness. Thus the incoming $\epsilon$ becomes $\bar\epsilon$ and each old norm character changes only by a constant unit. This last conjugation is needed for (4).

## 2. The inverse change of variables

Use the unramified deformation frame of R287, R394, R397 on the output disk. In this frame
$$
  K A=D(S),\qquad z_{\rm out}=\kappa u/G(S),\qquad
  F_a^+/K=\sum_{e=0}^{N-1}u^e \widetilde Y_{e,a}(S).
$$
Here and below $\kappa$ is a unit, $G=D/E=(1-S/s_0)G_0$, and $D,E$ are in the substituted variable $S$. To justify the use of this frame with (3), the Legendre deformation and the normalized short equation of R287 identify by a prime-to-$p$ change of frame at all sufficiently large primes. Explicitly depress the cubic and scale the linear coefficient to $-1$ using the fourth root equal to 1 at the center. The constant term has nonzero linear coefficient (a unit for large primes). The first horizontal period, normalized at the center, changes by the differential scaling, canceled by the weight-one section. The two horizontal eigenlines agree at the center; the ratio of periods changes by a constant, a unit by the two tangent normalizations. Thus (3) and R397 can be used with exactly the same $D,E,u$ and a possibly changed unit $\kappa$.

More explicitly let $\widetilde J_{r,a}$ be the R397 reader with these marks instead of the R286 smoothed cosets. At nonnegative integers its values are obtained by multiplying $X_a(Nn+r)$ by the common geometric scaling $\kappa^r(-p\kappa^N)^n$ and dividing by $(-1/s_0)^n\binom{Nn+r}{n}$. R397 §3 gives $H^\natural_{1+\ell,a}=(b_{a,p}/4)\beta_1^\ell X_a(\ell)$ with $b_{a,p}$ a unit. All geometric changes here are by units at the study prime. Hence
$$
       |\widetilde J_{r,a}(W)|_p=|J_{r,a}(W)|_p
                          \qquad(W\in\mathbf Z_p).                       \tag{6}
$$
Indeed the equality holds at every nonnegative integer by those formulas. The left-hand reader exists and is continuous by the proof of R397: the bounds need only the integral old section; the cancellation uses the unsigned trace, zero here since multiplication by $p$ negates the dyadic weight and preserves the odd norm weight (R394 §2). Thus (6) follows by density. No geometric sequence of residue-field units is assumed to be analytic.

Write $z=z_{\rm in}$. As in R394 (6) the two horizontal pullbacks satisfy
$$
 \lambda_L A_{\rm in}=c_1 B_L,\qquad \lambda_L B_{\rm in}=c_2 A_L,
 \qquad z=\frac{c_2}{c_1\kappa}\frac{G}{u}=c\,G/u .
$$
Both constants are common to all branches by R286. One has $v_p c_1=0,\ v_p c_2=v_p c=1$. In fact the isogeny differential at the canonical source has valuation $1/N$: the $p-1$ nonzero kernel parameters each have valuation $1/(p^2-1)$ by the height-one unramified quadratic Lubin–Tate action, and their product gives the linear term up to a unit by preparation of the degree-$p$ special map. At this output $v_p B_L=1/N$ by $K B=\kappa u E$ and $u^N=-ps_0$, proving the assertion for $c_1$. The determinant has valuation 1 by the degree pairing on de Rham and the unit central frames.


## 3. Evaluation of the signed residue

Index the inverse branches above $S=s_0$ by $u_\zeta=\zeta(-pS)^{1/N}$, $\zeta\in\mu_N$. Up to one common sign, $\xi(L)=\zeta^{N/2}$. Indeed the action of inertia on the lines of the canonical lift is the regular action of $\mathbf F_{p^2}^\times/\mathbf F_p^\times$, by Lubin–Tate theory; on the above roots it is the regular tame action since the unit $s_0$ is unramified and the root has valuation $1/N$. The equivariant bijection of these two torsors therefore identifies their unique quadratic characters up to initial sign.

Put $x_*=S/G^N$. By (4) and the second pullback identity the left side of (3), before taking coefficients, is a scalar of valuation $1/2$ times
$z^{-1}\sum_L\xi(L) A_L F_a^+({\rm out}_L)$.
Compute its coefficient by residues at $z=0$, changing variables on each branch separately. We have $dz/z=-dx_*/(N x_*)$; this is a valid change of local coordinates since $G$ has a simple zero at $s_0$. In
$z^{-s-1}u_\zeta^e=c^{-s-1}G^{-s-1}u_\zeta^{s+1+e}$
the character sum kills every term except $e=r$, since $s+1+r=Nw\equiv N/2\bmod N$. The coefficient is therefore, up to a sign, a scalar of valuation $1/2-(s+1)+w$ times
$$
 \operatorname{Res}_{S=s_0} x_*^w G^r D \widetilde Y_{r,a}\,\frac{dx_*}{x_*}.
                                                                    \tag{7}
$$
Indeed the additional factors are $c^{-s-1}(-p)^w$ and the $N$ cancels; the square root used in $S^w$ is fixed locally and its choice has no effect on valuation.

Use $t=1-S/s_0$ and $L=D-NSD'+NSD E'/E$. The differential in (7) equals
$S^{w-1}G^{-Nw+r} L\widetilde Y_{r,a}\,dS$.
Writing $P_k(W)=[S^k]G_0^{NW+r} L\widetilde Y_{r,a}$, its residue is exactly
$$
 (-1)^{s+1}s_0^w\sum_{k\ge0}s_0^k
                         \binom{w-1+k}{s}P_k(-w).                        \tag{8}
$$
This is coefficient extraction at $t^s$ since $-Nw+r=-s-1$. The binomial at $k=0$ is nonzero. Dividing the $k$-th binomial by it gives
$$
 \frac{w(w+1)\cdots(w+k-1)}
      {(1-pw+r)(2-pw+r)\cdots(k-pw+r)} .
$$
Thus after the common factor is removed, (8) is exactly the series R397 (4) at $W=-w$. The potential poles removed in R397 are only at negative integers: here $w$ is half-integral. The raw sum indeed converges to the corrected sum. The residue estimates R397 §3 are exponential in $k$; at a pole $-l$ occurring in the $k$-th term the evaluation costs at most $\log_p(2l+2w)$, with $pl\le k+r$. This permits reordering all removed fractions and using their zero aggregate. Formula (1) follows from (6)–(8).

At $r=0$ the reference is a unit after the displayed common factors by R394. R396 (1) gives exactly the valuation of the quotient in (2); at $W=-w$ the parameter has valuation $1+v_p(2m+1)$. The order argument of R398 gives the inequality and eventual equality, because multiplying $p^t$ by $-1/2$ does not change the valuation of its first surviving Taylor monomial. There is no use of a conjectural identification of local conditions for the new high-weight twists. The missing infinite-prime statement is not implied by the reflection alone.
