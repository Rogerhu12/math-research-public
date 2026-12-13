# One fixed genus-two theta divisor detects an original rational logarithm over the prime residue field on every negative-trace marked class

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $H=K(\sqrt[3]{225})=K(A[2])$, and
$$
                C:\quad y^2=x^6+225,\qquad J=\operatorname{Jac}(C).
$$
Embed the smooth projective genus-two curve $C$ in $J$ via one fixed rational point at infinity. Fix one of the two specified rational original generators $P$ on $A$ (or any nontorsion rational point). For all sufficiently large $p$ split completely in $H$, use a mark over $\mathfrak p\mid p$ in $K$ and let $\pi=\psi_A(\mathfrak p)$ in the embedding $v_{\mathfrak p}(\pi)=1$. We write $a_p=p+1-\#A(\mathbf F_p)$.

There is a fixed $H$-morphism of abelian varieties $f:A^2\to J$ of degree four. Put $B_P=[\pi-1]P$. For each $z\in C(\mathbf F_p)$ let $T_z$ be the genuine prime-to-$p$ torsion lift of its image in $J(\mathbf F_p)$. Count $z$ if one single coordinate can correct $T_z$ onto $C$ modulo $p^2$, using
$$
              Z_z=T_z+f([c]B_P,0),\qquad c\in\mathcal O_K.              \tag{1}
$$
Representatives $|c|\ll\sqrt p$ suffice. Write $J_1(P,p)$ for this count. Then
$$
 \begin{array}{ll}
  P\ \text{has zero normalized logarithm modulo }p:
       & J_1(P,p)\le p,\\
  P\ \text{has nonzero normalized logarithm modulo }p:
       & J_1(P,p)\ge p-1-2a_p .
 \end{array}                                                            \tag{2}
$$
Allowing both axes with independent choices of $c$ in (1) makes the second bound an equality with $\#C(\mathbf F_p)=p+1-2a_p$ in place of the lower bound. These are degree-one tests at the prime residue field itself. If $a_p\le-1$, the two-axis version distinguishes the two cases by the threshold $p$; for the single-axis version $a_p\le-1$ also gives $p-1-2a_p>p$. Applying the test separately to the two basis points detects $e_p=0$ exactly on this set. All the points in (1) belong to one field of degree $O(p)$ over the fixed $H$, split completely at the marked place, and have canonical height $O_{A,P}(p^2)$ for a fixed symmetric polarization.

## Two quotient maps and Frobenius on the Jacobian

The involutions $(x,y)\mapsto(-x,y)$ and $(x,y)\mapsto(-x,-y)$ give the elliptic quotients via $(u,v)=(x^2,y)$ and $(u',v')=(1/x^2,y/x^3)$. Their equations are those of $A$ and $v'^2=1+225u'^3$. Over $H$ the second quotient is identified with $A$ by $(X,Y)=((\sqrt[3]{225})^2 u',15v')$. Sum the two pullbacks from the elliptic Jacobians to get $f$. The dual map under the standard polarizations is the product of the degree-two pushforwards. Each diagonal composition is $[2]$, and the off-diagonal compositions vanish. Indeed one involution acts trivially on its own quotient and by negation on the other quotient Jacobian, since their product is the hyperelliptic involution. The mixed composition is therefore its negative, hence zero. Thus $f^\vee f=[2]$ and $f$ is an isogeny of degree four with kernel in $A^2[2]$. The same identities hold on the good integral models away from the fixed exceptions.

Since $\pi\equiv1\bmod2\mathcal O_K$ at these split primes, the diagonal endomorphism $[\pi]$ preserves the kernel and descends to an endomorphism $\Phi$ on $J$. On the reduction it is arithmetic $p$-power Frobenius as a morphism: this holds on $A^2$ and follows for $J$ by the surjective $f$. On both tangent directions it acts by the same $\pi$ since $f$ is étale at $p$. The isogeny over the residue field gives
$$
      \#J(\mathbf F_p)=\#A(\mathbf F_p)^2,\qquad
      \#C(\mathbf F_p)=p+1-2a_p.                                       \tag{3}
