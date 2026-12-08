# A fixed Euler primitive for the original Mellin derivative, its supersingular angular obstruction, and its full local radius

Let \(E:y^2=x^3+1\), \(z=\int dx/(2y)\) with tangent one, and \(d=360\). Work with either one of the two original sections
\[
 s_A(z)=-27s_{225}(2z)/64,\qquad s_B(z)=h_{-200}(\delta z).
\]
They have order six at the origin and algebraic Taylor coefficients in this frame. For the supersingular comparison take the actual corresponding rank-zero reference \(s_0\) from the pair \((225,5625)\) or \((-200,25)\), scaled to \(s_0(0)=1\). Put \(Z=(-1,0)\) and \(B(z)=S_Z(z)^{360}\), \(B(0)=1\). We use the fixed characteristic-zero germ
\[
 I_s(z)=\int_0^z s(v)\,\frac{dv}{v}
       =\sum_{m\ge1}\frac{s^{(m)}(0)}{m!\,m}z^m .                     \tag{1}
\]
Its integrand is regular at the origin. Both \(I_s\) and \(I_s/B\) have fixed algebraic Taylor coefficients. This is the same operation on the same section at every place. [Two physical axes](2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md), [equal-degree normalization](2026-12-08-both-rank-two-measures-at-the-same-primitive-label-and-the-exact-norm-of-their-elliptic-unit.md).

## The trivial angular component at an inert prime

Let \(p>7\) be a sufficiently large inert prime, \(e=p+1\), \(\varpi^e=p\), \(z=\varpi X\), and \(H=X^e\). All valuations have \(v(p)=1\). Define the projection
\[
 P_r f(X)=e^{-1}\sum_{u\in\mu_e}u^{-r} f(uX).
\]
Write \(\beta=p[z^e]\log B\), which is a unit. In the scaled disk write
\[
 E_s(X)=e^{-\beta H}s(\varpi X),\qquad E_B(X)=e^{-\beta H}B(\varpi X).
\]
The two exponential factors in these identities may initially be treated as formal series. The supersingular logarithm calculation shows \(E_B\) is an analytic unit on a closed disk of radius strictly larger than one. The function \(s/B\) is algebraic regular near \(O\), and \(t(\varpi X)\), in \(t=-x/y\), converges there after decreasing the radius slightly. Thus \(E_s\) is overconvergent on the unit \(X\)-disk. In particular \(P_0 E_s=A_s(H)\) is overconvergent in \(H\), belongs to \(\mathcal O\langle H\rangle\), and \(A_s(0)=0\). All choices are those of [the exact Newton conversion, (2)–(7)](2026-12-08-the-exact-newton-weights-of-the-supersingular-derivative-and-its-original-coefficient-subsequences.md).

