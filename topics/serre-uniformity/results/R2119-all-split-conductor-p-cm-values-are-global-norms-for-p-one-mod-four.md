# All split conductor-p CM values are global norms for p one modulo four

**Proved.** Let $p>37$, $p\equiv1\pmod4$, and let $E/\mathbf Q$ be non-CM with actual nonsplit-Cartan-normalizer image at $p$. Let $K$ be the quadratic Cartan field. For every imaginary quadratic field $F$ of fundamental discriminant $D$ in which $p$ splits, put
$$
 \Delta=p^2D,\qquad h=h(\Delta),\qquad
 J=j(E)=A/B,\quad (A,B)=1,\quad B>0.
$$
Then
$$
              B^h H_\Delta(J)\in
 N_{\mathbf Q(\sqrt{D_KD})/\mathbf Q}
       \bigl(\mathbf Q(\sqrt{D_KD})^\times\bigr).                   \tag{1}
$$
The split quadratic algebra is included. The assertion covers $F=\mathbf Q(i)$ and $F=\mathbf Q(\sqrt{-3})$.

We use the established local conclusions for the actual exceptional representation. At $p$ its invariant is integral with potentially good supersingular reduction, and $K$ is unramified. Also $K$ is imaginary, by complex conjugation. The proof below treats all other places, including the collisions at $2$ and $3$.

Formula (1) is an equality of local evaluations at the given rational point. It does not claim that the corresponding Brauer class over the function field of the modular curve is zero.

## 1. CM fields, central values and the nilpotent criterion

Let $u=[\mathcal O_F^\times:\mathcal O_\Delta^\times]$, so $u=1,2,$ or $3$. The ring class degree is
$$
                       h=(p-1)h(D)/u,
$$
which is even. Thus $B^h$ is a rational square and it suffices to treat $H_\Delta(J)$.

For $F\ne\mathbf Q(i)$, $u$ is odd and the cyclic CM-isogeny identity is
$$
 \prod_{H_D(z)=0}\Phi_p(z,Y)=H_D(Y)^2H_\Delta(Y)^u.                 \tag{2}
$$
The two horizontal kernels at maximal order permute the maximal-order classes. Each conductor-$p$ vertex has one ascending kernel, and the unit ratio accounts for the exponent $u$.

At the Gaussian source the two $i$-stable kernels both return to $j=1728$, and all other kernels pair under $i$. Hence $\Phi_p(X,1728)$ is a rational square. Substituting $Y=1728$ in (2) gives
$$
                  H_\Delta(1728)\in\mathbf Q^{\times2}
                      \quad(F\ne\mathbf Q(i)).                   \tag{3}
$$
For $F=\mathbf Q(i)$ the exact substitute is
$$
                         H_{-4p^2}(1728)\in -p\mathbf Q^{\times2}. \tag{4}
$$
We prove (4) at the end of this section.

For any root $\xi$ of $H_\Delta$, the conductor multiple of an integral quadratic generator acts on the $p$-torsion as a nonzero nilpotent $n$, with $\bar n=-n$. Its action is faithful. Indeed an endomorphism killing all $p$-torsion factors through $[p]$, and division by $p$ would have to remain in the given endomorphism ring. In a basis with $n=e_{12}$, every Galois element fixing $\xi$ is triangular and its diagonal ratio is $\chi_F$. Thus its determinant is a square modulo $p$, since $-1$ is a square. The Weil pairing gives
$$
                          \mathbf Q(\sqrt p)\subset\mathbf Q(\xi).
                                                                    \tag{5}
$$
Further, whenever the projective representations of $E$ and this CM curve agree on a subgroup, $\chi_K=\chi_F$ on that subgroup. A line-preserving member of the nonsplit Cartan is scalar and centralizes $n$. A line-preserving outsider is a split projective involution and sends $n$ to $-n$.

We will also use that every $\sqrt{\xi-1728}$ belongs to the ring class field $\Omega_{2p}$ of $F$ of conductor $2p$. Schertz, *Weber's class invariants revisited*, 2002, Theorem 3 and its proof on printed p.339 give $\gamma_3(\tau)\in\Omega_{2p}$ and $\gamma_3^2=j-1728$. His Theorem 5(1), printed p.332, puts a level-$N$ modular function at conductor $p$ in the ray class field of modulus $pN$. In particular the level-two Legendre coordinates are unramified over $F$ away from $2p$. See the [original article](https://www.numdam.org/item/JTNB_2002__14_1_325_0.pdf).

