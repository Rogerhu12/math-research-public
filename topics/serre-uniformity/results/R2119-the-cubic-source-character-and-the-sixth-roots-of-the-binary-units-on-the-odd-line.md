# The cubic source character and the sixth roots of the binary units on the odd line

Use the hypotheses of [the two nonresidue tests](R2119-two-prescribed-cubic-nonresidues-on-the-direct-part-of-the-odd-unit-line.md), including sufficiently large $p$, $3\parallel p+1$, and an integral actual B2 point with $J=6912c^3(1-c^3)$, $c$ odd. Put
$$
 D=1-c^3,\quad t=\sqrt[3]D\ \text{real},\quad
 M=\mathbf Q(\omega),\quad F=\mathbf Q(t),\quad K=FM,\quad
 u_i=c+\omega^i t,\quad
 \gamma=\frac{c-\omega}{1-\omega c}.
$$
Here $\omega$ is a primitive cube root of unity, and $K$ in this note denotes the **binary splitting field**, not the rotation field $M$ at $p$. The field $F$ and its unit $u_0$ are those of [the actual cubic unit class](R2119-the-actual-cubic-unit-class-and-the-exact-two-part-of-the-reduction-order-at-its-detecting-primes.md).

**Theorem.** One has $6\mid h(F)$ for the ordinary class number. There is a cyclic cubic quotient of $\operatorname{Cl}(F)$ in which every prime above either $2$ or $p$ is nontrivial if $c\not\equiv1\bmod9$, and all of them are trivial otherwise. In particular if $c\not\equiv1\bmod9$, the unique dyadic prime has order exactly three in the ordinary class group.

Use the following table to choose an exponent $j$ modulo three. For $c\equiv1\bmod3$ put $d=v_3(c-1)$ and $w=D/3^{d+1}$, a rational three-adic unit. The indicated residues are in $\mathbf F_3$.

| Condition | $j$ | $f$ |
|---|---:|---:|
| $3\mid c$ | $c/3$ | $3$ |
| $d=1$ | $0$ | $6$ |
| $d=2$, $w$ a cube in $\mathbf Q_3$ | $w$ | $0$ |
| $d=2$, $w$ not a cube in $\mathbf Q_3$ | $0$ | $2$ |
| $d=3$ | $-w$ | $0$ |
| $d\ge4$ | $0$ | $0$ |

Define
$$
    N=K\big(\sqrt[3]{2^j u_0},\sqrt[3]\gamma\big),\qquad
    L=N\big(\sqrt{u_0},\sqrt{u_1}\big).
$$
The fields do not depend on the integer lift of $j$. They are normal over $\mathbf Q$ and
$$
   \operatorname{Gal}(N/M)\simeq\mathrm{UT}_3(\mathbf F_3),\qquad
   \operatorname{Gal}(L/K)\simeq(\mathbf Z/6)^2.                    \tag{1}
$$
The conductor of $L/K$ is precisely $\prod_{\mathfrak l\mid3}\mathfrak l^f$. Every prime of $K$ over $2$ or $p$ splits completely in $L/K$. Thus even after removing the classes of those primes the indicated ray class group has the quotient in (1), an ordinary class quotient when $f=0$. In these ordinary cases $36\mid h(K)$, and one of the two independent cubic directions does not come from any abelian extension of $M$. The splitting at two in (1) concerns the displayed field $L$, which need not contain the cubic quotient of $\operatorname{Cl}(F)$ after base change.

There are further splitting tests for $q\mid D$, $q\nmid6p$. At a prime $\mathfrak q$ of $K$ over $q$ the exact test for complete splitting in $L$ is that $2^j c$ be a cube in the residue field at $\mathfrak q$. In particular, for the opposite product of [the forced ternary orientation](R2119-the-forced-ternary-orientation-on-the-odd-pure-cubic-unit-line.md), every opposite prime on $c-1$ splits completely over $K$. An opposite prime on $c^2+c+1$ splits completely over $K$ exactly when $q\equiv1\bmod9$.

## 1. The ordinary cubic quotient of the real-root field

The forced orientation gives $v_2 D\equiv1\bmod3$ and $v_2D\ge7$, hence $K/M$ and $F/\mathbf Q$ are cubic. The two nonresidue tests give $3\mid c$ or $c\equiv1\bmod3$, and a rational cubic character $\varphi$ whose restriction to $G_M$ is the Kummer character of $\gamma$. It vanishes on Frobenius at two and $p$. Its components outside three are exactly at
$$
                 \mathcal C=\{q\ne3:3\nmid v_q(c^2+c+1)\}.
$$
This set is nonempty by [the split-support bound](R2119-a-quadratic-lower-bound-up-to-logarithms-on-the-split-part-of-the-odd-cubic-unit-line.md). Each such $q$ splits in $M$, and $3\nmid v_q D$. By §2 of the nonresidue tests the three-adic component of $\varphi$ is nontrivial exactly when $c\not\equiv1\bmod9$. Indeed the exponent of $\omega$ in the local Kummer class is $1$ if $3\mid c$, and $-(c-1)/3$ otherwise, with the remaining factor unramified.

