# Every exact local conductor in the original Mordell division tower

In the [three-term descent theorem](R2119-a-three-term-descent-and-the-exact-first-ray-conductor-of-the-original-eisenstein-comparison.md) let $p>37$ be the actual coefficient with rotation field $M=\mathbf Q(\sqrt{-3})$ and a specified comparison $E[p]\simeq A_d[p]$, $A_z:y^2=x^3+z$. Use its notation $n=p+1$, $T=p^2-1$, $c=-1728d^2/\Delta_E$, $D=\mathbf Q(\mathbf P A_1[p])$, $L_t=M(A_1[p],A_c[p^t])$, and $K_t=L_t([p^t]^{-1}W_t)$. The points $W_t\in A_c(D)$ are the compatible integral lifts of the selected character component of the descended sum of three actual neighbors. At a place over $p$ their good formal parameters have absolute valuation $1/n$. Over $L_t$ the translations are the full $\mathcal O_M/p^t$, the extensions are unramified away from $p$, and every prime over a denominator pole splits. These inputs hold for every rational $c$ arising in the specified comparison and for both signs. The same local argument also applies to the explicitly marked fixed $A_4$ reference.

**Theorem.** At any place $w\mid p$ of $L_t$, every character of $\operatorname{Gal}(K_t/L_t)$ of exact order $p^j$, $1\le j\le t$, has the local Artin conductor exponent
$$
               a_j=p^{2j-2}(p^2-p+2).                                   \tag{1}
$$
The jumps in the upper numbering are exactly $b_j=a_j-1$. Local reciprocity induces an isomorphism
$$
 U_w^{b_j}/U_w^{b_j+1}\ \xrightarrow{\ \sim\ }\
           p^{j-1}(\mathcal O_M/p^t)\big/p^j(\mathcal O_M/p^t)          \tag{2}
$$
at each individual $w\mid p$ and for every $j$. In particular the fixed *rational* modulus $p\mathcal O_{L_t}$ suffices at every $t$. More precisely, set $\mathfrak m_t=\prod_{w\mid p}\mathfrak p_w^{a_t}$. The original curve requires
$$
 \operatorname{Cl}_{\mathfrak m_t}(L_t)\big/
       \langle[\mathfrak Q]: v_q(j(E))<0,\ \mathfrak Q\mid q\rangle
       \ \twoheadrightarrow\ \mathcal O_M/p^t.                           \tag{3}
$$
The maps from the indicated local unit filtrations onto the successive layers are those of (2), and $a_t<e((L_t)_w/\mathbf Q_p)$. Thus (3) gives a quotient of the ray group of modulus $p$ as well. A relation killing any nonzero individual digit in (2) in the corresponding ray quotient modulo the higher unit layer and the true pole classes rules out this comparison. Formula (1) is independent of the unknown $E,d,c$; the ray group and the set of primes killed in (3) retain their indicated dependence.

## 1. The two local discriminants

Complete at the chosen $p$-adic place and write $m=M_p$, $D_0=D_{w\cap D}$, $l_t=(L_t)_w$, and $k_t$ for the corresponding completion of $K_t$. The first-layer theorem gives $12\mid v_p c$, $D_0/m$ cyclic totally tamely ramified of degree $n$, and $k_t/l_t$ totally ramified of degree $p^{2t}$. The residue of a rational $p$-adic unit in $\mathbf F_p^\times$ is a sixth power in $\mathbf F_{p^2}^\times$, since $6\mid n$. Hensel lifting and the valuation of $c$ give $c\in m^{\times6}$. Thus $A_c\simeq A_1$ already over $m$ and $l_t=m(A_1[p^t])$. The residue field of $m$ has $p^2$ elements.

We compute the ramification and different of this torsion field directly. Use a good parameter and write $[p](X)$ for its multiplication series. The curve is good supersingular over the unramified $m$. Its series has linear coefficient $p$, all coefficients at $1<i<p^2$ divisible by $p$, and a unit coefficient at $p^2$. All nonzero $p$-torsion formal parameters have absolute valuation $1/T$ by its Newton polygon. If a formal point has depth $0<v<1$, each $p$-preimage has depth $v/p^2$: in the multiplication formula the terms with coefficients divisible by $p$ have valuation greater than one, and among the remaining terms degree $p^2$ is uniquely minimal. Thus a primitive $p^t$-torsion parameter $x_t$ has valuation $1/e_t$, with
$$
                  e_t=T p^{2t-2}.
