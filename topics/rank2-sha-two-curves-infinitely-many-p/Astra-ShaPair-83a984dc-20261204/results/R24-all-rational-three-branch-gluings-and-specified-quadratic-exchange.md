# R24 — All rational three-branch gluings and a specified quadratic exchange

**Proved intermediate result. The original infinite-prime usual Sha problem remains open.**

The first theorem covers every rational Möbius graph with exactly three common branch positions. The quadratic statement concerns the explicitly specified exchange on the four displayed normal forms; it is not a claim about all quadratic points or all translated exchange conditions.

## All rational three-branch gluings

Write \(a=137,b=219\), \(f(u)=u^3-u\). The original elliptic curves have coordinates \(u=x/a,Y=y/a\) and \(v=x/b,Z=y/b\), so \(Y^2=a f(u)\), \(Z^2=b f(v)\). Let \(B=\{\infty,-1,0,1\}\). For every rational Möbius graph matching exactly three branch positions, the smooth normalization of its inverse image in the two original elliptic curves has no rational point.

Rational two-torsion translation on either elliptic curve induces the Klein four group on \(B\), acting regularly because these four positions are the rational two-torsion. Move the unmatched source and target positions independently to infinity. The resulting transformation permutes \(-1,0,1\). The identity and sign also match infinity. The other four permutations are realized by
\[
 v=A\frac{u-c}{3cu+1},\qquad A,c\in\{1,-1\}.
\]
This follows by evaluation at the three finite positions; the four values at infinity are finite. Both translations lift to rational isomorphisms on the elliptic curves and on the normalizations. They move the marked points along with the graph. Their contributions to decomposable degree-zero symbols are torsion modulo the free Mordell–Weil groups by bilinearity.

Put \(s=-60006A=-2abA\). Direct expansion gives \(f(v)=-8A f(u)/(3cu+1)^3\). The model of the normalization and its maps on a dense open are
\[
 h^2=411c(st^2-1)(st^2-4)(st^2+2),\quad
 u=(s t^2-1)/(3c),\quad Y=h/9,\quad Z=2Y/(137t(3cu+1)).
\]
Indeed \(3cu+1=s t^2\) and \((-8A b/a)/s=4/137^2\). Conversely \(t=2Y/(137Z(3cu+1))\). The six roots of the sextic are distinct. Its smooth projective model is geometrically connected of genus two and both maps extend by properness. Points above \(t=\infty\) have leading-coefficient square class \(-146Ac\), never a rational square. A finite branch point would require \(st^2=1,4,-2\); these all give odd 137-adic valuation for \(t^2\).

At a hypothetical finite rational point write \(t=m/n_0\) in lowest terms. If \(v_3(t)\ge0\), then \(v_3(u)=-1\) and \(137 f(u)\) has odd valuation. Thus \(3\mid n_0\). Also \(137\mid n_0\), since otherwise \(u\) reduces modulo 137 to \(-1/(3c)\notin B\), and \(137 f(u)\) has valuation one. As \(v_3(t)\le-1\), the equation for \(u\) gives \(v_3(u)=2v_3(t)\le-2\). Hence \(3v\) is a 3-adic unit of residue \(A/c\). The square \((3Z)^2=73((3v)^3-9(3v))\) has the same nonzero residue. Thus \(A=c\).

Set \(n_0=411n\), so \((m,n)=1\) and \(3,137\nmid m\). Put
\[
 D_0=1233n^2,\quad X=146m^2+c411n^2,\quad
 B_0=(D_0-X)/2,\quad C_0=(D_0+X)/2 .
\]
Now \(u=-X/D_0\), \(137D_0=(411n)^2\), and
\[
 \left(\frac{Y D_0^2}{822 n}\right)^2=X B_0 C_0 .
\]
The right side is an integer, hence an integer square. Here \(C_0=73m^2+((3+c)/2)411n^2>0\); if \(X<0\) then \(B_0>0\), and if \(B_0<0\) then \(X>0\). No term is zero by the branch check, so all three factors are positive.

A prime dividing two factors divides all three since \(X+B_0=C_0\), hence divides \(D_0\). Outside \(2,3,73,137\) it would divide \(n\) and then \(m\). At 2, \(X\) is odd for odd \(n\), and for even \(n\) both \(B_0,C_0\) are odd. At 3 and 137, \(X\equiv146m^2\ne0\). If \(73\mid n\), all three factors have exact valuation one at 73, impossible for their square product; otherwise 73 does not divide \(D_0\). Thus the three factors are pairwise coprime positive squares, whereas \(X\equiv2m^2\equiv2\bmod3\). This excludes every rational point on all four normalizations. Rational torsion pairs on their singular images do not provide rational lifts.

