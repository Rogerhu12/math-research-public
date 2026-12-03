# R27 — An actual quadratic transfer identity for the original mixed product

**Proved intermediate result.** We work on a smooth three-common-branch genus-two curve in [R24](R24-all-rational-three-branch-gluings-and-specified-quadratic-exchange.md), with \(a=137,b=219,s=-60006A\), \(G(t)=411c(st^2-1)(st^2-4)(st^2+2)\), and \(h^2=G(t)\). Write \(z(U,V)=([U]-[O])\times([V]-[O])\) on the original product; it is bilinear in the elliptic group laws in the integral Chow group.

**Construction.** Choose rational elliptic points \(P_0=(a u_0,a Y_0)\), \(Q_0=(b v_0,b Z_0)\) with nonzero finite ordinates. Put
\[
 u_*=\frac{-Ac-v_0}{3cv_0-A},\quad l=(3cu_0+1)/s,\quad k=(3cu_*+1)/s,\quad H_b=9a(3cu_*+1)Z_0/2,
\]
\[
 H(t)=\frac{H_b t(t^2-l)+9Y_0(k-t^2)}{k-l}.
\]
We assume \(3cv_0\ne A\), \(kl(k-l)\ne0\); these avoid the exceptional fibers in these affine coordinates. Then \(t^2=l,\ h=9Y_0\) is the fiber over \(P_0\) and \(t^2=k,\ h=H_b t\) the fiber over \(Q_0\). Hence
\[
 R(t)=(G(t)-H(t)^2)/((t^2-l)(t^2-k))
\]
is a polynomial of degree at most two by substitution. For the next statements assume it has degree two, nonzero discriminant and is coprime to both earlier factors and to \(G\). These are elementary verifiable conditions, including avoidance of a common tangent or branch; we do not assert them for every input. The quadratic has no rational root by the rational-point exclusion in R24. On putting \(K=\mathbf Q(\operatorname{disc}(R)^{1/2})\), either root yields \(\mathcal R=(t,H(t))\in C(K)\). The zeros of \(h-H(t)\) are the two displayed fibers and \(\mathcal R,\nu\mathcal R\). Both points at infinity are triple poles, since the degree-six coefficient of \(G-H^2\) is nonzero. The images of these two poles have first coordinate \(O\), and mutually opposite second coordinates; the latter have normalized abscissa \(A/(3c)\). For the first displayed fiber its two second projections are negatives by the map \(Z=2Y/(a t(3cu+1))\); for the second fiber the first projections are negatives since \(Y=H_b t/9\). Pushing the principal divisor to each elliptic curve therefore shows
\[
 \mathrm{Tr}(\pi_a\mathcal R)=-2P_0,\qquad
 \mathrm{Tr}(\pi_b\mathcal R)=-2Q_0.
\]
Write \(U=\pi_a\mathcal R,\ V=\pi_b\mathcal R,\ U'=U+P_0,\ V'=V+Q_0\); both primed points are anti-invariant under \(\nu\).

Over \(K\), the pushforward of \(\mathrm{div}(t-t(\mathcal R))\) is \([U,V]+[-U,-V]-[O,J]-[O,-J]\). Here \(x(J)=b A/(3c)\) is rational, so the unordered poles and the correcting function are defined over \(K\). Add the following curves and functions; as usual \(x_a,x_b\) are the respective Weierstrass abscissae.
   
| Curve | Function |
|---|---|
| \(E_a\times\{-V\}\) | \((x_a-x_a(U))^{-1}\) |
| \(\{U\}\times E_b\) | \(x_b-x_b(V)\) |
| \(\{O\}\times E_b\) | \((x_b-x_b(J))/(x_b-x_b(V))^2\) |