Here is (4). Put $m=p-1=2h$. The Gaussian ring class group of conductor $2p$ is
$$
 (C_2\times C_{p-1})/
       \langle(1,(p-1)/2)\rangle\simeq C_{p-1}.
$$
This is the elementary residue-unit description of the ring class group. Its class field has generalized dihedral group over $\mathbf Q$. Schertz's even-discriminant formula shows that the $m$ signed Weber roots form its single reflection-fixed orbit. They occur in $h$ pairs $\{\gamma,-\gamma\}$ above the $h$ CM roots. The square of the product of one element from each pair is $H_{-4p^2}(1728)$, since $h$ is even. The Galois character of this product is the sign of the permutation of all $m$ signed roots. A generating rotation is odd. A reflection fixing a real Weber root fixes two vertices and interchanges $(m-2)/2$ pairs, also an odd number since $4\mid m$. Among the three quadratic subfields, $\mathbf Q(i)$ has characters $(+,-)$ on rotation and reflection, and $\mathbf Q(\sqrt p)$ has $(-,+)$ by (5) and reality. Their product $\mathbf Q(\sqrt{-p})$ is the unique one with $(-,-)$. This proves (4).

## 2. Odd-degree specialization and the ramified contact bound

Fix a prime $r\ne p$ and put $L=\mathbf Q_r(\xi)$, with $v(r)=1$. When two potentially good curves have the same geometric residual invariant, consider the finite set of isomorphisms of their good geometric special fibers modulo $\{\pm1\}$. It has a natural $G_L$-action. Construct it over a common Galois field of good reduction and use the uniquely extended descent isomorphisms. A fixed class identifies the projective prime-to-$r$ Tate representations.

For $r\ge5$ and residual invariant different from $1728$, this set has size one or three. Some orbit has odd size, so an odd-degree extension gives the identification. The preceding character criterion then implies
$$
                      (\chi_K\chi_F)|_{G_L}=1.                    \tag{6}
$$
A quadratic character trivial after an odd-degree extension was already trivial. The same argument applies at ordinary reduction in characteristic three.

In characteristic three at the supersingular invariant, the special-fiber group modulo sign is $S_3$, acting faithfully on the three nonzero two-torsion points. If
$$
                          (J-1728)/(\xi-1728)\in L^{\times2},
$$
the two binary signs agree. The six isomorphism classes then split into two Galois-stable sets of three, and (6) follows again. The binary sign is the square class of $j-1728$, since $j-1728=c_6^2/\Delta_E$.

For $r\ge5$ there is also a direct comparison in the $1728$ disk. If
$$
                         v(J-\xi)>v(\xi-1728)>0,                  \tag{7}
$$
put $t_z=z/(z-1728)$ and use $y^2=x^3-3t_zx-2t_z$. Here $t_J/t_\xi$ is a principal unit. Over a field with $u^4=t_\xi$, the same rescaling gives good models with identical reductions and semilinear descent. It identifies their projective representations and gives (6). Quadratic twists do not affect the assertion.

We need a contact-depth fact when $r\mid D$. In a marked deformation parameter $x$ centered at an unramified lift, a CM point for an order maximal and ramified at $r$ cannot have $v(x)>1/2$. Otherwise, after a finite extension, choose a quotient $S=\mathcal O/\pi^k$ with
$$
                       1/2<k/e\le\min(1,v(x)).
$$
The two deformations coincide over $S$, and $rS=0$, so the unramified lift is a constant curve over the residue field. Hom rigidity for abelian schemes over a nilpotent thickening makes every lifted endomorphism the constant lift of its special fiber. Its Lie multiplier is therefore a residue-field scalar. But a CM quadratic uniformizer has Lie multiplier of valuation $1/2$, nonzero and nilpotent in $S$. This is a contradiction.

For $r\ge5$ one can see the coordinate without a stack. Scale a good model with invariant reducing to $1728$ to $y^2=x^3-3x+b$. Then $v(j-1728)=2v(b)$, giving
$$
                 0<v(\xi-1728)\le1\qquad(r\ge5,\ r\mid D).       \tag{8}
$$
At $r=3$, all roots for ramified $F$ satisfy the stronger exact equality
$$
                                v_3(\xi-1728)=3.                  \tag{9}
