# Individual two-descent classes at negative-square poles, in the cubic field and on the matched CM curve

Let \(u,v\) be distinct coprime positive integers prime to \(6\); put \(S=u^2-v^2,D=u^2+v^2,U=u+v,V=u-v\). In the original exceptional setting \(J=-432S^2/(uv)^2,\ w=v_2 S\ge5\), and \(t=U/V\) is not a rational cube. Write \(z^3=t,\ F=\mathbf Q(z)\) and \(C:y^2=x^3-3S^2x+2DS^2\). Its points \(P_+=(S,2vS)\) and \(P_-=(-S,2uS)\) have full two-descent classes
\[
         \xi_+=z^2+z+1,\qquad \xi_-=z^2-z+1
                       \quad\text{in }F^\times/F^{\times2}.                 \tag{1}
\]
Indeed the abscissa of a two-point is \(e=-S(z+z^{-1})\), and \(S/z=V^2z^2\). The odd-degree polynomial descent \(P\mapsto x(P)-e\) has kernel \(2C(\mathbf Q)\), also after any extension using the full étale cubic algebra. The global sign of the square root is irrelevant. See [Schaefer, *2-Descent on the Jacobians of Hyperelliptic Curves*](https://www.sciencedirect.com/science/article/pii/S0022314X8571044X).

The [sum-of-points calculation, §§5–7](2026-12-07-the-symplectic-type-and-the-matched-two-division-field-at-negative-square-poles.md) proves that \(\xi_+\xi_-\ne1\) **for all the stated parameters**. It also identifies its quadratic extension with the block-interchange extension in the first escaping dyadic \(S_4\), whose relative discriminant has norm \(\operatorname{sf}(uv)^2\). Here \(\operatorname{sf}\) denotes positive square-free part. We use that result for the sum, and distinguish what each of the two individual points supplies.

## Detecting the individual classes

Any of the following certifies \(\xi_+\ne1\). Interchange \(u,v\) for the assertion about \(\xi_-\).

* A prime occurring in \(v\) to odd exponent.
* A prime \(q\mid v\) with \((3/q)=-1\).
* A prime \(q\mid u\) congruent to \(7\) or \(13\bmod24\).
* A prime \(q\mid D\) congruent to \(5\bmod8\). This same prime certifies **both** individual classes.

The first assertion follows directly from the odd valuations computed below. For the second, at \(q\mid v\) the equation is minimal multiplicative with double root \(S\bmod q\), and the tangent cone has splitting character \((3/q)\). Its geometric component group is cyclic of order \(2v_q(v)\), with Frobenius acting as \(-1\) in the nonsplit case. The rational component group has order two; since \(P_+\) specializes to the node, its nonzero component cannot be twice another rational component.

For the third assertion write \(T=u/v\). If \(P_+\) has a half over \(\mathbf Q_q\), the tangent at that half meets \(-P_+\); its finite slope \(m\), with \(k=m/v\), satisfies
\[
         (k^2-3(T^2-1))^2=16k(T^2-1).
\]
Put \(s=(k^2-3(T^2-1))/(4k)\), permissible since \(k=0\) would give \(S=0\). Then \(k=3s^2+4s\) and \(T^2=(s+1)^2(3s^2-2s+1)\). As \(q\ge5\) and \(q\mid T\), the leading term forces \(s\in\mathbf Z_q\). If \(s\equiv-1\bmod q\), the square \( (T/(s+1))^2\) has residue \(6\); the rational value \(s=-1\) gives \(T=0\) and is excluded. Otherwise \(3s^2-2s+1\) vanishes modulo \(q\), forcing \(-8\) to be a square. Both alternatives fail in the two stated congruence classes. This argument also detects a class at certain split multiplicative poles.

Finally for \(q\mid D,\ q\equiv5\bmod8\), \(t^2\equiv-1\bmod q\); \(-t\) is a simple root of \(X^3-t\) modulo \(q\). Use this one degree-one place of \(F\). The two residues of (1) are \(z\) and \(-z\), both nonsquares since \(z\) has order four and \(q\equiv5\bmod8\). Whenever both classes are individually detected, they are independent: their product was proved nontrivial over \(F\). This last step does not assert that the two local characters at a single witness are independent.

## Relative discriminants and ordinary class groups

For every \(q\mid v\), the place with \(z\equiv1\) has \(\xi_+\) a unit. On the remaining places, of total residue degree two, \(v_{\mathfrak q}(\xi_+)=v_q(v)\), by \((z-1)\xi_+=2v/V\). The cubic algebra is unramified at \(q\) and \(\xi_-\) is a unit throughout. For \(q\mid u\) interchange the roles and use \(z=-1\). At places over \(S\), including all places above three, \(z\) or \(z^{-1}\) is in the maximal ideal; after dividing by a square each \(\xi_\pm\) is congruent to one and hence is a local square at odd characteristic. At all other odd places the classes are units. At infinity both quadratics in (1) are positive.

At two the change \(z\mapsto z^{-1}\) preserves each square class. Take \(v_2(z)=(w-2)/3>0\) with \(v_2(2)=1\) on every completion. When \(w\ge8\), the individual units lie in \(1+4\mathcal O\). Such a square root yields at most an unramified quadratic extension, by the étale equation \(Y^2+Y=(\xi_\pm-1)/4\). Thus, for each nontrivial individual class at \(w\ge8\),
\[
 N\mathfrak d_{F(\sqrt{\xi_+})/F}=\operatorname{sf}(v)^2,\qquad
 N\mathfrak d_{F(\sqrt{\xi_-})/F}=\operatorname{sf}(u)^2.                 \tag{2}
\]
In particular if both coordinates are squares and both individual classes are detected, then the ordinary class group of \(F\) has two independent quadratic characters. For example a single \(5\bmod8\) prime of \(D\) suffices. The field here is the cubic field of a nonzero two-point, not the separate cubic resolvent of the three-division partition. Formula (2) is an arithmetic property of the parameters when its stated hypotheses hold; by itself it is not a new exceptional-prime exclusion.

## Transfer to the actual CM two-Selmer group

Suppose an original full-depth comparison \(C[p^h]\simeq A[p^h]\) is attained on \(A:y^2=x^3+b^2\), \(b>0\) cube-free, as in the [marked comparison](2026-12-07-a-rational-point-of-order-three-on-the-full-depth-eisenstein-comparison.md). In this section assume its actual two-division field equals that of \(C\). Then \([b]=[t]^{\pm1}\) in rational cube classes. Identify the étale cubic algebra of \(A\) with \(F\) using its real root and hence identify their norm-square cohomology groups. For every \(w\ge6\), if \(v\) is a square then \(\xi_+\in\operatorname{Sel}_2(A/\mathbf Q)\); if \(u\) is a square then \(\xi_-\in\operatorname{Sel}_2(A/\mathbf Q)\). At every \(w\ge5\) both coordinates square suffice for their nontrivial product to belong to \(\operatorname{Sel}_2(A/\mathbf Q)\).

At odd primes dividing \(6b\) each indicated class is already a local square: the odd divisors of \(b\) divide \(3S\). At every other odd prime \(A\) has good reduction and the Kummer image for 2 is the unramified subgroup. The above valuations are even under the claimed square-coordinate assumptions. Here one may use the split injection \(A[2]\to\operatorname{Res}_{F/\mathbf Q}\mu_2\) and the same split norm at each local place. Every real condition is trivial by positivity. It remains to check the true dyadic Kummer image; the residue characteristic is two.

For \(w>5\), \(\xi_+\xi_-\in1+z^2\mathcal O\) at normalized positive \(z\), and \(v_2(z^2)>2\). The product is a local square. For \(w\ge9\) each individual class is a square for the same reason. For \(w=5,8\), \(3\mid w-2\); rational dyadic units are cubes, so the matched \(b\) is a dyadic cube and \(F\otimes\mathbf Q_2=\mathbf Q_2\times\mathbf Q_4\), where \(\mathbf Q_4\) denotes the unramified quadratic completion. On the identified curve \(A_1:y^2=x^3+1\), the genuine point \(x=4,\ y=\sqrt{65}\) gives \(5\) and \(4+\zeta_3\). The latter is a square times \(1+4\zeta_3^2\) and generates the unramified quadratic extension of \(\mathbf Q_4\), since \(\mathrm{Tr}_{\mathbf F_4/\mathbf F_2}(\bar\zeta_3^2)=1\). The former gives the unramified quadratic extension of \(\mathbf Q_2\). These are the sole possible simultaneous nontrivial unramified components of a norm-square class: norm of the unramified unit class of \(\mathbf Q_4\) is the nontrivial unramified unit class of \(\mathbf Q_2\), as can also be checked on these representatives. The product at \(w=5\) and the individual classes at \(w=8\) lie in this image.

For \(w=6,7\) let \(\pi^3=2\) and \(L=\mathbf Q_2(\pi)=F\otimes\mathbf Q_2\). The normalized positive \(z\) is \(\pi^{w-2}a\) for \(a\in\mathbf Z_2^\times\). Write \(U_i=1+\pi^i\mathcal O_L\). At \(w=7\) each \(\xi_\pm\) is in \(U_5\) with nonzero image in \(U_5/U_6\). At \(w=6\), dividing each by \((1+\pi^2)^2=1+\pi^4+\pi^5\) gives the same assertion. Their norms are squares. There is at most one nontrivial norm-square square class of this form: \(U_7\) consists of squares, \(U_5/U_6\) has order two, and the sole nontrivial class from \(U_6\) is the unramified unit class of \(5=1+\pi^6\), whose norm \(5^3\) is not a square. The nonzero grade-five elements cannot be squares, since a unit congruent to \(1\) modulo \(\pi\) with initial increment of valuation \(1\) or \(2\) has square of initial increment valuation \(2\) or \(4\), and an increment of valuation at least \(3\) squares into \(U_6\).

Here the matching condition gives \(v_2 b\equiv\pm(w-2)\bmod3\), and the original marked local comparison gives \(v_2b+1\equiv\pm(w+2)\bmod3\). Their intersection forces \(v_2b=1\) at \(w=6\) and \(v_2b=2\) at \(w=7\). At \(w=6\) use the dyadically isomorphic \(y^2=x^3+4\) and its point \(x=5,\ y=\sqrt{129}\); its square class \(5+\pi^2\) divided by \((1+\pi+\pi^2)^2=5+\pi^2+\pi^5+\pi^7\) has nonzero grade five. At \(w=7\) the corresponding point on \(y^2=x^3+16\) has \(x=1,\ y=\sqrt{17}\); its class \(1+\pi^4\) divided by \((1+\pi^2)^2\) again has nonzero grade five. These true points supply the required norm-square class in both completions. This completes the local transfer rather than inferring it merely from isomorphic two-torsion.

Consequently, when \(u,v\) are squares, \(w\ge6\), and the tests above detect both points, every matched comparison has \(\dim_{\mathbf F_2}\operatorname{Sel}_2(A/\mathbf Q)\ge2\). If this Selmer dimension is at most one for a genuine candidate \(A\) with the marked local data, that candidate cannot have matched two-division; for an attained comparison the [fourth-power bound](2026-12-07-a-fourth-power-positive-contact-bound-from-the-two-actual-two-division-fields.md) then applies. In analytic rank zero or one, the matching condition and the two independent classes force \(4\mid\#\Sha(A/\mathbf Q)[2^\infty]\): finiteness and equality of algebraic and analytic rank in these two cases, trivial \(A[2](\mathbf Q)\), and the alternating Cassels pairing give the assertion. Selmer dimension alone does not produce points on the comparison curve.