The sum of all four divisors is \(2([U,V]-[U,O]-[O,V]+[O,O])\) by the elliptic abscissa divisor formula. This proves \(2z(U,V)=0\) over \(K\). Transfer, bilinearity, and the projection formula kill the two cross terms with exactly one anti-invariant coefficient, giving the integral relation
\[
                  4 z(P_0,Q_0)=-2\mathrm{Tr}_{K/\mathbf Q}\,z(U',V').
\]
Bilinearity itself is realized on an elliptic axis by the function obtained from the line through two summands divided by the vertical line through their sum, using the tangent in case of equality. Thus the transfer identity comes from actual curves and functions. Its right side is an additional marked symbol, which this calculation does not annihilate.

**One original pair.** On the graph \(A=-1,c=1\), take
\[
 P_0=(469225/3136,\ 129224565/175616),\qquad
 Q_0=(5329/16,\ 293095/64).
\]
They are the translates by \((0,0)\) of \((-3136/25,77112/125)\) and \((-144,1980)\), respectively, by the chord-and-tangent law on their original curves. Thus the free source tensor is one of the original marked basis tensors, up to the choice of sign of the 219 basis. The interpolating polynomial in increasing-degree order has coefficients
\[
 -13582728/1390025,\quad 4426072563/397150,\quad
 4533688793547/5560100,\quad -31052609590464/198575 .
\]
The residual equation in primitive integer normalization is
\[
 9632485982283t^2+38174257044t+559558348=0.
\]
Its discriminant is \(520^2D,\ D=-74343483256865190\). This is negative, and its quadratic and the two fiber factors are disjoint: their roots occur in opposite pairs, whereas the displayed irreducible quadratic has a nonzero linear coefficient. The pole coefficient is nonzero by its quadratic degree, and its roots are outside the branch locus since the projections computed below have nonzero ordinates. Choose \(t=(-38174257044+520\sqrt D)/(2\cdot9632485982283)\). Applying the stated maps and then the usual group addition gives
\[
 U'=\left(\frac{3801613}{119145},\frac{-3014\sqrt D}{1091963925}\right),
 \qquad V'=\left(\frac{19810083}{3892070},\frac{301563\sqrt D}{166463833900}\right).
\]
These coordinates can be verified solely by substituting the chosen root, reducing modulo its quadratic, and using \(x(P+Q)=((y_Q-y_P)/(x_Q-x_P))^2-x_P-x_Q\). They also verify \(U+\nu U=-2P_0,\ V+\nu V=-2Q_0\) directly, since the primed points are anti-invariant. Both are nontorsion. Under quadratic twisting each gives a rational point with nonzero ordinate on a curve $E_n$. The rational torsion of any such curve is precisely its four two-torsion points: at a good prime $l\equiv3\pmod4$ the terms for $x$ and $-x$ cancel in the character sum, giving $\#E_n(\mathbf F_l)=l+1$. For any fixed odd prime $r$, Dirichlet's theorem supplies a good $l\equiv3\pmod4$, $l\equiv1\pmod r$, excluding rational $r$-torsion by injectivity of reduction on prime-to-$l$ torsion. A good $l\equiv3\pmod8$ bounds the two-primary torsion order by four. These statements also apply after removing square factors from $n$. Neither the actual marked transfer identity nor this non-torsion assertion evaluates the ordinary compact cup or bounds the original usual Sha.

## Exact verification

The independent [BigInt verifier](../scripts/verify-r27-quadratic-transfer.js) uses only rational arithmetic and the two-dimensional algebra $\mathbf Q[\sqrt D]$. It verifies the interpolation, exact polynomial division, discriminant, both original projections and both group additions; it separately verifies the original torsion translates and the two trace identities. Its 20 assertions pass. In particular the scalar relating $R$ to the displayed primitive quadratic is $263421476393688/39432030625$, and the fiber squares are $l=13411/188178816$ and $k=32/2670267$. The function-divisor proof above, rather than the calculation alone, proves the integral Chow identity for the stated general construction.

This result leaves the transferred anti-invariant mixed symbol in place. It proves neither its annihilation nor finiteness of an original usual primary Tate–Shafarevich group.