$$
Indeed choose a Legendre parameter $\lambda$. CM reciprocity places it in an extension unramified over $F_3$, so its absolute ramification index is at most two. Its reduction is the unique supersingular parameter. The centers $-1,2,1/2$ are all unramified lifts reducing to that parameter. The Lie argument just given, applied to the good Legendre equations, makes all three positive distances at most $1/2$. The ramification bound makes each equal to $1/2$. Now use
$$
 j(\lambda)-1728
     =64\left(\frac{(\lambda+1)(\lambda-2)(2\lambda-1)}
                        {\lambda(1-\lambda)}\right)^2
$$
to obtain (9).

## 3. Primes r at least five, away from p

Write $T$ for the local quadratic algebra of $\chi_K\chi_F$. A factor
$$
                         N_{L/\mathbf Q_r}(J-\xi)
$$
is a $T$-norm whenever $T$ embeds in $L$. At a pole of $J$, the quotient of $B^hH_\Delta(J)$ by $A^h$ is a principal unit, so the value is a local square. We henceforth take $J$ integral.

Suppose first $r\mid D$. If $\bar J\ne1728$, every colliding factor is a $T$-norm by (6). The noncolliding product is a unit square. To see this, inertia of the ring class splitting field is generated by a reflection, since the conductor is prime to $r$. Nonfixed roots reduce in equal pairs. An inertia-fixed root must reduce to $1728$. Indeed inertia sends its nilpotent to its negative, requiring an even-order geometric automorphism modulo sign, unavailable at any other invariant in characteristic at least five. The number of fixed roots is even because $h$ is even. This proves the square assertion for the remaining product.

If $\bar J=1728$, write $a=v_r(J-1728)$. For $a\ge2$, (8) shows that $H_\Delta(J)/H_\Delta(1728)$ is a principal unit. For $a=1$, the binary sign is ramified. The order-four geometric automorphism $i$ gives projective inertia. It is split modulo $p$ and hence outside the nonsplit Cartan. Thus $K$ and $F$ are both ramified and $T$ is unramified or split. Only roots with $v(J-\xi)>1$ change the valuation from that of $H_\Delta(1728)$. Their fields contain $T$ by (7). If $T$ is nonsplit those fields have even residue degree, so every valuation change is even. Equation (3) completes this case.

Next let $r\nmid D$ and suppose $K$ is ramified. Projective inertia is then an outsider, forcing $\bar J=1728$. Its binary sign is ramified, so $a=v_r(J-1728)$ is odd.

For $r\equiv1\pmod4$, the Gaussian center is ordinary. If $F\ne\mathbf Q(i)$ no target collides with it, because ordinary reduction preserves the CM quadratic field. If $F=\mathbf Q(i)$, a descending conductor-$p$ quotient cannot return to the center either. Such a quotient would give a Gaussian endomorphism of norm $p$ after reduction, whose kernel must be one of the two horizontal $i$-eigenlines. Prime-to-$r$ specialization identifies those lines faithfully, contrary to descent. In either case the ratio to the central value is a principal unit. For the Gaussian case that central value is square locally. A Frobenius lift commutes linearly with $i$ when $r\equiv1\pmod4$. Within the normalizer, the projective linear centralizer of the split involution $i$ is $\{1,i\}$. Its determinants are squares, so $(r/p)=1$. By quadratic reciprocity $(-p/r)=1$, and (4) gives the assertion.

For $r\equiv3\pmod4$, a collision requires $F$ inert. A Frobenius lift $g$ sends $i$ linearly to $-i$, as is seen on its primitive fourth-root tangent multiplier. Both $g$ and $ig$ are traceless with the same determinant square class. Exactly one is in the Cartan. It is nonscalar and nonsplit, forcing $(r/p)=-1$. By (5) every local root field contains $U=\mathbf Q_{r^2}$. Conversely all roots and their Weber square roots belong to $U$. The ideal $(r)$ is principal and inert in $F$, and splits completely in its ring class extension of conductor $2p$. Thus roots occur in $U/\mathbf Q_r$ pairs, and every $v(\xi-1728)$ is even.

Compare with the odd value $a$. For a shallower root, $(J-\xi)/(1728-\xi)$ is a principal unit. For a deeper root, that ratio has square class $J-1728$ in $U$, since $-1$ and $\xi-1728$ are squares there. Taking the norm of either type of pair gives a rational local square. The ratio $H_\Delta(J)/H_\Delta(1728)$ is consequently square. The center is square by (3), or by (4) and $(-p/r)=1$. If there is no collision the principal-unit comparison already suffices.