$$
The point generates the rank-one $\mathcal O_M/p^t$ module of $p^t$-torsion since $p$ is inert. Every CM endomorphism is defined over $m$, so adjoining this point gives the full $l_t$; the parameter and the point give the same complete local field by the good formal coordinates. There are precisely $e_t$ primitive points and the depth forces an extension of ramification index at least $e_t$. Consequently $l_t/m$ is totally ramified of degree $e_t$, its Galois group realizes all $(\mathcal O_M/p^t)^\times$, and $x_t$ is a uniformizer. Equivalently its minimal polynomial is the Weierstrass polynomial of $[p^t](X)/[p^{t-1}](X)$: this quotient is the integral series $([p](Y)/Y)|_{Y=[p^{t-1}](X)}$, with precisely those primitive zeros and unit leading reduction in degree $e_t$.

For a Weierstrass series and its prepared monic polynomial, at any zero the derivatives differ by a unit. The identity for pullback of an invariant differential gives $[p^t]'(z)=p^t$ times a unit at every point of the formal disk. The derivative of the quotient at $x_t$ is $[p^t]'(x_t)/[p^{t-1}](x_t)$, whose denominator is a primitive $p$-torsion parameter. The uniformizer generates the integer ring in this totally ramified extension. Thus the exponent of the different of $l_t/m$ in $l_t$ is
$$
                      (tT-1)p^{2t-2}.
$$
Subtract $e(l_t/D_0)(n-1)$ for the tame subextension. Since the residue degrees are one, the exponent in $D_0$ of the *discriminant* of $l_t/D_0$ is
$$
        d_t=\big(tT-1-p(p-1)\big)p^{2t-2}.                              \tag{4}
$$

For the second discriminant, fix $W=W_t$, and take a $p^j$-preimage $Q_j$ of $W$, for $1\le j\le t$. Its good parameter has valuation $1/(np^{2j})$. It is a uniformizer of $D_0(Q_j)$, which is totally ramified of degree $p^{2j}$ over $D_0$: that denominator supplies the lower bound and there are $p^{2j}$ geometric preimages. Its Eisenstein polynomial is the Weierstrass polynomial of $[p^j](X)-z(W)$ (using the formal parameter $z$). Its derivative at $Q_j$ has valuation $jnp^{2j}$ in the extension by the same invariant-differential identity. Thus its local discriminant exponent over $D_0$ is
$$
              \mathfrak a(j)=jnp^{2j},\qquad \mathfrak a(0)=0.          \tag{5}
$$
This calculation concerns an actual preimage field, which need not be Galois. Total ramification and the uniformizer calculation justify using the minimal polynomial derivative in (4) and (5).

## 2. Primitive translation characters at their own level

Consider the permutation representation for the $p^t$-preimages of $W_t$ over $D_0$. Its Artin conductor exponent is $\mathfrak a(t)$ by the conductor–discriminant formula for the permutation character. Multiplication by $p$ gives the equivariant partition into preimages of $p^{t-1}$-division points of the same $W_t$, and hence a subrepresentation of exponent $\mathfrak a(t-1)$ by (5). For these identities, and the induction formula used below, see [Serre, *Local Fields*, Chapter VI, §3](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Serre-Local.pdf); induction of a one-dimensional character from a totally ramified extension contributes its conductor exponent plus the relative discriminant exponent.

Let $A=(\mathcal O_M/p^t,+)$ and $U=\operatorname{Gal}(l_t/D_0)$. On the division torsor the group over $D_0$ is the full affine group $A\rtimes U$: after choosing one point we have an injection in this group with full translation kernel and full projection to $U$. On the translations $U$ acts by actual CM multiplication; its reduction modulo $p$ on the torsion of $A_1$ is $\mathbf F_p^\times$, and it contains the entire principal subgroup. Indeed $D_0$ is the projective field at the first layer, and all CM units occur as proved above. Fourier decomposition on the translations parametrizes the constituents by additive characters; the complement of the preceding subrepresentation consists of exactly the characters of order $p^t$. They correspond to units of $\mathcal O_M/p^t$ using the trace pairing, which is perfect since $p$ is unramified. Consequently $U$ acts freely on their labels. It has index $n$ in the full unit group, giving precisely $n$ orbits. Each such constituent is induced from a primitive additive character of $A$ over $l_t$; the stabilizer in $U$ is trivial, so no extra little-group character intervenes.

