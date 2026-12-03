# R9 — A fixed pure-angular genus-three correspondence for the original cross cycle

**已证明的中间结论；原通常 $\Sha$ 的无穷素数目标尚未完成。**

The two original curves and the rational points below are unchanged. This construction supplies an actual marked correspondence, not a rational equivalence killing the cross cycle.

Let $E_d:y^2=x^3-d^2x$. Take the non-torsion rational points
\[
 P=(-3136/25,77112/125)\in E_{137},\qquad Q=(-144,1980)\in E_{219}.
\]
For completeness, both original curves have group orders 8 and 12 at the good primes 7 and 11: pairing $x$ and $-x$ makes the quadratic-character sum zero at either prime. Prime-to-residue-characteristic torsion injects under good reduction, so their rational torsion has order dividing 4; the four rational 2-torsion points exhaust it. The displayed points have nonzero $y$ and are therefore nontorsion.

Put $A=x(P), B=x(Q), r=137/A=-3425/3136,\ s=219/B=-73/48$.
The four numbers $r,-r,s,-s$ are distinct and $AB=(672/5)^2$.
The smooth projective normalization $H$ with function field
\[
 u^2=A^3 t(t^2-r^2),\qquad v^2=B^3 t(t^2-s^2)
\]
has degree four over $\mathbf P^1_t$ and genus three. Each quadratic cover is branched at four points, and the two sets overlap in exactly $0,\infty$. At all six branch values the inertia order is two. Riemann–Hurwitz gives $2g-2=4(-2)+6\cdot2=4$.

The maps to the original factors are $p(t,u,v)=(At,u)$ and $q(t,u,v)=(Bt,v)$. Quotienting by $(u,v)\mapsto(-u,-v)$ gives a degree-two map $\rho:H\to C$, where
\[
 C:\quad w^2=(t^2-r^2)(t^2-s^2),\qquad
 w=\frac{uv}{(672/5)^3 t}.
\]
Give this smooth genus-one curve the origin $B_0=(r,0)$. The actual rational point above the chosen pair maps to
$R=(1,25245/50176)\in C(\mathbf Q)$.
If $z(P,Q)=([P]-[O])\boxtimes([Q]-[O])$ and $e=\pi_1(E_{137})\boxtimes\pi_1(E_{219})$, the genuine correspondence $\mathcal Z=(\rho,p,q)_*[H]$ satisfies
\[
 e(p,q)_* \rho^*\big([R]-[B_0]\big)=2z(P,Q)
 \quad\text{in } \mathrm{CH}_0(E_{137}\times E_{219})_\mathbf Q .
\]
Indeed the two points above $R$ give $(P,Q)$ and $(-P,-Q)$, whose projected products agree by bilinearity of the external product of degree-zero elliptic divisors. At $B_0$ the first projection is $(137,0)$, of order two, so the remaining projected term vanishes with rational coefficients. The displayed identity expresses the individual cross product as the image of the rational divisor on $C$. Its vanishing remains open.

The threefold cycle $\Gamma=(\pi_1(C)\boxtimes e)\mathcal Z$ is homologically trivial since $h^1\otimes h^1\otimes h^1$ contributes only to degree three. The $\pi_1(C)$ projection acts identically on $[R]-[B_0]$ before applying the correspondence. Over $\mathbf Q(i)$ the automorphism $(t,u,v)\mapsto(-t,iu,iv)$ induces $[i]$ on both original curves and $(t,w)\mapsto(-t,w)$ on $C$. The latter acts by $-1$ on $h^1(C)$ since it negates $dt/w$. A possible translation from the choice of origin acts trivially on $h^1$ after applying the $h^1$ projectors. Accordingly $\Gamma$ lies wholly in $h^1(C)$ times the joint $-1$-eigensummand of $[i]\otimes[i]$. The projector $(1-[i]\otimes[i])/2$ descends to $\mathbf Q$. The other mixed summand vanishes in the rational Chow motive. This uses actual automorphisms of the sources and targets of the three maps. In this case the translation is by the branch point $(-r,0)$, of order two for origin $B_0$, so even the chosen degree-one base class is preserved rationally.

For homological Tate modules $V_i=T_p(E_i)\otimes\mathbf Q_p$, the étale Abel–Jacobi coefficient of $\Gamma$ is the angular summand of the tri-$h^1$ piece
\[
 H^3(C\times E_{137}\times E_{219})(2)_{111}
 =V_C\otimes V_{137}\otimes V_{219}(-1)
 =\operatorname{Hom}(V_C,V_{137}\otimes V_{219}).
\]
The [Frobenius-shadow supplement](R9-supplement-two-nonzero-etale-realizations-of-the-fixed-cross-correspondence.md) proves that this same class is nonzero modulo $p$ and with rational coefficients for $p=7,11$. Its compatibility with the original marked compact primitive, and its implication for either original usual Selmer group, remain unproved.

For checking arithmetic on $C$, write $X=9408t,\ W=9408^2w,\ a=10275,\ b=14308$. Then $W^2=(X^2-a^2)(X^2-b^2)$. The functions $U=2(W+X^2)-a^2-b^2,\ V=2XU$ give the Weierstrass model
\[
 V^2=U\big(U+4033^2\big)\big(U+24583^2\big).
\]
The point representing $[R]-[B_0]$ in this model is the difference of the two images, taking account of the change of origin.

In particular that difference is the actual non-torsion point
\[
 D=(28652396071/6561,-124457581357109000/531441).
\]
At 19 its reduction $(9,6)$ has order 12 on a group of order 24. At 11 the good group has order 8 (both counts follow from the displayed cubic). A rational torsion lift would have order divisible by three, contradicting injectivity of prime-to-11 torsion at 11. Thus a principal divisor for a multiple of $[R]-[B_0]$ on this third elliptic curve cannot alone settle the original cross cycle.

## Verification and scope

The companion [exact script](verify_R9_original_angular_shadow.py) checks the two original curve equations, the actual quotient point and change of origin, the two small auxiliary group counts, and both specialized graph shadows. It uses rational arithmetic and finite polynomial arithmetic only. The assertions in the proof are equalities and finite counts, not floating point tests. The source is kept with parameters; no generated table file is needed.

The rational point $D$ being nontorsion and the correspondence being nontorsion do not imply that $\Gamma_*D$ is nonzero or zero. In particular the displayed transfer identity does not provide a marked nullhomotopy of the original cross cycle. No conclusion about infinitely many coefficient primes is asserted.
