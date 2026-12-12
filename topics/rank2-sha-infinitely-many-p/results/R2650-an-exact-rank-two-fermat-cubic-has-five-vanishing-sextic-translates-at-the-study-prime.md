# R2650 — An exact rank-two Fermat cubic has five vanishing sextic translates at the study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-an-exact-rank-two-fermat-cubic-has-five-vanishing-sextic-translates-at-the-study-prime.md)。以下保留全部证明正文。

# An exact rank-two Fermat cubic has five vanishing sextic translates at the study prime

Write $C_n:x^3+y^3=n$, $K=\mathbf Q(\sqrt{-3})$, and $A_n:y^2=x^3+16n^2$ for the rational $3$-isogeny partner of $C_n$. There are infinitely many distinct positive squarefree $n$ with the following properties. The rational rank of $C_n$ is **exactly two**, and
$$
       \Sha(C_n/\mathbf Q)[3^\infty]=\Sha(A_n/\mathbf Q)[3^\infty]=0.       \tag{1}
$$
For each such $n$, on a set of primes $p\equiv1\bmod36$ of positive upper natural density among the primes, all five $C_{np^a}^{(p^b)}$, with $0\le a\le2$, $0\le b\le1$ and $(a,b)\ne(0,0)$, have analytic rank zero and
$$
                 \operatorname{Sel}_{p^\infty}(C_{np^a}^{(p^b)}/K)=0.       \tag{2}
$$
The superscript means quadratic twist. For $b=1$ their full rational $3$-Selmer groups vanish. For $b=0$ and $a=1,2$ their rational groups satisfy
$$
  \Sha(C_{np^a}/\mathbf Q)[3^\infty]=(\mathbf Z/3)^2,\qquad
  \Sha(A_{np^a}/\mathbf Q)[3^\infty]=0.                                  \tag{3}
$$
For any prescribed finite number of these curves one can select them to satisfy (2) and (3) on a common positive-upper-density set. All the statements about one curve use a fixed $n$ as $p$ varies.

[R2638](R2638-five-native-sextic-shifts-vanish-at-the-study-prime-of-one-fixed-fermat-cubic-of-rational-rank-at-least-two.md) gave the five vanishings with a rank lower bound of two. Its pure cubic translates have zero $3$-Selmer. Here two marked rational classes on the original curve survive the first descent on the two cubic translates, and acquire a nondegenerate Cassels–Tate pairing there. Four fixed inert divisors control the three quadratically twisted translates. This also proves (1) for the same curve as (2). The original $\Sha(C_n/\mathbf Q)[p^\infty]$ at the varying prime is still undetermined.

## Prime quadratic discriminants and four fixed auxiliary places

Let $F=F_p=\mathbf Q(\sqrt p)$, $r=\dim_{\mathbf F_3}\mathrm{Cl}(F)[3]$. A set of lower prime density at least $1/32$ consists of $p\equiv1\bmod36$ with $r\le1$. Here are the sieve details, since a class-number indivisibility statement in an arbitrary progression would be stronger than what is needed.