Set
\[
 Y(H)=e\,e^{-\beta H}P_0(I_s(\varpi X)).
\]
Equation (1) and \(X\,d/dX=eH\,d/dH\) give
\[
 Y'(H)+\beta Y(H)=F(H),\qquad F=A_s(H)/H,\qquad Y(0)=0.             \tag{2}
\]
If \(F\) converges on a closed disk of radius \(R>1\), then
\(\|F^{(j)}\|_R\le |j!|R^{-j}\|F\|_R\). Consequently the series
\[
 Y_{\rm an}(H)=\sum_{j\ge0}(-1)^j\beta^{-j-1}F^{(j)}(H)
\]
converges there, solves (2) without the initial-value condition, and is the unique solution convergent on such a disk. Indeed every formal homogeneous solution is a constant times \(\exp(-\beta H)\), whose radius is precisely \(p^{-1/(p-1)}\). Writing \(a_j=[H^j]A_s\) gives
\[
 Y_{\rm an}(0)=\sum_{j\ge1}(-1)^{j-1}(j-1)!\beta^{-j}a_j
               =\mathscr D_s'(0).
\]
The final equality follows by differentiating the original convergent Newton transform \(\mathscr D_s(k)=\sum_j (k)_j \beta^{-j}a_j\) at \(k=0\), with \((k)_j\) the falling factorial. Hence
\[
      e\,e^{-\beta H}P_0 I_s(\varpi X)
       =Y_{\rm an}(H)-\mathscr D_s'(0)\exp(-\beta H).                 \tag{3}
\]
This identifies the original signed derivative test with an explicit extension property of (1). If \(\mathscr D_s'(0)=0\), the left side extends over a closed \(H\)-disk of radius greater than one. If it is nonzero, its \(H\)-radius is exactly \(p^{-1/(p-1)}\). One can equivalently use the integral angular reference: divide \(e P_0 I_s\) by \(P_0 s_0\); the resulting series is the left side of (3) divided by \(A_0(H)=e^{-\beta H}P_0s_0(\varpi X)\). This last factor is an overconvergent unit on a slightly larger disk because \(A_0\equiv1\bmod p\) and \(A_0(0)=1\). The signed control implication is that an infinite usual primary group forces the first case. The converse from this case alone is not needed. [All six-divisible weights and both actual local references](2026-12-08-the-same-scalar-five-theta-rows-in-all-angular-weights-divisible-by-six.md).

## A different angular component determines the radius of the fixed primitive

This part applies to any nonzero fixed section in the same line which vanishes at the origin. Denote its exact vanishing order by \(r\) and its leading coefficient in \(z\) by \(c_r\). Exclude the fixed primes dividing \(c_r\), and suppose \(p>r+1\). The two original sections have \(r=6\); their equal-leading difference has \(r=12\). In the \(r\)-component write
\[
 P_r E_s(X)=\varpi^r X^r A_r(H),\qquad
 A_r(H)=\sum_{j\ge0}a_{r,j}H^j,\qquad
 A_r\equiv c_r\bmod p.                                                \tag{4}
\]
For the last congruence write the algebraic part \(s/B=t^rF_*(t)\) with \(F_*\) integral and \(F_*(0)=c_r\). The supersingular exponential estimate
\(v([z^n]t(z))\ge -(n-1)/(p^2-1)\) gives \(t(\varpi X)/\varpi\equiv X\) modulo the maximal ideal on the closed unit disk. Also \(E_B\equiv1\) there. After division by \(\varpi^r\) the projected coefficients in (4) belong to the original unramified coefficient field: terms of degree \(r+ej\) acquire a factor \(\varpi^{ej}=p^j\), including the powers \(p^{-1}\) from the formally removed exponential. Reduction in the maximal ideal therefore gives the asserted congruence modulo \(p\) for those coefficients. The series \(A_r\) still converges on a disk of radius \(>1\).

Write \(e\,e^{-\beta H}P_r I_s(\varpi X)=\varpi^r X^rY_r(H)\), and put \(\alpha=r/e\). This time the equation is
\[
 H Y_r'+(\alpha+\beta H)Y_r=A_r.
\]
With \(\alpha^{\overline j}=\alpha(\alpha+1)\cdots(\alpha+j-1)\) and \(\alpha^{\overline0}=1\), its unique formal power-series solution has
\[
 [H^j]Y_r=
 \frac{(-\beta)^j}{\alpha^{\overline{j+1}}}
   \sum_{i=0}^j(-1)^i\beta^{-i}\alpha^{\overline i}a_{r,i}.          \tag{5}
\]
Every partial sum in (5) is a unit by (4). Since \(e\) is prime to \(p\), among the \(j+1\) integers \(r,r+e,\ldots,r+ej\) the number divisible by \(p^b\) differs from \((j+1)/p^b\) by at most one. There are \(O(\log j)\) possible \(b\), so \(v(\alpha^{\overline{j+1}})=(j+1)/(p-1)+O(\log j)\). In particular the exact radius of \(Y_r\) in \(H\) is \(p^{-1/(p-1)}\). This component persists regardless of the value of \(\mathscr D_s'(0)\).

It follows that the full, fixed germ \(I_s/B\), in the unscaled \(z\) variable, has exact convergence radius
\[
                       R_p=p^{-p/(p^2-1)}.                            \tag{6}
\]
For an upper bound, an extension to a larger disk would give an extension of \(e^{-\beta H}I_s=(I_s/B)E_B\) there, after restricting within the domain where \(E_B\) is an analytic unit. Finite angular projection preserves the disk, contradicting (5). For the lower bound, \(s=e^{\beta H}E_s\) converges on the open disk giving (6). Coefficientwise division by \(m\) in (1) preserves every strictly smaller convergence disk. The factor \(B^{-1}=e^{-\beta H}E_B^{-1}\) also converges there. The change between \(z\) and the integral curve parameter \(t\) and its inverse are analytic isometries on every closed disk strictly inside \(p^{-1/(p^2-1)}\), by the exponential estimate and formal inversion on smaller disks. This includes disks strictly larger than (6), so (6) holds in the intrinsic integral parameter as well. For a fixed finite number of successive Euler primitives, the same upper bound persists: on a larger candidate disk the operator \(z\,d/dz+zB'/B\) would take the final normalized primitive back to the normalized first primitive. Its coefficient is analytic there after shrinking because \(zB'/B=e\beta H+zE_B'/E_B\).

## The ordinary split ray and the adelic estimate

On the original ordinary split ray take the physical prime \(\pi\) and the common integral torus coordinate \(T\) with \(z(T)=\Omega_*\log(1+T)\), \(\Omega_*\) a unit. The bounded theta measure and the half-period rigidification give analytic continuations of \(s,B\) on \(|T|<1\). The function \(B\) has no zero in this disk. Indeed it has unit constant term and integral coefficients by the ordinary theta construction for this half-period frame. For either original row, \(s/B\) is a fixed rational function on \(E\) whose zeros and poles are supported on fixed old torsion, other than the allowed zero at \(O\). Thus \(s(T_*)\ne0\) at every nontrivial connected point \(T_*=\zeta_p-1\). The same conclusion applies for any fixed nonzero linear combination at all sufficiently large split primes: the finitely many geometric zeros of the corresponding fixed section cannot be nonzero \(p\)-torsion for infinitely many \(p\).

If \(I_s/B\) extended to a disk containing \(T_*\), then \(I_s\) would do so and its derivative would have zero residue at \(T_*\). But continuation of its defining differential from (1) gives
\[
                        dI_s=s(T)\,d\log(z(T)).
\]
The logarithm has a simple zero at \(T_*\), so the residue is \(s(T_*)\ne0\). This rules out even meromorphic continuation across that point. Conversely the integral in (1) converges on every closed disk strictly inside \(|T_*|=p^{-1/(p-1)}\) by the analytic inverse between \(z\) and \(T\) there, boundedness of \(s(T)\), and coefficientwise integration. Hence the raw fixed primitive has exact radius \(p^{-1/(p-1)}\) on this ordinary ray even when the original Mellin derivative vanishes. The ordinary centered group-ring primitives use projections depending on \(p\). [Ordinary bounded measures](2026-12-08-the-two-ordinary-theta-measures-and-the-bounded-height-cells-in-the-opposite-cm-ray.md), [mixed centered primitives with their Euler factors](2026-12-08-simultaneous-integrality-of-the-centered-primitive-on-products-of-the-original-split-cm-rays.md).

In particular the product of the intrinsic radii of this one fixed full germ already vanishes over the inert primes: the logarithm of its inverse contains \(\sum_{p\ {\rm inert}}p\log p/(p^2-1)=+\infty\). This is independent of the Selmer hypothesis, and the fixed finite list of Euler primitives cannot change it. It does not establish a bound for a different formal germ or for angular projections depending on \(p\). Formula (3) is a genuine place-by-place equivalence for the physical projection. A common projection or a different fixed geometric object is still required to convert the split and inert statements into a positive adelic radius for an algebraicity criterion.