$$
The first order in (3) is prime to $p$ by rational three-torsion on $A$ and Hasse. All lifts $T_z$ are therefore in $J[\Phi-1]$, where reduction gives a bijection onto $J(\mathbf F_p)$. This is a genuine global finite étale kernel at $p$. Its field splits at the mark, because residue Frobenius is the identity on its full reduction. Its degree over $H$ is $O(p)$: lifting a point of this kernel through $f$ gives a point in $A^2[2(\pi-1)]$, since $\ker f$ is killed by two, and the entire latter field over $H$ has degree at most $N(2(\pi-1))=4\#A(\mathbf F_p)$ by CM.

## Correcting the torsion lift at a rational reduction point

The [Frobenius normal obstruction](2026-12-13-the-exact-mass-of-every-linear-division-sheet-and-the-frobenius-obstruction-to-a-nonlinear-test-for-the-original-logarithms.md) applies on $J$ with the lift $\Phi$, since its construction uses a smooth divisor in an abelian surface with a Frobenius lift. The resulting section is nonzero and has zero divisor of degree $p(2g-2)=2p$. The [divided differential identity](2026-12-13-a-quadratic-residue-field-separates-eight-times-the-study-prime-from-quadratically-many-lifts-on-one-fixed-genus-five-curve.md) applies in the two invariant tangent directions transported by $f$. The action on each is the same $\pi$, so its connection derivative vanishes whenever the conormal slope of $C$ is in $\mathbf P^1(\mathbf F_p)$. This holds at every $z\in C(\mathbf F_p)$, as the entire frame and $C$ are defined over that residue field. Hence at most $p$ distinct rational points $z$ can have $T_z$ itself on $C\bmod p^2$: each is a zero of multiplicity at least two.

If the normalized logarithm of $P$ vanishes modulo $p$ then $B_P$ is zero in the first formal group modulo the second: its ordinary logarithm on the torsion-free formal part is $(\pi-1)$ times that of $P$ and $\pi-1$ is a unit. Therefore every correction (1) vanishes modulo $p^2$, proving the first line of (2). Otherwise the tangent digit of $B_P$ is a nonzero element of $\mathbf F_p$. At a rational $z$ for which the first tangent axis of $f$ is not tangent to $C$, it takes a unique $c\bmod\mathfrak p$ to cancel the local equation of $C$ divided by $p$ at $T_z$. There are at most two exceptional $z$ since the Gauss map of the embedded $C$ has degree two, the degree of its canonical bundle. With both axes at least one is transverse everywhere. Rounding in the ideal $\mathfrak p$ gives the asserted representatives. Since $\widehat h(B_P)=\#A(\mathbf F_p)\widehat h(P)$, the height after applying $[c]$ and the fixed $f$ has the required bound. Torsion addition does not change canonical height. This proves (2).

For any fixed compatible finite Frobenius condition on split primes of $K$ with $H$ split, and any fixed $0<c_0<2$, the extra restriction $a_p<-c_0\sqrt p$ still leaves positive density. For completeness, the unitary Hecke character $\psi_A/|\psi_A|$ is angularly equidistributed in each such class. Expand its nonzero Fourier powers against the characteristic function of the finite Frobenius set by finite-group characters. Brauer induction reduces each twisted Euler sum to finite-order Hecke characters over intermediate fields times the norm pullback of this angular character to a nonzero power. The latter infinity type remains nontrivial, and the prime ideal theorem for Hecke characters gives zero mean. The constant Fourier mode is Chebotarev. Rational residue degree greater than one can be discarded. Thus on each specified class the geometric gap in (2) is at least of order $\sqrt p$ at a positive density of primes. This does not prove that the original points make more than $p$ successful corrections there. The remaining question is a lower bound on the number of actual corrections on the specified nonidentity class, with no primitivity hypothesis.
