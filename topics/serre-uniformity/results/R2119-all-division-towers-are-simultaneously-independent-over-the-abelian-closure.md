# The separation of the ternary congruence kernel and independence at all division towers

**Theorem (proved).** Suppose that $E/\mathbf Q$ is non-CM and that one sufficiently large prime is nonsurjective. Write $A=\mathbf Q^{\rm ab}$ and $L_t=\mathbf Q(E[t^\infty])$ for every prime $t$. Then restriction gives
$$
         \operatorname{Gal}(\mathbf Q(E_{\rm tors})/A)
                    \simeq \prod_t \operatorname{Gal}(AL_t/A).       \tag{1}
$$
There is no coprimality or integrality condition on $J=j(E)$. The proof uses [the separation of the complete dyadic tower and the odd residual factors](R2119-simultaneous-separation-of-the-complete-dyadic-tower-and-every-odd-residual-level.md). The new parts are deep ternary images and the absence of a shared cubic quotient in the binary and nine-division fields without a congruence hypothesis on the large prime.

## 1. A local distinction between the two cubic fields

Suppose the residual group at 3 is the full nonsplit normalizer. Then $J=t^3$ for $t\in\mathbf Q$, by the cubic parametrization of $X_{\rm ns}^+(3)$. In [R1320 §1](R1320-original-three-Cartan-quotient-and-entangled-discriminant.md) the elementary calculation gives
$$
     B(t)=t^2+12t+144,\qquad
     \varepsilon_3=[-3B(t)],\quad \delta=[(t-12)B(t)] ,
$$
where $\varepsilon_3$ denotes the outer character, $\delta$ the binary sign, and brackets denote a squareclass. The projective image at 3 is $D_8$, of order eight. The tangent quotient of the projective nine-level kernel is the line $\mathbf F_3 i$ for $i^2=-1$, complementary to the plane $T=\{M:Mi=-iM\}$. The rotation action is trivial on this line and reflection acts by inversion. The degree-three cover of the $t$-line reading this affine quotient is
$$
                         z^3+9z-(t+6)=0.                          \tag{2}
$$
This is the arbitrary-cube cover of [R1948](R1948-original-four-nine-finiteness-and-anti-invariant-cubic-class.md), the section on the other first kernel. It applies before any condition on the nine-level image. More explicitly the inverse image of $D_8$ modulo nine acts on three points by killing $T$ in the elementary kernel, taking the translations by the tangent line, and letting a complement act by $\varepsilon_3$. Complements are conjugate by Schur–Zassenhaus. R1948 computes the associated cover from its unique triple pole and its two simple branch values $12\zeta_3,12\zeta_3^2$. Thus whenever the tangent translation is present the $S_3$ extension is the splitting field of (2), even when the whole three-dimensional kernel is not present.

**Claim.** The splitting field so obtained never equals $\mathbf Q(E[2])$.

Indeed equality would give $\delta=\varepsilon_3$ and hence $t=12-3m^2$ with $m\in\mathbf Q^\times$. The true-pole criterion at the large prime gives $t\in\mathbf Z_3$, so $m\in\mathbf Z_3$. We compare cubic fields over $\mathbf Q_3$.

* If $3\mid m$, then $t\equiv12\bmod27$. The constant term of (2) has valuation two and both other coefficients force a single Newton slope $-2/3$, so a root generates a totally ramified cubic. On the other hand $v_3(t^3-1728)=6+2h$, where $h=v_3(m)-1\ge0$. There is a good quadratic twist at 3. In fact put $c=J/(J-1728)$ and $d=3^{h+1}$. The model $y^2=x^3-3d^2c x-2d^3 c$ has the same invariant and coefficients of valuations zero and $h$, hence good reduction. Twisting does not change two-torsion. The binary field is unramified.
* If $3\nmid m$, then $9\mid t$. Equation (2) is Eisenstein with discriminant $-27B(t)$ of valuation five. The three binary lines are the roots of
$$
                           y^3-ty+16=0 .                            \tag{3}
$$
Indeed the rational map $J=x^3/(x-16)$ on $X_0(2)$ gives (3) by $x=t y$; for a marked binary line on $Y^2=X(X^2+aX+b)$ use $x=16(a^2-3b)/b$. This parameter determines the marked pair up to geometric isomorphism, and outside $0,1728$ the three marks are distinct. The translate of (3) at $y=-1$ is also Eisenstein, since the coefficients are $1,-3,3-t,15+t$. Its discriminant $4(t^3-1728)$ has valuation three. These are the actual cubic field discriminant exponents: a root of each Eisenstein polynomial is a uniformizer and generates the integer ring over $\mathbf Z_3$. In a common $S_3$ splitting field the root fields would be conjugate and their completions isomorphic, since both cubics remain irreducible locally. This is impossible.

This proves the claim. In the first branch [R1953](R1953-original-two-nine-disjointness-and-small-prime-classes.md) already separated the two fields under its large-prime congruence and full nine-kernel hypotheses. The local proof uses neither and includes the ramified quadratic branch.

## 2. Characters on the ternary pro-three kernel

Let $G_3$ be the actual rational three-adic group and $D_3=G_3'$. Write $D_3(k)=\ker(D_3\to\mathrm{GL}_2(\mathbf Z/3^k))$ for $k\ge1$. Its successive layers $W_k=D_3(k)/D_3(k+1)$ embed as conjugation-stable subspaces of $\mathfrak{sl}_2(\mathbf F_3)$. We only need continuous order-three characters on $D_3$ which transform under $G_{\mathbf Q}$ by a quadratic sign and are nonzero on $D_3(1)$.

For full residual image no such character exists. The trace-zero module is irreducible: the upper transvection has fixed line $\mathbf F_3 E_{12}$ there, every nonzero stable space contains this fixed line, and its conjugates span the three dimensions. A last nonzero layer would have a one-dimensional quotient, impossible.

