# Prescribed positive central zeros from opposite ternary directions of a rational cube

**Proved.** Let $E/\mathbf Q$ be non-CM at an exceptional prime $p>37$. Retain the full projective field $L$, its rotation group $T$ and the actual quadratic field $K$. Suppose $J=j(E)=t^3$ with $t\in\mathbf Q$. Define
$$
              M=\mathbf Q(\sqrt{-3}),\quad
              P=t^2+12t+144,\quad K_3=\mathbf Q(\sqrt{-3P}).
$$
Suppose $K,M,K_3$ are pairwise distinct. Write $L_3$ for the projective three-division field. Let $V$ be the plane of differences within the two pairs of three-isogeny directions defined below. Prescribe a split inducing character $\alpha$ of order $r>4$ at $p$ and a rotation character $\nu$ of order $m>8$. As before write $h(a)=a/2^{\omega(a)}$. If $h(r)h(m)>C$ with an absolute $C$, then for some non-CM trivial-character weight-two newform $f$ of exact level $p^2$ and the specified principal parameter,
$$
 \begin{aligned}
   U&=\operatorname{Ind}_K^{\mathbf Q}\nu,\\
   \operatorname{Hom}_{G_{\mathbf Q}}(U\otimes V,
                 A_f(LL_3)\otimes_{K_f,\iota}\mathbf C)&\ne0,\\
   W(f\otimes U\otimes V)&=+1,\qquad
        \operatorname{ord}_{s=1} L(f\otimes U\otimes V,s)\ge2 .
 \end{aligned}
$$
The point module is rationalized before taking the indicated coefficient embedding. The Artin factor is irreducible. Both integral and nonintegral cubes are included. In particular there is no condition on the sign field of $E[2]$.

## 1. The actual four directions

Use $y^2=x^3+a x+b$ and discriminant $\Delta$. The quartic of projective three-lines is $x^4+2ax^2+4bx-a^2/3$. As in [the fixed cubic calculation](R2119-a-fixed-cubic-decoration-forces-a-rankin-zero-at-every-rational-point-of-the-nonsplit-normalizer-curve.md), the pairing resolvent has the rational root
$$
                    z=2a/3-\sqrt[3]\Delta/3 ,
        \qquad \sqrt[3]\Delta=-48a/t .
$$
The other two roots are exchanged over $M$. Label the roots $x_i$ so $z=x_1x_2+x_3x_4$. The two blocks are rational as a partition. Since their sums are negatives of one another,
$$
      (x_1+x_2)^2=z-2a=\sqrt[3]\Delta\,(t-12)/36 .
$$
The square class is $P$, because $\Delta$ has the class of $J-1728=(t-12)P$. It is nonzero. Thus the character exchanging blocks is $\chi_P$, while the permutation sign on four lines is $\chi_M$ by the determinant square class. Their product cuts out $K_3$. The stabilizer of the partition is the dihedral group of order eight acting on a square with opposite vertices paired. Its quarter-turn is odd and exchanges the blocks, so the product character is the rotation quotient. The computation agrees with [the ternary rotation field calculation](R2119-a-fourth-power-radical-for-a-rational-cube-with-an-independent-actual-cartan-field.md).

Since $P>0$ and nonsquare by hypothesis, the two characters are independent. An element which is odd and exchanges blocks is a four-cycle. Together with an element outside the rotations it generates the full dihedral group. In the permutation space the plane with basis $e_1-e_2,e_3-e_4$ is therefore its faithful irreducible representation $V$, induced from either faithful quartic character $\lambda$ of the rotations over $K_3$. Both $K$ and $K_3$ are imaginary. The other quadratic subfields in $L_3$ are $M$ and the real field of $\sqrt P$. Hence $K$ is not contained in $L_3$.

## 2. The tensor and the geometry

Over $C_0=KK_3$ the character $\lambda$ still has order four, and the restriction of $\nu$ has order at least $m/2>4$. The conjugates of the product of their restrictions are obtained by independent inversions. They are all distinct: equality under a single inversion would force order at most two of one factor, and equality under simultaneous inversion would make the square of the first have order at most two. Consequently induction of the product from $C_0$ gives the irreducible tensor $U\otimes V$ by the tensor induction formula. This proves the needed independence without disjointness of the full projective fields.

Let $y_i$ be the four points on the full projective $p$-curve obtained from the quotients of $E$ by its three-lines, transporting the original marking. Use $Z=[y_1]-[y_2]$, the difference of opposite directions. Their equal pairing multiplier three gives componentwise degree zero. By [the integral relation bound, §3](R2119-a-uniform-integral-relation-bound-on-arbitrary-projective-markings-by-two-unramified-hecke-correspondences.md) with auxiliary primes five and seven, $A Z$ cannot be torsion for any nonzero integral deck polynomial $A$ of norm below $c p^3$ for an absolute $c>0$. Here the leading cyclic degree is $105$ and the original two directions have disjoint sets of extensions.

Use precisely the Borel-times-rotation selector $A$ of [the binary-neighbour theorem, §2](R2119-prescribed-split-parameters-and-excess-central-order-for-the-actual-binary-neighbours-of-every-original-point.md). Its norm is at most $p(p-1)(p+1)/(h(r)h(m))$, and the joint characters constitute one rational coefficient orbit. We obtain the specified principal type and rotation in the image of $Z$. The family of translates of the newform quotient maps evaluated on the plane of differences gives an equivariant map from the dual $p$-type tensored with $V$. On the prescribed rotation pair this is the irreducible tensor just proved. Hence (at a surviving Hecke embedding) it is nonzero on the whole tensor. The target has only projective level $p$, so the form has exact conductor $p^2$. Inertia order $r>4$ excludes CM by the conductor argument in [the individual binary-neighbour theorem](R2119-excess-analytic-order-at-every-prescribed-regular-principal-form-using-the-actual-binary-neighbours-of-a-pole.md).

## 3. Positive sign and vanishing

At each finite place the unitary parameter of $f$ is an inverse pair. The Artin tensor is self-dual of determinant one, so local duality gives sign one. The four copies at infinity also give sign one. On the real quadratic subfield $C_0^+$ the product of the two norm pullbacks is trivial by transfer in the two dihedral groups. Thus it is an anticyclotomic character for $C_0/C_0^+$. The non-CM base change of $f$ to $C_0^+$ is cuspidal. As in [the independent ternary theorem, §1](R2119-positive-central-zeros-at-every-large-principal-series-and-every-clean-independent-rotation.md), the nonzero occurrence gives a nonzero finite Selmer class by restriction and Kummer. J. Nekovář, *Level raising and anticyclotomic Selmer groups for Hilbert modular forms of weight two* (2012), Theorem A, supplies auxiliary coefficient primes satisfying its hypotheses and implies central vanishing. The sign proves the order assertion.
