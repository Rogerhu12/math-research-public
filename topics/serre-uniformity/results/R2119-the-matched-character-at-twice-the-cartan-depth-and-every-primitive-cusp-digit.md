# The matched character at twice the Cartan depth and every primitive cusp digit

**Theorem (proved).** Suppose a non-CM actual exceptional pair with $p>37$ has image modulo $p^n$ in a nonsplit Cartan normalizer, $n\ge1$. Write $K$ for the Cartan quadratic field, $m=p^n$, $L=m^2$, and $O$ for the integers of the unramified quadratic extension of $\mathbf Q_p$. Lift the Cartan identification integrally, with $\sigma$ denoting conjugation on $O$. Work in
$$
 G=\mathrm{GL}_2(\mathbf Z/L),\qquad
 H=(O/LO)^\times(1+m M_2(\mathbf Z/L)).
$$
Take a character $\lambda$ of $(O/LO)^\times/(\mathbf Z/L)^\times$ primitive at the last principal-unit step. It extends to
$$
                   \widetilde\lambda(x+y\sigma)=\lambda(x)
                   \qquad (x\in(O/LO)^\times,\ y\in mO/LO).
$$
The following assertions hold.

1. On $G_K$ the actual $L$-division marking gives the character $\psi=\widetilde\lambda\circ\rho_{E,L}$. It is inverted by the other coset and is trivial on rational idèles. At any true pole $q$ its inertia image has exact order
$$
                    p^{\max(0,\,2n-v_p(v_q(J)))} .
$$
Here $v_p$ is applied to the nonzero integer $v_q(J)$. The formula allows even higher actual Cartan depth.
2. The finite type $V=\operatorname{Ind}_H^G\widetilde\lambda$ is irreducible, contains the inducing line once, and has a one-dimensional split diagonal fixed space. Take either ordered coordinate basis for a cusp, its upper unipotent $U$ and its diagonal $D$. On $U$ each primitive additive character modulo $L$ occurs once and there are no others. The inducing line has support on precisely one unit progression $b\bmod m$ of these additive digits.
3. With $v_0\ne0$ fixed by $D$, write $e_r$ for additive projection onto digit $r\bmod L$ and $P_\lambda$ for the inducing-character projector. In the basis $e_s v_0$ indexed by units, $P_\lambda e_r v_0$ for $r\equiv b\bmod m$ has coefficient $1/m$ at $r$, and all its other nonzero coefficients are $1/m$ times roots of unity. The progression can be made to contain digit one by a simultaneous Galois conjugation of the inducing data, with additive digits measured relative to a fixed primitive $L$th root.
4. The compact induction to $\mathrm{GL}_2(\mathbf Q_p)$ from the preimage of $H$ times the center, extending the character trivially on the center, is the unramified-quadratic supercuspidal of conductor exponent $4n$ attached to this minimal character. Its principal congruence invariants modulo $L$ are exactly $V$. The type with $\lambda^{-1}$ is the same. The criterion for the type with another such $\lambda'$ to contain the specified $\widetilde\lambda$ is $\lambda'=\lambda^{\pm1}$.

## 1. Actual and finite characters

The algebra $M_2(\mathbf Z_p)=O\oplus O\sigma$ acts on $O$ in its integral basis; the decomposition follows by evaluating an endomorphism at $1$ and a trace-zero unit (two is invertible). In multiplying two elements of $H$ the extra term in the linear coefficient belongs to $m^2O$. This proves multiplicativity. The normalizer over the Cartan at level $m$ lifts into $H\rtimes\langle\sigma\rangle$, with conjugation acting on $\lambda$ by inversion since norms are rational. The square of an element of the other coset has trivial character, by writing it as $h\sigma$. The group transfer to $G_K$ therefore has trivial character on both cosets, proving the rational idèle assertion.

At a true pole the projective Tate description applies up to a scalar twist. The Cartan normalizer modulo $m$ contains no nontrivial upper unitriangular elements in any basis: an element of this form reduces to the identity modulo $p$ since the residual normalizer has order prime to $p$, hence is in the Cartan modulo $m$; a multiplication fixing a primitive vector fixes a unit of $O/mO$ and must be one. Thus $m\mid v_q(J)$, since $q\ne p$ and the Tate inertia parameter fills $v_q(J)\mathbf Z_p$. Frobenius on the preserved line also gives $q\equiv\pm1\bmod m$, with plus in the Cartan and minus outside it (outside elements have trace zero).

On $1+mM_2(\mathbf Z/L)$ the character has the form
$$
              \widetilde\lambda(1+mX)=\zeta_m^{\operatorname{tr}(A X)}