For nonsplit residual image, decompose
$$
                    \mathfrak{sl}_2(\mathbf F_3)
                             =\mathbf F_3 i\oplus T
$$
as in §1. The plane $T$ is irreducible, since the rotation $1+i$ acts by multiplication by $i$ on $T\simeq\mathbf F_9$. All layer representations are semisimple because the residual group has order 16. The space $W_1$ cannot be zero. Indeed the projective image modulo nine is transitive on the twelve lines by primitive transitivity, hence has nonzero elementary three-kernel. Its derived group contains that kernel, since the kernel has no trivial constituents. Further, any element of the derived group reducing to a scalar modulo three can, if necessary, be squared to give the same nonzero direction with identity reduction, by determinant one. Thus $W_1$ contains the indicated projective kernel directions.

If $W_1$ contains $\mathbf F_3 i$, cubing from layer $k$ to $k+1$ preserves its coefficient and supplies the same line at every subsequent layer. If $W_1=T$, brackets $[T,T]$ span $\mathbf F_3 i$ and commutators in $D_3(1)$ supply it in $W_2$. For example take $\sigma$ and $i\sigma$ with $\sigma$ field conjugation. Cubing again propagates it. Thus every such character vanishes on $D_3(2)$: in a last nonzero layer of index at least two it would vanish on the tangent line by these cubes or commutators, and on $T$ by irreducibility. It follows that the only possibility is the tangent character of §1, up to scalar, with sign $\varepsilon_3$. Indeed on $W_1$ the line has multiplicity one and the residual derived group has order four. Its realization by (2) restricts to this same character on the derived group.

## 3. Eliminating the possible mixed cubic character

We may split off all primes above 37 and all full special-linear factors at odd primes at least five, at infinite level, using [large-tower independence](R2119-all-large-division-towers-are-independent-of-the-complete-complement-over-the-abelian-closure.md) and [small residual separation](R2119-simultaneous-separation-of-the-complete-dyadic-tower-and-every-odd-residual-level.md). Retain the complete dyadic group and for now only the residual groups at $5,7,11$ which are not full. Their derived image $Y$ is the independent product by the small residual theorem. We show that adjoining the full three-tower still gives $Y\times D_3$ over $A$.

Any Goursat common quotient of $D_3$ and $Y$ is a quotient of $D_3(1)$, since the independent product is already known modulo three. Indeed every element of $Y$ occurs with identity residual three-coordinate. A nontrivial such quotient has a character of order three. Its character space, viewed on $Y$, is a sum of conjugation signs: the only possible directions are the binary rotation, the norm-one characters at $t=5,11$ for nonsplit groups there, and the $S_4/V_4$ coordinates of linear $S_4$ groups at $t=5,11$. This uses the pro-two kernel on the dyadic side. Projection by the elementary two-group of signs gives a nonzero eigencharacter in the common space.

By §2 the residual group at three is nonsplit and every contributing direction has sign $\varepsilon_3$. A projective $S_4$ at 5 cannot contribute since its sign is real. Here are all remaining odd alternatives, with geometric index and elliptic counts.

* A nonsplit factor at 11 or a linear $S_4$ factor at 11 cannot occur together with the nonsplit group at 3, even before imposing any relation. The determinant-one projective groups at the two primes are $V_4\subset A_4$ and, at 11, the dihedral group of order 12 or $A_4$. Their product has index $3\cdot55=165$, cusp width 33 and five cusps. There are no order-three elliptic fixed cosets because of the group at 3. At 3 there are three fixed cosets of the elliptic involution, at 11 there are seven or three respectively by the involution count and centralizer order 12. Thus the genera are respectively $1+165/12-21/4-5/2=7$ and $1+165/12-9/4-5/2=10$.
* For the nonsplit factor at 5 the required equality $\varepsilon_5=\varepsilon_3$ suffices. Inside $A_4\times\mathrm{PSL}_2(\mathbf F_5)$ the geometric subgroup is the equal-sign product of $V_4$ and a dihedral group of order six. Each sign is surjective there: the rotation subgroups have orders two and three. The subgroup has order 12 and index 60. The cusp width is 15 and there are four cusps. There are no order-three fixed cosets. An elliptic involution must be exterior at 5 and then at 3. There are two such involutions at 3 and three at 5, with centralizer orders four and four. Hence $e_2=2\cdot3\cdot4\cdot4/12=8$ and the genus is $1+60/12-8/4-4/2=2$.

In each calculation the width follows because neither subgroup contains a nonidentity unipotent at its residue prime. The equal-sign condition allows all determinants since the two geometric signs are surjective. These fixed modular curves are excluded by Faltings and Serre's open image theorem as in the small residual theorem.

The sole remaining direction would be the binary rotation. Equality of the characters on $G_A$ with the common sign $\delta=\varepsilon_3$ implies equality up to inversion over the common quadratic field: their difference there factors through an abelian quotient of $G_{\mathbf Q}$ while conjugation negates it. Thus the splitting field in §1 would equal $\mathbf Q(E[2])$, which was disproved there. This finishes the separation of the complete three-tower.

## 4. Passing to every power

At each remaining nonfull prime $t=5,7,11$ the higher kernel is pro-$t$. All other remaining groups have finite quotients of order prime to $t$: both complete towers at 2 and 3 and all remaining residual derived groups have orders supported on 2 and 3 at each finite level, with only the respective different higher primes added on passage to powers. As in §3 a common quotient would be a quotient of the pro-$t$ kernel, hence trivial. Splitting off these primes successively and restoring the previously separated factors proves (1) by finite projection and compactness. The field on the left contains $A$ by the Weil pairing and Kronecker–Weber.
