# The original transverse contact on every cyclic inert isogeny shell

Let $E=E_{506}$ or $E_{-506}$ over $K=\mathbf Q(\sqrt{-7})$. Write $\Phi$ for the [complete normalized signed function](2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md) on its own curve, $g=D\log\Phi$ for the derivative with respect to its invariant differential, and $r=2$ or $3$, respectively. At a fixed normal parameter through its CM point the mass $g(0)$ of the transported conductor marking has characteristic-zero order exactly $r$, proved in [the complete contact calculation](2026-12-07-the-two-fixed-contact-orders-and-the-original-transverse-units.md). In particular $g(0)=0$. The leading normal coefficient is algebraic and a unit away from finitely many primes.

At every sufficiently large good inert $p$, in a fixed unramified field containing the original tame level and its residue Frobenius conjugate, let $C_n$ be **any** cyclic subgroup of order $p^n$ of $E[p^n]$. Put
$$
 e_n=(p+1)p^{n-1},\qquad d_n=1+p+\cdots+p^{n-1},\qquad
 S(C_n)=\sum_{P\in C_n} g(P).
$$
Normalize $v(p)=1$. Then
$$
 v(S(C_n))=\frac{d_n+r}{e_n}.                                                \tag{1}
$$
The sum on generators of $C_n$ has this same valuation for $n\ge1$. At $n=1$ put $g(Y)=\sum b_i Y^i$ in the integral strict Lubin–Tate coordinate. It follows in particular that
$$
 b_{j(p-1)}\equiv0\bmod p\quad(1\le j\le r),\qquad b_{(r+1)(p-1)}\not\equiv0\bmod p .       \tag{2}
$$
These are cross-prime assertions about the entire original marked functions, with $r$ fixed independent of $p$ and $n$.

The global Selmer determinant selects specific tame angles. For an explicit comparison, let $\omega$ denote the fundamental Teichmüller character on the Lubin–Tate tower. The first nonzero term of the scalar $S(C_n)$ has tame angle $\omega^{(p-1)k_n}$, where
$$
 k_n\equiv
 \begin{cases}
   r+1 & n\ {\rm odd},\\
   -r & n\ {\rm even}
 \end{cases}\pmod{p+1}.                                                     \tag{3}
$$
As a logarithmic derivative this term comes from the raw unit angle $\omega^{1+(p-1)k_n}$. The two successive angles are exchanged by arithmetic Frobenius on the coefficient field. For $r=2,3$ and $p$ sufficiently large neither is $\omega$ or $\omega^p$, the two reciprocal local angles of the original elliptic Galois representation. In particular applying the [first wild determinant bound](2026-12-07-the-entire-first-wild-selmer-augmentation-bound-on-the-two-minus-seven-twists.md) directly to the first nonzero term of this trace would use a different tame character.

## The mass and the differential scale on the actual quotient

Fix a full auxiliary level prime to $p$ supporting all conductor points. It can be chosen once, outside a finite set of primes. Mark every point on $E/C_n$ by the image of the corresponding original one under the isogeny $\lambda_n:E\to E/C_n$. Distinct old points have distinct images. The multiplicities and the sum-to-zero divisor condition are preserved. Thus the norm of $\Phi$ under $\lambda_n$ has exactly this pushed-forward divisor. Its constant factor drops under logarithmic differentiation. If $\omega_n$ is a good integral differential on $E/C_n$ and $\lambda_n^*\omega_n=c_n\omega_E$, the exact identity is
$$
 S(C_n)=c_n\,(D_{\omega_n}\log\operatorname{Norm}_{\lambda_n}\Phi)(O).
                                                                            \tag{4}
$$
In fact $\lambda_n^*\operatorname{Norm}_{\lambda_n}\Phi(P)=\prod_{Q\in C_n}\Phi(P+Q)$. No choice of local normalization on the target curve converts the sum over $C_n$ to a single original $p$-point.

The quotient has good reduction over the local field defining $C_n$, since it is an isogenous quotient of an abelian scheme by the schematic closure of the finite subgroup (finite flat over the valuation ring). Its special-fiber isogeny is relative Frobenius iterated $n$ times followed by an isomorphism: an order-$p$ subgroup from any step on a supersingular elliptic special fiber is the kernel of relative Frobenius. The reduced prime-to-$p$ marking is consequently the corresponding Frobenius conjugate, including every original sign.