Finally suppose $F$ and $K$ are unramified and $T$ is nonsplit. Only valuation parity matters. Away from $1728$, (6) handles collisions. At $1728$, the ordinary Gaussian case has no conductor-$p$ collision as just proved. A remaining collision requires $r\equiv3\pmod4$, $F$ inert and $K$ split. Actual projective inertia is trivial, since the only nontrivial geometric inertia would be a split $i$, impossible in the Cartan. A quadratic twist has good supersingular reduction. Its Frobenius has trace zero and nonzero discriminant $-4r$ modulo $p$. Membership in the Cartan forces $(r/p)=-1$. Every local root field then has even residue degree by (5), proving the required parity.

## 4. The prime three

Poles again give local squares. If $F$ is split and $E$ is supersingular, all maximal-order targets are ordinary. Since zero is the unique supersingular invariant in characteristic three,
$$
                         \Phi_p(0,Y)\equiv Y^{p+1}\pmod3.
$$
Here $F$ cannot be Gaussian, so (2), with $u$ odd, gives $H_\Delta(0)\equiv1\pmod3$. The value at $J$ is a local square. If $F$ is nonsplit and $E$ is ordinary, all roots reduce to zero and $H_\Delta(J)\equiv J^h\equiv1\pmod3$. If both are ordinary, $F$ is split, projective inertia is trivial, $T$ is unramified, and ordinary specialization handles every collision.

It remains that both are supersingular. If $F$ is ramified, use (9) and put $a=v_3(J-1728)$. For $a>3$ the ratio to the central value is a principal unit. For $a<3$ the quotient by $(J-1728)^h$ is a principal unit. For $a=3$, the binary sign is ramified. On supersingular geometric inertia, whose group modulo sign is $S_3$, the Cartan character equals the binary sign. Every involution lifts to an order-four automorphism and is split modulo $p$, whereas every element of order three has trivial quadratic character. Therefore $K$ is ramified and $T$ unramified. Only roots with $v(J-\xi)>3$ change the valuation from the central value. Their binary signs agree with that of $E$, giving (6) through the two stable sets of three isomorphisms. Even residue degree then gives even valuation change.

Suppose $F$ is inert and $K$ unramified. Only $K$ split needs consideration. If $(3/p)=-1$, (5) gives even residue degree for every factor. If $(3/p)=1$, then $p\equiv1\pmod{12}$. The projective Cartan order $p+1$ is coprime to three, and the geometric involutions are split. Inertia within the Cartan is consequently trivial. Twist to good supersingular reduction. Its trace over $\mathbf F_3$ is $0$ or $\pm3$. The discriminants $-12,-3$ are nonzero squares modulo $p$, contradicting nonscalar Frobenius in the nonsplit Cartan.

If $F$ is inert and $K$ ramified, the same inertia-sign comparison makes $a=v_3(J-1728)$ odd. Pick an involution in projective inertia and pass to its stabilizer under local Galois. The index is one or three, because projective inertia is $C_2$ or $S_3$. In the resulting odd-degree extension the inertia is generated by $i$, and the residue degree is odd. Frobenius sends $i$ linearly to $-i$. The argument with $g,ig$ proves $(3/p)=-1$. The inert principal ideal $(3)$ then gives all roots and their Weber square roots in $U=\mathbf Q_9$, and (5) puts $U$ in every root field. Even target depths and odd $a$ make the ratio to the center square, by the paired calculation in the previous section. The center is square by (3), or, in the Gaussian case, by (4) and $(-p/3)=1$.

The quadratic good-reduction twists used here are justified as follows. Potentially good inertia is finite of order dividing $24$. Reduction modulo $p>37$ does not collapse its projective action. Projectively trivial inertia is therefore scalar on the prime-to-residue-characteristic Tate module, of order at most two by the determinant. At an odd residue prime its possible nontrivial quadratic inertia character extends to the local field and is killed by a quadratic twist.

## 5. The remaining places

At $p$, the actual invariant is supersingular and the target invariants are ordinary. Thus the value is a $p$-adic unit. The character $\chi_K\chi_F$ is unramified there, so its Hilbert symbol is one.

At infinity the quadratic algebra of $\chi_K\chi_F$ is split, since both fields are imaginary. We have now proved triviality at every place except possibly two. The Hilbert product formula proves triviality there as well. The conic Hasse principle gives the global norm (1).

Together with the exact $p\equiv3\pmod4$ identities, this shows why these quadratic CM comparisons cannot by themselves remove an actual rational normalizer point. The nonzero function-field class, if any, needs a separate global divisor or Prym calculation.
