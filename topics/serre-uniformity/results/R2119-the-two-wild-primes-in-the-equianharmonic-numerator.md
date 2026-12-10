# The two wild primes in the equianharmonic numerator

**Proved.** Let $J$ be the nonzero rational invariant of an actual non-CM input to [the common positive cubic fiber theorem](R2119-one-untwisted-zero-fiber-for-the-actual-positive-cubic-orbit.md), with $p$ sufficiently large. In particular $p\equiv2\bmod3$, and we use the exact equality $\Phi_p(P')=0$. At $q=2,3$ write $v(q)=1$. For either $q$ with $v(J)>36$, we define a comparison marking below. If the actual necklace is aligned with this marking, then
$$
                        v_q J\ll \log(2p).                         \tag{1}
$$
Alignment is automatic at these deep contacts if
$$
                J\notin\mathbf Q_2^{\times3}\quad(q=2),\qquad
             -16J\notin\mathbf Q_3^{\times3}\quad(q=3).            \tag{2}
$$
In particular this applies at both primes whenever $3\nmid v_q J$. The factor $-16$ should not be silently discarded at three.

## 1. A good family and an actual marked disk

Work over a finite tame extension containing the cube roots of unity and, at three, $\pi$ with $\pi^4=3$. The following elliptic curves with parameter $t$ have good reduction at the central point and on its open unit disk:
$$
\begin{array}{c|c|c|c}
 q & C_t & c_4(t) & \Delta(t)\\ \hline
 2 & y^2+y=x^3+tx & -48t & -27-64t^3\\
 3 & y^2=x^3+a x^2+x,\quad a=t-\pi^2
       & 16(t^2-2\pi^2t) &16(a^2-4).
\end{array}
$$
Here $\Delta_0=-27,-16$ respectively. Both centers have invariant zero. Put $s=q^4$, $t=s Z$, and choose the cube root of $\Delta(t)/\Delta_0$ which equals one at zero. This root and its inverse have integral series in $Z$ with constant term one, reducing to one. Indeed the input differs from one by an element of $q^4 Z\mathcal O[[Z]]$, and the binomial series with exponents $\pm1/3$ converges coefficientwise with this property (the loss in degree $i$ is at most $i+v_q(i!)$).

Set $L=s c_4'(0)$, so $v(L)=8$ at two and $9/2$ at three. Then
$$
     c_4(t)(\Delta(t)/\Delta_0)^{-1/3}=L\,G(Z),\qquad
        G(Z)\in Z\mathcal O[[Z]],\qquad G'(0)=1 .
$$
The inverse series is integral as well. Take $\alpha^3=J\Delta_0$. The point $Z_*=G^{-1}(\alpha/L)$ exists and has $v(Z_*)=v(J)/3-v(L)>1$. Its invariant is $J$. The three roots of the invariant are obtained on this disk by writing $z=L\,G(Z)/\sqrt[3]{\Delta_0}$, with any choice of the constant root.

After a finite extension of the constants, the $p$-torsion over $R=\mathcal O[[Z]]$ is constant: it is finite etale over this henselian local ring. At the center take the nonsplit torus centralizing the CM automorphism of order three on $C_0[p]$. Its unoriented necklace extends by these constant labels. **Alignment** means that the necklace so obtained at $Z_*$ is the original one transported along an isomorphism $E\simeq C_{sZ_*}$. The choice of isomorphism is immaterial since the ambiguity is central. One may take any of the compatible disks giving this alignment. As in [the coefficient-prime disk proof, §§2–3](R2119-the-coefficient-prime-disk-removes-the-last-two-torsion-in-the-fixed-cubic-fiber.md), the marked curve together with $z$ gives a map on $R[1/q]$ to the normalization $Y_p$. In case of alignment its two indicated points are $B_0,P'$. The resulting map to the abelian quotient extends over $R$ by the same regular-surface argument, after potential good reduction (the quotient is geometrically isogenous to a power of a CM elliptic curve).

## 2. Identifying projective inertia

Suppose (2) holds. One can choose an inertia element $\sigma$ fixing the tame field used in the formulas for $G$ and taking $\alpha$ to $\zeta\alpha$ for a primitive cube root $\zeta$. Indeed at two the unit cube map on $\mathbf Q_2$ is surjective, so the cubic extension after adjoining $\mu_3$ is totally ramified; here only the unramified extension by $\mu_3$ is needed in the formulas. At three, $J\Delta_0$ remains a noncube over $\mathbf Q_3(\mu_3)$ by coprimality of degrees. The cubic Kummer extension is ramified, since otherwise the nontrivial quadratic automorphism would act trivially on the unramified Galois group, whereas on this cubic group it acts by inversion. Adjoining $\pi$ and unramified constants preserves this ramification. We do not require $\sigma$ to fix $\sqrt[3]{\Delta_0}$ or the later extensions used for the map to the abelian scheme.

Write $t=sZ_*$ and $t'=\sigma t$. In the isomorphism $C_{t'}\to C_t$ given by descent of $E$, write $x=u^2 x'+r$ with $u$ a unit. Both models are good and isomorphisms extend over the valuation ring. Thus $u^4=c_4(t)/c_4(t')$ and $u^6=c_6(t)/c_6(t')$. As $\sigma$ fixes the residue field, the reduction of this map gives the action of $\sigma$ in the common special-fiber labels, up to a central sign. The claim is that it gives a nontrivial element of the **CM cubic subgroup of the central fiber** projectively.

At two, $G^{-1}(X)=X+O(X^2)$ integrally gives $t'/t\equiv\zeta$ in the residue field. Here $c_6=-216$ is constant. Completing the square gives $r=0$ and $y+1/2=u^3(y'+1/2)$ with $u^3=\pm1$; the reduction is the standard cubic action on $x$ up to the central involution, since $u^4$ reduces to $\zeta^{-1}$.