All these primitive additive characters have a common conductor exponent $a_t$ over $l_t$. To see this without an assumption of transitivity on all primitive characters, use that each ramification group for $k_t/l_t$ is invariant under the full local $\operatorname{Gal}(k_t/m)$. Here the three-term theorem gives normality over $m$ and multiplication on $A$ by $\eta_t=\lambda_{c,p^t}\chi^{-1}$, whose restriction to inertia modulo $p$ has order $T/3>p-1$. A lift of such a nonscalar residue element generates $\mathcal O_p$ over $\mathbf Z_p$ (reduce modulo $p$ and apply Nakayama). Every ramification subgroup of $A$ is thus an $\mathcal O_M/p^t$-submodule, necessarily $p^i A$. An additive character of order $p^t$ is nontrivial on every nonzero one of these submodules. This proves equality of conductors even if individual global CM character orbits differ.

Subtracting the two permutation conductors and using the induction formula and (4) now gives
$$
 \mathfrak a(t)-\mathfrak a(t-1)=n(d_t+a_t),\qquad
 a_t=t p^{2t}-(t-1)p^{2t-2}-d_t=(p^2-p+2)p^{2t-2}.
$$
In particular the maximal conductor is strictly smaller than the absolute ramification index $e_t$. At $t=1$ its last upper break agrees with the independent uniformizer calculation $p^2-p+1$.

## 3. Restriction of lower-order characters and the global modulus

Let $1\le j<t$. The minimum Artin conductor exponent of a nontrivial character of $l_t/l_j$ over $l_j$ is at least $p^{2j}$. Indeed its Galois automorphisms on a primitive $p^t$-torsion point are multiplications by $u\equiv1\bmod p^j$. For a nonidentity automorphism, subtracting the point gives torsion of order at most $p^{t-j}$. The difference of its parameter and that of the original point has integer valuation at least $p^{2j}$ in $l_t$: this follows from the formal group law and the torsion depth calculated in §1. Equality is attained when $v_p(u-1)=j$. The primitive torsion parameter is a uniformizer of $l_t$, so the whole group is still present at lower index $p^{2j}-1$. Its first upper and lower jumps coincide, proving the stated bound.

At level $j$ take a primitive character $\xi$ of the translation group $k_j/l_j$, inflated to the local absolute Galois group of $l_j$. Its conductor there is $a_j$ by §2. Since $p>2$, $a_j<p^{2j}$. For every nontrivial character $\tau$ of the abelian extension $l_t/l_j$ we have
$$
                           a(\xi\tau)=a(\tau);
$$
the character of smaller break is trivial on the last ramification subgroup seen by the character of larger break. Induce the restriction of $\xi$ from $l_t$ to $l_j$. The induced representation is the direct sum of $\xi\tau$ over all these characters including the trivial one. In the induction formula the discriminant contribution for $l_t/l_j$ is exactly $\sum_{\tau\ne1}a(\tau)$, by the abelian conductor–discriminant formula. On cancellation we obtain
$$
                         a_{l_t}(\xi|_{G_{l_t}})=a_j .
$$
Compatibility of $W_t,W_j$ modulo $p^j$ identifies the quotient of the translations of $k_t/l_t$ by $p^jA$ with the base change of $k_j/l_j$, with full residual order. This uses the previously proved full translations after abelian base change, or the already known order of the translation group $A$ at level $t$. Every character of order $p^j$ at level $t$ arises by exactly this restriction. Formula (1) follows for all $j$.

Local reciprocity identifies the upper filtration with images of the principal units. The strictly increasing $a_j$ and the description $G^u=p^iA$ show that at $b_j$ the image is $p^{j-1}A$, and at $b_j+1$ it is $p^jA$. The residue field of $l_t$ has exactly $p^2$ elements by §1, so the indicated surjection of successive graded pieces is an isomorphism. This proves (2) at every $w$. All other places are unramified and all genuine denominator prime classes map to zero, as in the three-term theorem. The Artin map yields (3).

In particular, to use the single-place digit test at level $j$, view a local unit in $U_w^{b_j}$ as an idele with all other components one. If the image of a nonzero digit in $U_w^{b_j}/U_w^{b_j+1}$ belongs in the global ray group to the subgroup generated by the true poles and the local $U_w^{b_j+1}$, then (2)–(3) are incompatible. One may also include $p^j$ multiples of global ray classes, or such higher units at any other prime over $p$, since their images lie in $p^jA$. Contributions from several *nonzero* digits at the same level can cancel; the theorem does not choose a favorable place after seeing a relation. All these necessary tests use the fixed fields and ray groups at a specified input $p,c,S,t$ without computing $W_t$.