$$
with $A\in O/mO$ a trace-zero unit. Indeed the trace pairing on $O$ is perfect, the complementary plane is orthogonal to it, and primitivity gives a unit. In every integral basis both off-diagonal entries of $A$ are units: a zero modulo $p$ would give a rational eigenline, impossible for a nonzero trace-zero multiplication in the nonsplit residue field. The Tate inertia generator has upper entry $v_q(J)$ up to a $p$-adic unit. The displayed formula gives the exact asserted order, unaffected by the scalar twist.

## 2. The finite type

The subgroup $1+m M_2$ is abelian and normal in $G$. The stabilizer of its displayed character is precisely $H$, since the centralizer of $A$ modulo $m$ is the multiplication group (the basis $1,A$ generates the unramified algebra). The conjugate character spaces in the induced representation are distinct lines permuted transitively. This proves irreducibility and multiplicity one. If the character for $\lambda'$ has a conjugate restriction agreeing on $1+m M_2$, its trace-zero matrix is conjugate to $A$. A conjugator must normalize the corresponding multiplication algebra modulo $m$, so belongs to $H$ or $H\sigma$. The extension on the stabilizer line must itself agree, giving exactly the two indicated choices. Conjugation by $\sigma$ realizes inversion.

In the monomial basis indexed by $G/H$, every $U$-stabilizer equals $U(m)$, the subgroup with upper entry divisible by $m$, by the primitive-vector argument of §1 applied to the conjugate Cartan. Its action on the coordinate is a nontrivial primitive additive character modulo $m$ in the divided upper entry. Each $U$-orbit therefore contributes all $m$ digits of one primitive progression modulo $m$. The number of coordinates is
$$
               [G:H]=p^{2n-1}(p-1)=\varphi(L).
$$
As $D$ acts transitively on primitive additive characters, all occur with multiplicity one. On their lines the scalar subgroup acts trivially and $D$ modulo scalars acts simply transitively. The $D$-fixed space is one-dimensional with nonzero equal-norm projections on all digits in any invariant Hermitian norm.

## 3. The projector

The inducing line is the coordinate at $H$ and has additive support on just its own $U$-orbit's progression. In that orbit the original coordinate vector has equal squared projections $1/m$ on the additive lines after unit normalization, by ordinary Fourier inversion on the $m$ translates. Alternatively the diagonal matrices $\operatorname{diag}(1+ma,1)$ preserve this line up to its character and act transitively on the progression, permuting the $e_s v_0$ exactly. Therefore the coefficient ratios of an inducing vector on this basis are roots of unity. The orthogonal rank-one projector gives precisely the coefficients in part 3. The digit on $U(m)$ is the unit $\operatorname{tr}(A E_{12})$ relative to the chosen root. Raising the inducing character to an exponent inverse to this unit modulo $m$ changes that digit to one. Require the exponent prime to the tame order by the Chinese remainder theorem. This operation conjugates the inducing character, keeping the chosen measuring root in the definition of the additive projectors fixed. It makes no claim of fixing that root under the conjugating automorphism.

## 4. Passage to the local representation

For the local compact-induction construction see [Hu–Nelson–Saha, §2, in particular Proposition 2.9 and the explicit inducing character](https://arxiv.org/pdf/1709.10362). In the even quadratic-character conductor $2n$ construction the character on the units of the unramified quadratic field extends to the principal congruence group at $n$ by the trace pairing with its additive parameter. Here the trace-zero parameter is precisely $A$ in §1. On $1+mX$ the extension by the linear coefficient agrees by orthogonality of $O\sigma$, and the extensions agree on the torus. The parameter is regular nonsplit modulo $p$, hence minimal. In the Weil parameter the inducing character may require the unramified quadratic correction for trivial central character; it has the same unit restriction. The conductor is twice $2n$ by unramified induction, with two distinct inverse characters on inertia of wild order $p^{2n-1}$.

For the assertion on invariants, write the compact induction in functions on the group, equivariant on the left under the inducing subgroup. By the Cartan decomposition a coset outside the center times $\mathrm{GL}_2(\mathbf Z_p)$ has representative $k_1\operatorname{diag}(p^a,1)k_2$ with $a\ge1$. The conjugate of the principal kernel at $2n$ by this representative contains the conjugate by $k_1$ of the lower unitriangular subgroup of depth $2n-1$. It lies in the inducing subgroup and has nontrivial character by the unit off-diagonal test. Thus an invariant function vanishes there. On the remaining compact part its invariant space is exactly the finite induction above. This proves all assertions.