Remove that Dirichlet component at three and call the resulting nontrivial character $\varphi_0$. Over $F$ it remains nontrivial since $F$ is not Galois. It is unramified there. At $q\in\mathcal C$ the extension $F/\mathbf Q$ is totally ramified and contains $\mu_3$ locally, since $q=1\bmod3$. The tame inertia of order three of the rational character is killed over that local field by ramification index three. More explicitly, the local cyclic extension defining the character is obtained by adjoining a cube root, and after base change its radicand valuation is divisible by three. The remaining unit gives at most an unramified extension. At other places unramifiedness is preserved by base change, and the real place splits by odd degree.

When the removed component is nontrivial it has conductor nine and takes nonzero additive values on both $2$ and $p$, since neither is $\pm1\bmod9$. Thus $\varphi_0$ is nonzero on Frobenius at both primes exactly in that case. Restriction to $F$ multiplies each Frobenius value by the residue degree. At two this is one. At $p$ it is either one or two, since $p\equiv2\bmod3$ and the cubic defining $F$ has a linear factor locally if $3\mid v_pD$, and is totally ramified otherwise. This proves the asserted values. The cube of the dyadic prime is principal. The independent quadratic quotient of $\operatorname{Cl}(F)$ comes from $F(\sqrt{u_0})$ by the actual cubic unit class theorem, proving the assertion about six.

## 2. An identity in the binary splitting field

Write $\sigma t=\omega t$ with $\sigma\in\operatorname{Gal}(K/M)$. We have $u_0u_1u_2=1$. Put $\beta=1+u_1+u_0u_1$. Expansion using $t^3=1-c^3$ gives
$$
   \beta^3 u_2/u_1=3(1-\omega)(c-\omega)(c-\omega^2)^2
                         =\gamma\big((1-\omega)(c-\omega^2)\big)^3 .
$$
Thus in additive cube classes in $K$,
$$
                   [u_i]=[u_0]+i[\gamma] .                        \tag{2}
$$
The class of $\gamma$ is nonzero there. At a prime pair in $M$ over any $q\in\mathcal C$, the two valuations of $\gamma$ are opposite and nonzero modulo three, whereas those of $D$ are equal. Thus $[\gamma]$ is not in the line $[D]$ killed by $K/M$. Applying $\sigma-1$ in (2) now shows that $[2^j u_0]$ and $[\gamma]$ are independent. The plane they span is stable also under complex conjugation, since it fixes $u_0$ and inverts $\gamma$.

It follows that $N/\mathbf Q$ is normal, $N/K$ elementary abelian of degree nine, and conjugation by a lift of $\sigma$ is a nontrivial unipotent action on $\operatorname{Gal}(N/K)$ by Kummer duality. Every such lift $s$ has order three. Indeed for $b^3=2^j u_0$, the product $b\,s(b)\,s^2(b)$ has cube $2^{3j}$ and hence belongs to $M$. Applying $s$ gives $s^3(b)=b$, and $s^3$ also fixes the cube root of $\gamma\in M$. This gives the semidirect product by the order-three unipotent matrix, proving the first isomorphism in (1). In particular the whole cubic plane cannot be obtained by base change from an abelian extension of $M$.

For the quadratic part, $u_0$ is nonsquare in $F$ and is positive at the real embedding by the actual cubic unit class theorem. Thus it remains nonsquare in $K$, since $F(\sqrt{u_0})$ has a real embedding and $K$ has none. Its three conjugate classes sum to zero and are nonzero, so span a plane over $\mathbf F_2$. All three quadratic extensions are everywhere unramified over $K$, by base change and conjugation of the same theorem. Their composite is normal over $\mathbf Q$. This proves the remaining field assertions of (1).

## 3. Splitting and ramification outside three

Each $u_i$ is a unit. At every prime away from two and three the cubic extensions are therefore unramified by (2). Above two the $u_i$ reduce to one and $2$ is a cube in $K$ locally, since $v_2D=1\bmod3$ and rational dyadic units are cubes. Hence $N/K$ splits there. At $p$, $\gamma$ is a local cube by §1. If $p\mid D$ then $c=1\bmod p$, so $u_i$ reduces to one. Otherwise $K/M$ splits there by the cube permutation on $\mathbf F_p$, and one $u_i$ at each prime reduces to a nonzero element of $\mathbf F_p$, a cube. By (2) all three are locally cubic. Also $2$ is cubic there. The quadratic extensions split above two and $p$ by the actual cubic unit class theorem and conjugation.