Recall the Hodge height theorem of Katz and Lubin, stated with its individual cases in [Buzzard, Theorem 3.3(v),(vi)](https://www.ma.imperial.ac.uk/~buzzard/maths/research/papers/wild6.pdf). A quotient of a too supersingular curve by any line has Hodge height $1/(p+1)$ and its canonical subgroup is the dual kernel. A subsequent quotient by a noncanonical line divides this height by $p$ and has dual kernel as its new canonical subgroup. Here the original model is unramified and supersingular, hence too supersingular. At each subsequent step the line is noncanonical: the inverse image of a dual kernel would contain the full $p$-torsion of the preceding curve, whereas the kernel of the two-step composition is cyclic. Thus
$$
 v(\mathrm{Ha}(E/C_n))=1/e_n .
$$
The equality concerns the nontruncated Hasse lift whenever this valuation is $<1$; any two lifts of the same Hasse invariant in a fixed integral differential differ by $p$.

The prime-to-$p$ level imposes no deformation equation at the marked special point. In the quartic chart of the original proof, fixing $b$ and varying $a$ is an étale chart for the one-dimensional deformation, since the displayed derivative of $j$ at $a_0$ is nonzero after fixed exclusions. Changing the good differential multiplies the mass by a unit. At the fixed unramified canonical lift of the Frobenius-conjugate marking, $a=a_0$ and any integral Hasse lift lies in $p\mathcal O$. Its derivative in the chart is a unit by the simplicity of the supersingular Hasse zero, also checked in the [normal-derivative calculation](2026-12-07-the-entire-high-quartic-coefficient-as-one-normal-derivative.md). Therefore the valuation of $a(E/C_n)-a_0$ is $1/e_n$. This uses the fact that for a parameter $u$ of positive valuation the unit-linear term of a power series with simple reduction has valuation $v(u)$ when $v(u)<1$; if $v(u)\ge1$ the whole series here has valuation at least one.

In the étale conductor chart the normalized mass is an integral power series away from fixed primes: the divisor with its étale sections and trivial sum in the relative elliptic group gives the same normalized function at every fiber, and the value of its logarithmic derivative at the section $O$ is regular. The fixed contact theorem and its Galois conjugates give its expansion $u^r\cdot(\mathrm{unit})$ at each of the fixed conjugate characteristic-zero markings. Only a fixed finite number of such conjugates occur, for all $p,n$. The pushforward uses exactly these sections after matching their reduction, by uniqueness of prime-to-$p$ étale lifting. Hence the last factor of (4) has valuation $r/e_n$.

For the remaining factor, in an integral coordinate at $O$ an isogeny of formal groups with connected special-fiber kernel of degree $p^n$ has a Weierstrass factorization: its first nonzero coefficient modulo the maximal ideal is a unit in degree $p^n$, and its roots in the maximal ideal are exactly the kernel points. Evaluating its first derivative at zero gives
$$
 v(c_n)=\sum_{Q\in C_n\setminus\{O\}}v(Y_Q)
       =\sum_{j=1}^n \frac{p^{j-1}(p-1)}{p^{2(j-1)}(p^2-1)}
       =\frac{d_n}{e_n}.
$$
Here a primitive Lubin–Tate point of level $j$ is a uniformizer of the full level field, with the valuation used in this formula. This proves (1). For $n\ge2$, the difference of (1) and its value for $pC_n$ is $(1-r(p-1))/e_n<0$. Subtracting the trace over $pC_n$ proves the primitive assertion; for $n=1$ use $g(O)=0$.

## The actual Teichmüller character

Choose a primitive generator $Q_n$ of $C_n$. The field of the line is the fixed field $F_n$ of $(\mathbf Z/p^n\mathbf Z)^\times$ in the full local division field $L_n$, since a unit of $\mathcal O/p^n$ stabilizes the cyclic line precisely when it acts by a rational unit on this generator. Thus $F_n$ is totally ramified of degree $e_n$ over the chosen unramified base. A uniformizer $\pi_n$ is the norm of $Y_{Q_n}$ from $L_n$ to $F_n$. For $t\in\mu_{p^2-1}$ one has $[t]Y=tY$ in the chosen coordinate and the local group is abelian, so
$$
 t(\pi_n)=t^{p^{n-1}(p-1)}\pi_n .
$$
The scalar $S(C_n)$ belongs to $F_n$. In its associated graded piece at exponent $d_n+r$ its coefficient is a nonzero residue-field element, fixed by tame inertia. Thus its character is $t^{p^{n-1}(p-1)(d_n+r)}$. Reducing $p$ to $-1$ modulo $p+1$ proves (3). In the local-unit module the derivative of composition by $[t]$ contributes the additional scalar $t$, which accounts for the stated raw angle. Conjugation sends $1+(p-1)k$ to $1+(p-1)(1-k)$ modulo $p^2-1$, as claimed.

Finally for $n=1$, put $\xi=Y_{Q_1}^{p-1}$, with $v(\xi)=1/(p+1)$. Summing over the rational Teichmüller scalars on $C_1$ gives the convergent exact expansion
$$
 S(C_1)=(p-1)\sum_{j\ge1}b_{j(p-1)}\xi^j .
$$
The coefficients belong to an unramified ring. The valuations $j/(p+1)$ for $1\le j\le r+1$ are distinct and less than one. Since all later terms have larger valuation, (1) gives (2). The theorem calculates the first nonzero term on every cyclic shell. It does not evaluate the higher terms in its projection to the two original Selmer angles.


## The actual low coefficient and its invariant derivatives

This calculation also applies directly to the coefficient $f_{p-1}$ whose third or fourth normal derivative is a unit. For a fixed $j\ge1$ set $m=j(p-1)$ and take $p>r+j$. Then
$$
 v\left(\sum_{P\in C_n}D^m g(P)\right)
          =\frac{(m+1)d_n+r+j}{e_n}\qquad(n\ge1).                         \tag{5}
$$
For $j=1$ the target mass before multiplying the isogeny differential is *exactly* $(p-1)!\, f_{p-1}$ in the compatible frame. The leading raw-unit angles in (5) are again precisely (3), including for $j=1$.

To see this, differentiate the full isogeny norm in (4) a further $m$ times before setting the variable to $O$. The differential factor is now $c_n^{m+1}$. In the integral deformation chart the invariant derivation satisfies $D^p=\mathrm{Ha}\,D$ on each characteristic-$p$ fiber: $D^p$ is invariant, and if $\eta(D)=1$ the Cartier pairing gives $(\mathcal C\eta(D))^p=\eta(D^p)-D^{p-1}(\eta(D))=\eta(D^p)$. This identifies the scalar with the Hasse invariant in the chosen frame. In particular $D^{j(p-1)}=\mathrm{Ha}^{j-1}D^{p-1}$ as operators for $j\ge1$. The relation holds also in the relative special fiber, either by the relative Cartier formula or fiberwise in the reduced parameter curve. By [the integral low-coefficient identity](2026-12-07-the-two-fixed-contact-orders-and-the-original-transverse-units.md), $D^{p-1}g(O)=(p-1)!f_{p-1}$ has normal order $r+1$ modulo $p$ in the chart. Hence $D^m g(O)$ has normal order exactly $r+j$ modulo $p$. All coefficients of the characteristic-zero germ are integral, since it was obtained by iterated invariant differentiation of the same integral function. On a parameter of valuation $1/e_n$, the lower coefficients divisible by $p$ cannot affect the unit term of valuation $(r+j)/e_n<1$. Equation (5) follows. For $n\ge2$, subtracting the preceding full trace again leaves this leading term because the valuation difference is $(1-r(p-1))/e_n<0$.

In passing from the scalar in (5) to a raw-unit character, the invariant derivative of order $m+1$ contributes $t^{m+1}$. Thus the exponent on raw units is
$$
 (m+1)+(p-1)p^{n-1}\big((m+1)d_n+r+j\big).
$$
For odd $n$, the factor in large parentheses reduces to $r+1-j\bmod p+1$; for even $n$, its product with $p^{n-1}$ reduces to $-r-j$. Adding the $j(p-1)$ in $m+1$ gives (3) in both cases. Consequently the angular separation persists when the normal unit is read using the original $f_{p-1}$ and all these invariant derivatives. The calculation concerns the leading trace over the full cyclic kernel; higher character components and wild weights on individual generators are separate evaluations.