At three we have $v(t)>12-1/2$, and $v(t'/t-\zeta)\ge v(Z_*)>7$. Thus
$$
          v\left(c_4(t')/c_4(t)-\zeta\right)>1,\qquad
          v\left(c_6(t)/c_6(t')-1\right)>1
$$
by the table and $c_6=-64a^3+288a$, with central value $-96\pi^2$. Consequently $v(u^2-\zeta)>1$. Here $y=u^3y'$ and $3r=u^2(t'-\pi^2)-(t-\pi^2)$, so $v(r)=0$ because $v(1-\zeta)=1/2$.

The reduction is $(x',y')\mapsto (x'+\bar r,\pm y')$ on $y^2=x^3+x$. The translations here have $\bar r^3+\bar r=0$, forming a single subgroup of order three. This is exactly the reduction of the CM cubic subgroup at $t=0$: the same transformation formulas there admit $u^2=\zeta$, $u^3=1$, $r=(1-\zeta)\pi^2/3$ (translate the inflection abscissa $\pi^2/3$ to zero first).

In both cases the subgroup still has order three projectively on the $p$-torsion: its generator has minimal polynomial $X^2+X+1$ irreducible modulo $p$. This projective inertia element must belong to the actual Cartan, since the other coset of its normalizer consists of projective involutions. Its projective centralizer is just its nonsplit torus (its eigenvalue ratio has order three). Hence the actual necklace is precisely the transported one, as asserted.

## 3. Integrating with the wild collision of the branch values

Use the same $F$ of [the aligned product theorem, §2](R2119-a-polynomial-bound-for-the-aligned-equianharmonic-part-of-the-original-numerator.md), so $F(B_0)$ is a nonzero algebraic integer with all complex absolute values $\ll p^{C_0}$. On our disk $j/1728\in qR$ by the expansion of $G$. Hence $j-1728$ is $1728$ times a unit, even though not a unit itself. The monic polynomial there shows that $f_0^6/\Delta$ is integral over $R$. Since
$$
                 F^6=\frac{72^6}{(j-1728)^3}\frac{f_0^6}{\Delta}
$$
and $72^6/1728^3=27$, the same is true of $F$, so $F\in R$ by normality.

Divide the pullback $F\,dz$ by $L/\sqrt[3]{\Delta_0}$. We obtain $F\,G'(Z)\,dZ$, integral with constant coefficient $F(B_0)$. The primitive based at zero vanishes at $Z_*$, since it is given by the formal logarithm of the abelian map of §1 and both points have image zero. Indeed the coordinate functions near the identity have series in $Z$ vanishing at zero, with integral coefficients; the formal group logarithm after scalar extension converges on this open disk, as also follows by integrating its invariant differentials. After division of the primitive by $Z_*$ every term of positive index $i$ has valuation at least
$$
        i v(Z_*)-v_q(i+1)\ge v(Z_*)-1
$$
since $v_q(i+1)\le i$. It follows that $v(F(B_0))\ge v_qJ/3-v(L)-1$. The proof works at every embedding of the constants at $q$, since all the conjugated quotient equations hold at the original marking for all three roots. The norm argument of the aligned product theorem gives (1).

In particular, in the same zero fiber, if $J=A/B$ in lowest terms with $B>0$, then
$$
            \prod_{\substack{q\mid A\\3\nmid v_q(A)}} q^{v_q(A)}
                     \ \ll\ p^{C_1}.                              \tag{3}
$$
The exponent and implied constant are absolute. Indeed the aligned product theorem handles every prime other than two and three, and for the latter the shallow contacts cost at most $6^{36}$. We can include the $p$-part and all aligned contacts of arbitrary multiplicity in this same polynomial bound by increasing $C_1$.

## 4. Where the height must now occur

Write $|A|=A_0 U^3$, putting the entire prime powers at $p$, at the shallow wild contacts, and at every aligned prime into $A_0$. Every remaining exponent is divisible by three by (3) and the alignment criteria in its proof. Then
$$
     A_0\ll p^{C_2},\qquad
     \max(\log U,\log B)\gg p .
$$
Indeed [R1838, §1](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) with the single original prime gives $p\ll1+h(J)$ independently of the rotation field. When the field has class number one and $J$ is integral we have the stronger $\log U\gg p^2$ by [R2061, A (2)](R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md).

For each $q\mid U$, $q\nmid6p$, split in $\mathbf Q(\sqrt{-3})$, one necessarily has $4q\ge p^2$. In fact $3\mid v_qJ$ permits a good model over $\mathbf Q_q$ up to quadratic twist: in the short family of the coefficient-prime disk theorem §1 take $z$ there with $z^3=27J/(6912-4J)$, first adjusting the constant term of the model from $1$ to a unit $c$ so that the required $z^3$ is multiplied by $c^2$ and is a cube. Its reduction $y^2=x^3+\bar c$ is ordinary and the cubic automorphism is rational over the residue field. 
The Frobenius of trace $a_q$ centralizes this automorphism and lies projectively in the actual normalizer. If its projective order were greater than two, its centralizer would identify the two tori, contrary to misalignment. Thus either $p\mid a_q$ or the Frobenius is scalar on $p$-torsion. The first gives the bound since $0<|a_q|\le 2\sqrt q$. In the second case $p^2\mid a_q^2-4q$ (write the integral Tate matrix as a scalar plus $p$ times a matrix), giving the same bound. Here the ordinary assertion follows also by extracting the $x^{q-1}$ term of $(x^3+\bar c)^{(q-1)/2}$, nonzero for $q\equiv1\bmod 3$. This leaves the inert primes and the large split primes in the moving cube, as well as possible deep misaligned wild places.