For $q\mid D$, $q\nmid6p$, all $u_i$ reduce to the same cube root of unity $c$, a square. Thus (2) makes $\gamma$ locally cubic and the only remaining test is that stated for $2^j c$. At an opposite prime $2$ is locally cubic by the forced orientation. On $c-1$ this finishes the test, while on $c^2+c+1$ the residue of $c$ has exact order three. In the latter case $q$ splits in $M$ and $K/M$ is totally ramified there by $3\nmid v_qD$. Its residue field is exactly $\mathbf F_q$, proving the test modulo nine.

## 4. The conductor calculation at three

For the local calculations let $v$ be the integer valuation in the completion of $K$ at a prime over three, put $e_0=v(3)$ and $h=3e_0/2$. The possible values of $e_0$ are two and six, always with residue field $\mathbf F_3$. Indeed $K=M(\sqrt[3]D)$ locally and if $D$ is not a cube over $\mathbf Q_3$, the pure cubic subfield is totally ramified there. An unramified cubic would be Galois, whereas the discriminant class of the irreducible cubic is $-3$.

Here are the local rules used below. A principal unit $1+x$ with $0<v(x)<h$ and $3\nmid v(x)$ gives a cyclic cubic extension of conductor exponent $h-v(x)+1$. In fact if $(1+z)^3=1+x$, then $v(z)=v(x)/3$ by the cubic equation. The extension is totally ramified. Its integer valuation is $3v$, so a uniformizer has the form $z^a\varpi^b$ with $\varpi$ a uniformizer of the base and $a v(x)+3b=1$. A nonidentity automorphism changes $z$ by $(\omega^i-1)(1+z)$ with $i=1$ or $2$. Dividing the new uniformizer by the old and subtracting one thus gives integer valuation $h-v(x)$, since $3\nmid a$. This gives the unique ramification break, the same in lower and upper numbering, and the asserted conductor. At $v(x)=h$ the extension is unramified. Indeed substituting $z=(\omega-1)Z$ gives the residue equation $Z^3-Z=\overline{x/(\omega-1)^3}$ with nonzero right side. For $v(x)>h$ the same substitution gives a simple residue root zero, hence a local cube. Conductors of a composite of abelian extensions are the least common multiple of their conductors, by the character description or local reciprocity. The quadratic part here is already everywhere unramified.

Suppose first $c=3n$. Take $t_0\in\mathbf Q_3$ with $t_0^3=D$ and $t_0\equiv1\bmod9$, possible since $D\equiv1\bmod27$. At the prime where $t=t_0$, the class of $2^n u_0$ is trivial because $(-2)^n(c+t_0)\equiv1\bmod9$. The local class of $\gamma$ is represented by $u_2/u_1$, and
$$
                      u_2/u_1-1=(\omega^2-\omega)t/u_1.            \tag{3}
$$
This has valuation one and $h=3$, giving conductor exponent three for the composite at this prime. The primes over three are conjugate over $M$, so the answer holds at each of them.

For $c\equiv1\bmod3$ one has $v_3D=d+1$ by $v_3(c^2+c+1)=1$.

* If $d=1$, then $e_0=6$, $h=9$, $v(t)=4$, $v(u_0-1)=4$. Formula (3) has valuation seven. Thus the exponents are six and three, with maximum six.
* If $d=2$ and $w$ is a local rational cube, take a prime with $t=3z$ for $z\in\mathbf Q_3$ and $z^3=w$. Since $z\equiv w\bmod3$, $(-2)^j(c+3z)\equiv1\bmod9$. Formula (3) has valuation three, equal to $h$, giving the unramified answer throughout.
* If $d=2$ and $w$ is not such a cube, then $e_0=6$ and $h=9$. Write $z=t/3$, $z_0\in\{1,-1\}$ with $z_0\equiv w\bmod3$. We have $v(z-z_0)=2$, since $z^3=w$, $v(w-z_0^3)=6$ and the residue cube map is bijective. The unit $c+3z_0$ is locally cubic in $K$, because the rational unit classes modulo cubes form a cyclic group of order three generated by $w$, killed on adjoining $z$. Consequently $u_0$ has representative $(c+3z)/(c+3z_0)$ whose difference from one has valuation eight. Formula (3) has valuation nine, so the maximum conductor exponent is two.
* If $d=3$, then $e_0=6$, $h=9$ and $v(t)=8$. The identity
$$
             (1+t/3)^3=1+t+t^2/3+3w
$$
and $v(t^2/3)=10$ show $[u_0]=-[1+3w]$ locally, since the quotient of this cube by $(1+3w)u_0$ is one to precision strictly greater than nine. Also $[1+3w]=-w[2]$ since $(-2)^w(1+3w)=1\bmod9$ with the integer $w=D/81$. Thus $2^j u_0$ is a local cube. Formula (3) has valuation eleven and the composite splits.
* If $d\ge4$, then $v_3 t=(d+1)/3>3/2$ and every $u_i$ is one to precision strictly greater than $h$ in integer normalization. Here too the composite splits.

These computations prove the table. Ordinary and ray class reciprocity now give the claimed quotients, with the specified split primes removed.