The ordinary-class construction and this conductor calculation have different inputs at their endpoints. The conductor formula applies also when $c$ is $4$ up to a sixth power in $M$, and does not require a distinct Kummer translation character.

## 4. Which denominator prime classes can enter the test?

Let $q\ge5$, $q\ne p$, and $w$ a prime of $L_t$ over a chosen prime of $M$ above $q$. The relative Kummer extension is unramified there even if $A_c$ was originally bad at $q$. Its Frobenius translation is fixed under the action of the entire decomposition group at $w$ in $\operatorname{Gal}(L_t/M)$. Indeed choose decomposition-group lifts to the normal extension; the relative extension is abelian unramified locally, and conjugation on its Frobenius by any lift acts trivially on its residue-field Galois quotient. Equivalently the ideal class of $w$ is fixed and the Artin map is equivariant. If any element of this decomposition group has nonidentity residual $\eta_1$ the difference from one is invertible also modulo $p^t$. Consequently the prime splits in the relative Kummer extension at **all** levels, independently of whether it is a true pole.

In particular this applies whenever $6\nmid v_q c$. The characters of $A_1[p]$ and $\chi$ are unramified at $q$, while the restriction of $\kappa_{c,6}$ to inertia has nontrivial order dividing six, giving the required element by (5) of the three-term theorem. Thus every class over every such prime may also be deleted in (3), or in the ordinary class-group quotient obtained after adjoining a comparison division tower. This includes the entire variable bad support of $A_c$ outside $2,3,p$. Conversely, if all true poles have $6\nmid v_q c$, their deletion provides no additional information on any of these translation quotients. The requirement that a quotient with the specified local ramification exist remains in force.

Here is a sharper direct formulation when $\Delta_E=-3s^2$ and $E[2p]\simeq A_d[2p]$. Set $z=c_6(E)/(72s)$ and take the actual $\delta$ with $[24d/s]=[z+\delta]$ modulo rational cubes. Then $c=(24d/s)^2$. A denominator prime $q\ge5$ is a pole of $z$ and $v_q(c)=2v_q(z)\bmod6$ since $j(E)=1728(1-z^2)$. Therefore every $q$ with $3\nmid v_q(z)$ splits automatically in the relative Kummer extension. Every prime at which $z+\delta$ has **positive** nontriple valuation splits automatically too.

At a split $q$ of $M$ that is a true pole and has $6\mid v_qc$, the residual decomposition character can be one only if $q$ splits completely in $L_1$. In fact the Tate two-torsion has a rational nonzero point over $\mathbf Q_q$, even after quadratic twisting. Its determinant-sign field is locally split since the discriminant has sign $M$. A subgroup of $A_3$ fixing one of three points is trivial. Thus $A_d[2]$ is locally split and $d$ is a cube in $\mathbf Q_q^\times$. Its sextic CM twist relative to $A_1$ on $p$-torsion is at most quadratic, including possible ramified quadratic twist. The original local Tate representation has a Frobenius with both diagonal entries $\pm1$ modulo $p$: being in the rotation Cartan at a split $q$, it fixes a primitive line and is scalar, so $q=1\bmod p$. Therefore $\lambda_{1,p}(\operatorname{Fr}_q)=\pm1$ on the good $A_1$ and $\chi(\operatorname{Fr}_q)=1$. Because $c$ is a square, its unramified $\kappa_{c,6}(\operatorname{Fr}_q)$ belongs to $\mu_3$. The condition $\eta_1(\operatorname{Fr}_q)=1$ forces both factors individually one. This says that $q$ splits in $M(A_1[p],\sqrt[6]c)=L_1$. The field equality follows from $\lambda_{c,p}=\lambda_{1,p}\kappa_{c,6}^{-1}$ and the faithful CM action of $\mu_6$ modulo $p$. Writing the CM Frobenius of $A_1$ as $\pi=1+p\beta$ in $\mathcal O_M$ now gives $\sqrt q=|\pi|\ge p-1$: $\pi\ne1$ and $|\beta|\ge1$. If these splitting conditions fail, the pole already maps to zero for the preceding decomposition-group reason. At an inert good pole $\chi$ is trivial on the rational uniformizer and $\lambda_{1,p}(\operatorname{Fr}_{q^2})=-q=1\bmod p$ by trace zero and the genuine Tate congruence. Also every rational unit at an inert $q$ is a sixth power over $M_q$, so this argument does not automatically remove an inert good pole at the residual level. It remains subject to the original full marked test.