An unramified cubic line over $F$ yields a cubic field of discriminant $p$, and the number of such fields is $(3^r-1)/2$. Count all positive-discriminant cubic fields which are unramified at $2,3$, have even Frobenius at $3$, and are not totally ramified anywhere else. These local conditions include every target field, since $p\equiv1\bmod3$. Apply the dimension-one upper linear sieve to their discriminants up to $X$, using primes $v>3$. The main density of divisibility by $v$ relative to the base family is $g(v)=1/(v+1)$: the unramified and partially ramified masses before normalizing are $1,1/v$. For squarefree $d\le D=X^{2/5}$, $(d,6)=1$, require partial ramification at all $v\mid d$. Bhargava–Taniguchi–Thorne, Theorem 1.4 with the fixed set $\{2,3\}$, bounds the sum of absolute errors, after both main terms, by $O_\eta(X^{2/3+\eta}D^{2/3})$. The secondary densities from their Table 1 are $O_\eta(d^{-1+\eta})$ after multiplication by the fixed secondary constant. Summing their secondary terms times sieve coefficients of absolute value at most one costs $O_\eta(X^{5/6+\eta})$. Thus the primary term alone can be used at this level. [Bhargava–Taniguchi–Thorne, Theorem 1.4, Table 1 and the cubic-field correspondence](https://arxiv.org/pdf/2107.12819)

Take $z=X^{1/5}$, so $s=\log D/\log z=2$ and $F(s)=2e^{\gamma_E}/s$ in the upper linear sieve. The base main coefficient times $\prod_{3<v<z}(1-g(v))$ is asymptotic to $e^{-\gamma_E}/(24\log z)$. Indeed the counting constant is $1/(12\zeta(3))$. At every $v<z$ the unramified probability is $(1+v^{-1}+v^{-2})^{-1}=(1-v^{-1})/(1-v^{-3})$, with the extra factor $1/2$ for even type at $3$. The remaining product over $v\ge z$ of the not-totally-ramified probabilities tends to one. Mertens' theorem gives the assertion. Hence at most $(5/24+o(1))X/\log X$ cubic fields in this family have prime discriminant exceeding $z$. The primes up to $z$ contribute $O(z)$ when estimating primes with $r\ge2$. Every target prime with $r\ge2$ contributes at least four cubics. As the progression has density $1/12$, the required lower bound is $1/12-5/96=1/32$.

Pass to a positive-upper-density set where $r=0$ or $1$ is constant. Write
$$
     V_p=\{x\in F^\times/F^{\times3}:v_w(x)\equiv0\bmod3
                          \text{ at every finite }w\}.
$$
Its dimension is $1+r$ by the exact sequence with units modulo cubes and $\mathrm{Cl}(F)[3]$. It is anti-invariant under conjugation because the norm of each virtual unit is a rational cube. At any given finite list of places one can replace $x$ by a representative which is a unit there by weak approximation and multiplication by a cube.

We use the following consequence of the cubic-field upper sieve in [R2646](R2646-a-fixed-inert-ray-detects-the-actual-fundamental-unit-for-a-positive-density-subsequence-of-prime-discriminant-real-quadratic-fields.md). Given any fixed finite list of nonzero integers $s_0$, and $k$ distinct large primes $q$ outside their support with $\sum 1/q\le1$, the number of $p\le X$ for which **some** cubic field of discriminant $s_0p$, for an allowed $s_0$, is unramified at the list but has no three-cycle there is
$$
        \ll C(2/3)^k X/\log X+o_{\mathrm{list}}(X/\log X).               \tag{4}
$$
Here $C$ depends on the finite discriminant multipliers, not on the list. Apply the local-specification cubic-field count with a small positive fixed sieve level to the remaining discriminant, as in the cited proof. Conditional on unramifiedness, the total mass of the identity and transposition types at each $q$ is $2/3$. Dropping the list primes from the upper sieve costs a bounded factor when their reciprocal sum is at most one. All lists are fixed before $X\to\infty$. The estimate counts all candidate fields, hence also bounds an exceptional set defined using a choice of one field for each $p$. All list primes may be required to be $-1\bmod9$.

A nonzero virtual unit $x$ with $N(x)=c^3$ gives a cubic field generated by a root of
$$
        Z^3-3c Z-\operatorname{Tr}(x)=0 .
$$
Indeed its roots are $\alpha+c/\alpha$ and its two conjugates obtained by $\alpha\mapsto\omega\alpha$, where $\alpha^3=x$, $\omega^3=1$, $\omega\ne1$. A rational root would put a cube root of $x$ in a quadratic field containing $x$ and hence in $F$. An $x$ in $\mathbf Q$ with these valuation conditions would already be a cube. The resolvent is $\mathbf Q(\sqrt{-3p})$, by the polynomial discriminant. Its closure is in $K F(\sqrt[3]x)$, which is unramified outside $3,p$ after allowing $F$ and $K$. This follows locally by removing a cubical valuation; the radical of a unit is unramified away from $3$. At $p$ the cubic inertia is thus a transposition, so the field discriminant equals $s_0p$ with $s_0$ in a fixed finite list supported at $3$. At a list prime $q\equiv-1\bmod9$, a three-cycle means precisely that $q$ is inert in $F$ and $x$ is a noncube in its residue field. In fact an even Frobenius gives inertness in $F$ by the resolvent, and its square acts on the Kummer radical of $x$ over the residue field of $KF$ of size $q^2$.

Choose a fixed $q_1\equiv-1\bmod9$, $q_1>5$, inert in $F$, which detects a nonzero virtual unit for a positive-upper-density subset of the retained $p$. To justify the selection take one nonzero element per $p$ and apply (4) to an arbitrarily long fixed list. Its exceptional upper density is smaller than the given upper density. One fixed member therefore works on a positive-upper-density subset. Restrict to this subset. Repeat on the kernel with a new $q_2$, if its dimension is positive. If the kernel is already zero, just require $q_2$ inert in $F$: the simultaneous failure of $k$ independent fixed quadratic tests has ordinary prime density $2^{-k}$, by Dirichlet's theorem. We have now fixed two distinct inert $q_i$, both $-1\bmod9$, such that the two tame residue maps together are injective on $V_p$.

For these $p$ put
$$
         T_p=\operatorname{Hom}(\mathrm{Cl}_{9q_1q_2}(F),\mathbf F_3)^-
$$
where the minus sign is for $\operatorname{Gal}(F/\mathbf Q)$. This space has dimension **two** for either value of $r$. The exact dimension is
$$
     \dim T_p=r+\dim B^- -\dim\operatorname{im}(V_p\to B^-),\qquad
     B=(\mathcal O_F/9q_1q_2)^\times/
                   ((\mathcal O_F/9q_1q_2)^\times)^3 .
$$
For the formula start with the ray-to-ordinary exact sequence and quotient both groups by cubes. The local relations in the image of $B$ are exactly the residues of virtual units: an ideal prime to the modulus becoming principal after cubing gives such a relation, and a virtual unit represented by a unit at the modulus gives one back. This includes the possible boundary from ordinary $3$-torsion. Projection to the minus component is exact. Each inert $q_i$ contributes one minus direction since conjugation raises residue elements to $q_i\equiv-1\bmod3$. The two primes above $3$ give one more by taking their difference, as $p\equiv1\bmod3$. The image of $V_p$ has dimension $r+1$ already at the two inert places.

A nonzero element of $T_p$ gives an $S_3$ closure of a cubic field of quadratic resolvent $F$. This time the field discriminant is $s_0p$ with $s_0$ supported at $3q_1q_2$ and bounded in terms of those fixed primes. At $p$ the ray character is unramified over the ramified quadratic field, hence the inertia is a transposition. All local discriminant exponents at the fixed primes are bounded for cubic algebras. At any new prime a three-cycle means that the prime splits in $F$ and the character has nonzero value on either of the two prime ideals. Apply (4) twice, each time choosing a nonzero member in the remaining kernel. We obtain two further fixed primes $q_3,q_4\equiv-1\bmod9$, split in $F$, with the simultaneous strict conditions at $q_3,q_4$ killing all of $T_p$. Denote the positive-upper-density set so obtained by $\Gamma$. All four $q_i$ are distinct and greater than five.

## Six split primes and an exact rank computation

Take the Stewart–Top forms
$$
   (L_1,\ldots,L_6)=(x,y,x-y,x+y,2x+y,x+2y),\qquad
   (c_1,\ldots,c_6)=(2^4 3^3 5^3 q_1,1,q_2,q_3q_4,1,2).
$$
We use the pattern of Wu–Zhu, §8, with the **four primes chosen above** in place of their numerical four. For each of arbitrarily many disjoint sets of six distinct primes $r_i$, choose $x,y$ with
$$
    L_i=c_ir_i,\quad r_i\equiv4\bmod9,\qquad
    [t_j]_{r_i}=\delta_{ij},\quad(t_1,\ldots,t_7)=(q_1,q_2,q_3,q_4,2,3,5).
                                                                     \tag{5}
$$
Here $[\,]_{r_i}$ is an oriented nonzero additive cubic residue character at the split prime. For existence impose the congruences
$$
 \begin{array}{c|cccccc}
  \text{modulus}&2^5&3^5&5^4&q_1^2&q_2^2&q_j^2\ (j=3,4)\\
  (x,y)&(16,1)&(4c_1,4)&(125,1)&(q_1,1)&(1+q_2,1)&(q_j-1,1).
 \end{array}
$$
After substitution on this CRT lattice, each $L_i/c_i$ is an integral affine-linear form prime to the displayed moduli, and all six are $4\bmod9$. Away from the moduli each prime is at least seven, and at most six projective directions are forbidden. The distinct homogeneous forms have finite complexity and are simultaneously positive on $2y<x<3y$, $y>0$. The rational governing field $K(\sqrt[3]{t_1},\ldots,\sqrt[3]{t_7})$ has maximal abelian subfield $K$: the seven radicals are independent by valuations and complex conjugation negates their coordinates. Hence there is no further abelian compatibility condition for the six conjugacy classes $\{\pm e_i\}$. The unconditional prime-forms theorem gives arbitrarily large solutions with all six primes comparable to a parameter tending to infinity; coincident primes are excluded by discarding finitely many affine lines. This gives disjoint sets of six as asserted. [Frei–Tinková, Theorem 1.4 and Corollary 1.6](https://arxiv.org/pdf/2408.17441) · [Wu–Zhu, preprint, §§3, 5, 8](https://arxiv.org/pdf/2611.29541)

Put $D=\prod q_i$, $n=D\prod r_i$. Then $n\equiv1\bmod9$, and $2\prod L_i=60^3n$. Use the plane model $uv(u+v)=n$ of $A_n$ with Kummer map $\delta(u,v)=[nu/v]$ for $\phi:C_n\to A_n$ with kernel $\mu_3$. The opposite kernel is rational of order three, and one of its generators maps to $[n]$. Two points have rows $(60u,60v,60(u+v))$ as follows:
$$
   (L_1L_3,-L_6L_4,-2L_2L_5),\qquad (L_5L_4,L_2L_3,2L_1L_6).
$$
The sum of the first two entries is the third and their product with it is $2\prod L_i$ by multiplication. Put
$$
        U=-L_1L_3/(L_6L_4),\qquad V=L_5L_4/(L_2L_3).
$$
These are rational Kummer classes after subtracting a kernel point. The six moving valuations of $n,U,V$ modulo three are
$$
  (1,1,1,1,1,1),\qquad(1,0,1,2,0,2),\qquad(0,2,2,1,1,0).             \tag{6}
$$
The minor on places $1,2,5$ is nonzero. The rational $3$-torsion of $A_n$ is one-dimensional by the rational kernel point and the Weil pairing. Its image in the Kummer quotient is generated by the nontrivial $[n]$, which also excludes rational divisibility of that point by $3$. Thus the two points are independent modulo torsion by dividing any putative integral relation to be primitive and applying (6).

Here is the full first descent for clarity. The $\phi$-cover is $d^{-1}X^3+dY^3=nZ^3$. Valuations away from $n$ force $v(d)=0\bmod3$; at good primes Hensel lifting on a smooth plane cubic suffices for units. At a prime of $n$ the local subgroup is the span of $[n]$. Indeed after removing its power from a candidate, the condition on a unit is that it be a cube at a split prime, by reducing the equation modulo that prime; at an inert prime every unit is a cube. The same statements hold for a prime with valuation two in a cube-free parameter. At $3$, for $n\equiv1\bmod9$, an admissible unit $d$ is a cube. For a noncube unit $d$ the two residues $\pm d,\pm d^{-1}$ attainable by nonzero cubes modulo $9$ cannot separately equal $\pm1$. Their sums or differences cannot equal $\pm1$ or $0$ either: modulo signs take $d=2$, $d^{-1}=5$, whose signed sums are $\pm2,\pm3$ modulo $9$ (the case $d=4$ is equivalent by inversion and signs). Thus primitive local solubility forces $d=\pm1\bmod9$, which is also sufficient here. This gives the additional row $w=(0,0,0,0\mid1,1,1,1,1,1)$.

Order the ten variables by $q_1,\ldots,q_4,r_1,\ldots,r_6$. The row for split $r_i$ has off-diagonal entries equal to the corresponding cubic characters, with diagonal making the row sum zero. Let $v_i$ denote the vector of coefficients of $L_i$. Modulo $r_i$ write $(x,y)=h_i(-v_{i,2},v_{i,1})$. It is nonzero since otherwise $r_i$ would divide every $L_j$, impossible for distinct moving primes outside $30D$. Hence $r_j\equiv h_i\det(v_i,v_j)/c_j\bmod r_i$ for $j\ne i$. Subtract $[h_i]_{r_i}w$ from the row; its sum stays zero. By (5) the first four resulting rows are $e_{q_i}-e_{r_{\nu(i)}}$, with $\nu=(1,3,4,4)$. At $r_5$ only the valuations at $2$ of the determinants and constants contribute, and at $r_6$ only those at $3$. These last two rows and $w$ have zero fixed columns and moving block
$$
       \begin{pmatrix}2&1&0&0&1&2\\0&0&1&0&1&1\\1&1&1&1&1&1\end{pmatrix}.
$$
For example the off-diagonal determinants at $r_5$ are $-1,2,-3,1,3$, and at $r_6$ they are $-2,1,-3,-1,-3$. The three displayed rows have rank three on columns $2,3,4$. All seven rows therefore have rank seven. The three independent classes in (6) exhaust $\operatorname{Sel}_\phi(C_n)$.

The dimension difference between $\phi$-Selmer and opposite Selmer is three. One may apply Satgé's formula for four inert prime divisors and parameter $1\bmod9$. Directly, each inert $q_i$ has local Kummer image of order three and local kernel of order one, each split $r_i$ gives ratio one, the place $3$ gives ratio one by the local calculation, and all remaining ratios are one. The rational kernel ratio is $1/3$. This also applies with an additional split $p^a$, $a=1,2$, $p\equiv1\bmod9$. [Kezuka, §3 on the rational isogeny Selmer dimensions](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1183.pdf)

Thus the opposite Selmer for $n$ is zero, and $\operatorname{Sel}_3(C_n)$ is the three-dimensional $\phi$-Selmer divided by its torsion line $[n]$. The rank is exactly two and $\Sha(C_n)[3^\infty]=0$. For $A_n$ the full $3$-Selmer maps injectively to the three-dimensional $\phi$-Selmer because the opposite Selmer vanishes. The two rational points and the rational torsion already give dimension three. This proves (1).

## The three twists containing the quadratic character

For $p\in\Gamma$ impose $(p/r_i)=-1$ at all six moving primes, and omit primes of the fixed support. Consider the isogeny of $C_{np^a}^{(p)}$, $a=0,1,2$. Its kernel and the dual kernel have characters $\chi_{-3p}$ and $\chi_p$, respectively. At $p$ both have zero full $H^1$: the two modules are dual and both have zero invariants, so use the local Euler characteristic. The same holds at each $r_i$, since there both characters are nontrivial unramified. At every other good prime outside $3$ use unramified conditions. At $2$ the original odd Fermat cubic has good reduction and the quadratic character is unramified since $p\equiv1\bmod4$.

At $q_1,q_2$ the local isogeny ratio for $\phi$ is $1/3$; at $q_3,q_4$ it is $3$. To verify this, $v_q(n)=1$, $q>5$, and the two Mordell models have type IV. Their component orders are $3$ or $1$ according as the leading unit of the constant term is a square or a nonsquare. On the two models those square classes are $-3p$ and $p$. The isogeny degree is a $q$-adic unit. Therefore at the first two primes the $\phi$-condition is zero (kernel of order three), the dual condition is full. At the last two the $\phi$-condition is full and the dual condition is zero, by local duality. At $3$ both $n$ and $p^a$ are local cubes and $p$ is a square; the $\phi$-condition is zero by the diagonal cubic calculation and the dual is full. The real ratio is one and both global kernels have order one. The global isogeny dimensions are thus equal.

The dual Selmer identifies with the anti-invariant cubic characters of $F$ unramified off $3,q_1,q_2$, strictly trivial at the two primes over each of $q_3,q_4$. At $3$ local cyclic cubic characters of $\mathbf Q_3^\times$ have conductor dividing $9$. At each tame $q_i$ first power suffices. At $p$ and each $r_i$ there are no extra conditions, by the zero local cohomology computed above (restriction into $F$ uses a group of order two). The two strict evaluations are precisely those which killed $T_p$. Both isogeny Selmer groups vanish for all three choices of $a$, hence so do their full $3$-Selmer groups.

## The two pure cubic twists and one central Frobenius

Fix the six moving primes for now. In addition to the six quadratic tests require
$$
       [p]_{r_i}=0\ (1\le i\le6),\qquad [U]_p=[V]_p=0,\qquad [n]_p\ne0 .        \tag{7}
$$
Use either orientation at $p$. The twist parameter $p$ is a local cube at every original prime of bad reduction, and at $2,3$. This uses $p\equiv1\bmod9$, (7) and the bijective cube map on units at primes $2\bmod3$. At an original bad prime the extra variable $p^z$ is therefore invisible to the local descent. For $m=np^a$, $a=1,2$, before the condition at $p$, the candidates are $n^h U^i V^j p^z$. At $p$ the local subgroup is the line generated by $m$. Removing $m^{z/a}$ gives the single equation $(h-z/a)[n]_p=0$. Thus the full $\phi$-Selmer is generated by $m,U,V$; all three classes satisfy the stated local conditions. Its dimension is three, the opposite Selmer is zero by the dimension difference computed above, and the rational full $3$-Selmer on $C_m$ has dimension two.

We show how to make the Cassels–Tate pairing of $U,V$ on **both** $C_{np}$ and $C_{np^2}$ nonzero. This step uses their local solubility on the first descent and the actual rational origin of the classes on $C_n$. Use additive Kummer cocycles $f,g$ of the real cube roots of $U,V$ with values in $L=\mu_3$. Their cup product has values in $L^{\otimes2}\simeq\mathbf F_3$. Its class vanishes locally at every place. At a split prime dividing $n$ they lie in the same local line, whose self-cup vanishes in odd characteristic. At primes inert in $K$ and at $3$ local duality gives $H^2(\mathbf Q_v,\mathbf F_3)=0$. At the other finite primes of good reduction their classes are unramified. At real places the assertion follows from $3$ being odd. Restriction to $K$, the Brauer local-global theorem and corestriction by degree two show global vanishing. Take $h$ with $dh=f\smile g$.

Equivalently this gives a Heisenberg extension $H/K$ of order $27$, Galois over $\mathbf Q$, whose degree-one coordinates are $f,g$ and with central coordinate $-h$. Indeed the upper unitriangular group has multiplication with cross term $f\otimes g'$, with complex conjugation acting by negation on the two outer coordinates and trivially on the center. The cochain equation gives the homomorphism to the resulting semidirect product with conjugation. Independence in (6) makes the projection over $K$ onto $\mathbf F_3^2$ surjective. Commutators of two lifts of a basis generate the center, so the image is the entire Heisenberg group. We may require this field unramified outside the primes of $3n$: outside those places the two coordinates are unramified, so any inertia image lies in the central constant group $\mathbf F_3$. A nontrivial inertia character there is tame and requires $v\equiv1\bmod3$, by conjugating inertia by Frobenius. Subtract a cubic Dirichlet character of conductor $v$ with the required inertia restriction, independently at each such $v$. The adjusted $h$ still has the prescribed differential. At $p$ in (7), Frobenius in $H$ is central, and its order-three coordinate is $-h(\operatorname{Frob}_p)$.

For completeness, the cochain comparison underlying the isogeny pairing gives
$$
       \Theta_{np^a}(U,V)-\Theta_n(U,V)
           =\frac{\epsilon a}{3}h(\operatorname{Frob}_p),\qquad
                         \epsilon\in\{1,-1\}.                            \tag{8}
$$
Here $\Theta$ is the pullback of the Cassels–Tate form from $\Sha(C)[\phi]$ to $\operatorname{Sel}_\phi(C)$. We give the comparison because $U,V$ need not have disjoint support. Identify the underlying exact sequences $0\to\mathbf F_3\to A[3]\to L\to0$ of the two curves via the geometric isomorphism determined by a cube root of $p^a$. It preserves the Weil pairing and induces the identity on both ends. The difference of the two actions on a lift of $u\in L$ is the product of $\kappa_{p^a}$ with $u$, up to a fixed nonzero coefficient in $\mathbf F_3$. Indeed the twisting automorphism is the CM automorphism $\omega$ or its inverse. It acts identically on the two factors; $\omega-1$ has degree three, kernel the rational isogeny line on $A[3]$, and induces a nonzero map from the quotient to this line. Thus in the Weil-pairing construction, if $s$ is an additive section and $\iota(g)$ the dual cocycle for $g$, the two three-coboundaries $d(sf)\smile\iota(g)$ differ by $\lambda\kappa_{p^a}\smile f\smile g$, $\lambda\in\mathbf F_3^\times$. Here a lift originally chosen on one module is transported to the other using the identification, with the respective Galois differentials. This is the cochain identity in Koymans–Smith, (4.3).

Consequently one can take their two global two-cochain primitives to differ by $-\lambda\kappa_{p^a}\smile h$, since $dh=f\smile g$. Work over $\mathbf Q$ unramified off $S=\{v:v\mid 6np\}\cup\{\infty\}$ with unit coefficients as in the construction of that pairing, or work with the full absolute group and take the local terms in the *difference*: at $v\notin S$ take unramified lifts on both sides, whose difference terms are unramified and have zero invariant. In the full absolute group the common primitive cancels in this subtraction. At $v\in S$, $v\ne p$, choose the local embedding making the fixed cube root of $p^a$ rational, possible independently at each such place. The Kummer cocycle is then identically zero and the curves' local Kummer lifts identify, so the entire difference term vanishes. This argument does not require either $f$ or $g$ to vanish at such a place. At $p$ the two cocycles $f,g$ both vanish identically by (7) and $p$ splitting in $K$; use the zero local lift. Only the primitive difference remains, and its invariant is $\pm a h(\operatorname{Frob}_p)/3$ by local reciprocity of a uniformizer against an unramified character. This proves (8), including the case $a=2$. [Koymans–Smith, §4, especially the proof of Proposition 4.1](https://arxiv.org/pdf/2405.09311) · [Wu–Zhu, §6, for the comparison when the classes are fixed inert primes](https://arxiv.org/pdf/2611.29541)

The original pairing of $U,V$ is zero because both are rational Kummer classes. Therefore a nonidentity central Frobenius at $p$ gives a rank-two alternating form on the two surviving directions for $m=np$ and $np^2$. Here is why this yields (3), including exponents. The form factors through $\Sha(C_m)[\phi]$, and $\dim \operatorname{Sel}_3(C_m)=2$ with $C_m(\mathbf Q)[3]=0$ (the opposite rational kernel point has nonzero Kummer class $m$). Hence the rank of the curve is zero, $\Sha(C_m)[3]\simeq(\mathbf Z/3)^2$, and the form restricted to this group is nondegenerate. A triple of any element of order $9$ would belong to its radical by adjointness of multiplication by $3$ on the Cassels–Tate pairing. This rules out larger finite exponents and divisible summands. On $A_m$, the image of the full $3$-Selmer in the $\phi$-Selmer lies in the radical of the isogeny pairing, by the Selmer lifting criterion, and its kernel is zero since the opposite Selmer is zero. That radical is the one-dimensional rational torsion line. Thus $\Sha(A_m)[3]=0$, proving (3).

## Independent six-prime conditions on a fixed positive-density subsequence

It remains to achieve (7), a nonidentity central Frobenius and the six nonsquare conditions on a positive-upper-density subset of $\Gamma$. The set $\Gamma$ was selected by varying class groups; Chebotarev does not by itself evaluate its intersection with one prescribed field.

Work first with degree-one primes of $K$ over $\Gamma$. Fix a positive-upper-density subset on which the oriented cubic symbols of $q_1,\ldots,q_4,2,3,5$ are fixed. There are only finitely many patterns. We may freeze the Frobenius on the fixed abelian extension $B/K$ generated by these real cube roots and $\zeta_{36}$; the latter records the progression and is unramified off $2,3$. Consider a finite collection of the disjoint six-prime sets from (5). For every moving split rational prime $r$ write $r=\alpha_r\bar\alpha_r$ with primary Eisenstein generators. Adjoin to $B$ their two cube roots, and also the square roots of $r^*=(-1)^{(r-1)/2}r$. These choices supply independent pairs of cubic coordinates and independent quadratic coordinates at every $r$, over $B$. Indeed the Kummer classes of $\alpha_r,\bar\alpha_r$ are supported independently at the two primes over $r$, and those of $r^*$ are independent modulo squares by valuations. This stays true over $B$ since it is unramified at $r$. The cubic and quadratic relative extensions are disjoint. Call their abelian compositum over $K$ together with $B$ the field $J$.

As in R2638, Eisenstein cubic reciprocity identifies the sum and difference of the two cubic coordinates with $[r]_p$ and $[p]_r$ up to orientation. For example, on primary primes above $p$ one has $(p/\alpha_r)_3=(\alpha_r/\pi)_3/(\bar\alpha_r/\pi)_3$ for $p=\pi\bar\pi$. Thus one may fix all $[p]_{r_i}=0$, and set the six $[r_i]_p$ freely. The three independent rows in (6) allow the simultaneous settings $[U]_p=[V]_p=0$, $[n]_p=1$, regardless of the frozen old coordinates. The independent quadratic coordinates allow $(p/r_i)=-1$. For each group of six choose one such abelian pattern.

For the central condition, adjoin all the Heisenberg fields $H_j$ attached to the finitely many six-prime sets. Their degree-one fields $H_j^{\rm ab}/K$, generated by the cube roots of $U_j,V_j$, are already in $J$, and
$$
     \operatorname{Gal}(J\prod_jH_j/J)=\prod_j Z(H_j/K).               \tag{9}
$$
To prove surjectivity onto an individual central basis element, choose in $\operatorname{Gal}(J/B)$ two automorphisms acting on $U_j,V_j$ by independent basis vectors, and acting trivially on all other six-prime coordinates. This is possible by (6) and the disjoint moving supports. Lift each to the joint extension over $K$ and take their commutator. It is trivial on the abelian field $J$, generates the $j$-th center, and is trivial at the other centers because both elements project there to zero degree-one coordinates. This proves (9), independently of the choices of solutions to the cochain equation. On an abelian pattern satisfying (7), the Frobenius in $H_j$ already lies in its center, so exactly two out of the three central choices work.

By finite Chebotarev, conditionally on the frozen Frobenius in $B$, success for each six-prime set has probability at least $\eta=(2/3)18^{-6}>0$ in the full prime-ideal ensemble. The individual prescribed abelian patterns and central choices for different sets are independent. Here $18$ accounts for the two cubic coordinates and one quadratic sign at each moving prime. These are conjugacy-invariant events over $K$: centrality for a given set is imposed only on the pattern with both its degree-one coordinates zero. It follows that the upper prime-ideal density within the frozen Frobenius condition of the complement of the union of $M$ successes is at most $(1-\eta)^M$. The same estimate as an *absolute* upper density suffices. Choose $M$ so this bound is less than half the positive upper density of the retained subset of degree-one primes above $\Gamma$. At least one fixed six-prime set succeeds there on positive upper density. Projection to rational primes preserves positive upper density since the fibers have at most two elements; the arithmetic conclusions are independent of the selected orientation. The argument can be repeated on its positive-upper-density subset using fresh disjoint sets of six, with the same four fixed $q_i$. This proves the common-set conclusion for any finite prescribed number, and provides infinitely many distinct squarefree parameters.

Finally (3), the rational rank-zero assertion for the two pure twists, and the vanishing of the three mixed full $3$-Selmer groups give $3^\infty$-Selmer corank zero for all five. Burungale–Tian's rank-zero CM converse at $3$ gives analytic rank zero. To see (2), write the curves as $y^2=x^3-432n^2p^j$, $1\le j\le5$, after removing sixth powers. Their conductors are $O_n(p^2)$, and their complex periods over $K$ are $\gg_n p^{-j/3}$. The rational $-3$ twist is isogenous by a $3$-isogeny, so the complex value over $K$ is the square of the rational central value. Convexity and the rank-zero CM BSD formula give $|\Sha/K|\ll_{n,\epsilon}p^{1+j/3+\epsilon}<p^4$ for large $p$, as in R2638. The rational and the quadratic-character components of $\Sha[p^\infty]$ over $K$ are isomorphic by the $3$-isogeny. A nonzero rational component would have order at least $p^2$ by its perfect alternating pairing; this would give order at least $p^4$ over $K$. Thus both components vanish. [Burungale–Tian, Annals of Mathematics](https://annals.math.princeton.edu/2026/203-1/p01) · [Burungale–Flach, rank-zero BSD for CM elliptic curves](https://arxiv.org/abs/2206.09874)

The five translates exhaust the nonidentity characters of $K(\sqrt[6]p)/K$ on the two CM slots as in R2634, since $p\equiv1\bmod4$ and $p\equiv1\bmod9$. The identity-character part continues to contain the entire original study-primary group.