## Quadratic exchange

Take \(\tau=\pm1,\ D=\tau30003,\ L=\mathbf Q(\sqrt D)\), with involution \(\nu\). The actual isomorphism from the second elliptic curve to the first is \(\phi(v,Z)=(\tau v,\sqrt D\,Z/219)\), satisfying \(\phi^\nu=-\phi\). A useful candidate for a marked trace is \(Q=\phi^{-1}(\nu P)\). Then \(\nu Q=-\phi^{-1}P\). For a point on a gluing curve this requires \(\nu u=\tau A(u-c)/(3cu+1)\). Applying \(\nu\) twice shows that the Möbius map is an involution or \(u\) is a fixed point of its square. In the latter noninvolutive case the map has order three and its square has the same fixed points. Those points satisfy \(u^2=-1/3\), and do not lie in either of the two fields \(L\). Thus this case is impossible. The nontrivial involutive cases have \(A=-\tau\). In those cases write \(w=\sqrt D\,t,\ H=h/2\), so
\[
 3cu+1=2w^2,\qquad H^2=411c(2w^2-1)(w^2-2)(w^2+1).
\]
The finite branch values require \(w^2=1/2,2,-1\), none of which has a square root in \(L\). At \(w=0\) and at infinity the required square class is \(822c\); neither \(822c\) nor \(822c/D\) is a rational square. Thus these points cause no omitted \(L\)-rational exchange solution. On the remaining open set \(wH\ne0\), the abscissa condition gives \(\nu w=\pm1/w\). The sextic is reciprocal, so \(\nu H=\pm H/w^3\); applying \(\nu^2\) gives \(\nu w=1/w\) if \(H\ne0\). For the following necessary descent condition one may replace \(w\) by \(-w\): this preserves \(u,H,P\), keeps \(\nu w=1/w\), and permits the sign \(\nu H=H/w^3\), because \((-w)^3=-w^3\). This sign choice is only used to produce a rational point on the descended curve; it need not preserve the original choice of the second elliptic point. Write \(w=(x+\sqrt D)/(x-\sqrt D)\), with \(x\in\mathbf P^1(\mathbf Q)\). Then \(y=H(x-\sqrt D)^3\) is rational and the descended equation is
\[
 y^2=-822c(x^2+D)(x^4-34Dx^2+D^2).
\]
This follows by factoring the numerator into \(x^2+6x\sqrt D+D,\ -x^2+6x\sqrt D-D,\ 2(x^2+D)\). The omitted point \(w=1\) corresponds to \(x=\infty\); the leading coefficient \(-822c\) has odd 2-adic valuation.

All four exchange curves have a local obstruction. For \(v_2(x)\ne0\), the two brackets on the right have even valuations, while the coefficient has valuation one. For a 2-adic unit \(x\), put \(z=x^2\) and \(Q_4=(z-D)^2-32Dz\). If \(D=30003\equiv3\bmod8\), both \(z+D\) and \(Q_4\) have valuation two and the whole product has valuation five. If \(D=-30003\equiv5\bmod8\), then \(z+D\) has valuation one and \(Q_4/16\equiv1-2Dz\equiv7\bmod8\). As \((z+D)/2\equiv7\) or \(3\bmod8\), the normalized right side divided by \(2^6\) lies in \(c\{5,1\}\bmod8\). This excludes \(c=-1\). For \(D=-30003,c=1\), if \(v_3(x)\le0\) the right side has odd valuation. For \(v_3(x)\ge1\) the right side has valuation four and its unit modulo 3 is \(-274(-10001)^3\equiv2\), also impossible. The special value \(x=0\) is included in the positive-valuation cases.

These tests exclude the signed exchange construction above. They do not address general quadratic points on the genus-two gluings.

## Scope and verification

The rational-point exclusion uses the exact displayed maps, prime valuations, and a coprime-square contradiction. The exchange exclusion uses the exact descended sextics and the places 2 and 3. The session lead independently rederived the maps, the square identity, both local obstructions, and the exceptional-point checks. No bounded point search is used. General quadratic traces and the distinct genus-three correspondence of session 371d49f5/R9 remain available; neither is excluded here. No assertion on either original usual Sha follows from these exclusions alone.
