# The full reverse-centre multiplicity and two classical critical values for the original elliptic-unit resolvent

**Status: proved intermediate result for the original curves and usual Kummer conditions.** The multiplicity bound and finite comparison below do not establish the required upper valuation bound on infinitely many study primes.

Let $K=\mathbb Q(i)$, $E_d:y^2=x^3-d^2x$, and $d=137$ or $219$. Take a sufficiently large rational prime $p=\pi\bar\pi$ of good ordinary reduction, with the primary generator $\pi$ connected at the fixed embedding and $\bar\pi$ a unit. Keep the original tame modulus $f=d(1-i)^3$, the same Néron periods, the connected Katz measure $\mathcal K_d$, the CM characters $\psi=\psi_d,\psi^*=\psi_d^c$, and $\delta=(p/d)$ of [the marked reverse-branch formula](R57-one-hundred-fifty-fifth-supplement-the-reverse-katz-derivative-on-the-original-robert-function.md). Write $W=\widehat{\mathbb Z_p^{\rm ur}}$ and $s_d=\operatorname{corank}_{\mathbb Z_p}\Sha(E_d/\mathbb Q)[p^\infty]$. All local valuations satisfy $v(p)=1$.

For $c=1+p$, let $\omega$ denote Teichmüller lifting and $\langle a\rangle=a/\omega(a)$. Define an actual two-variable series $F_d\in W[[X,Z]]$ by the Mellin coordinates
$$
 F_d(c^k-1,c^{\,k+b-1}-1)
 =\mathcal K_d\big(\omega(\psi^*)\langle\psi\rangle^k
                                 \langle\psi^*\rangle^b\big),\qquad k,b\in\mathbb Z_p.
 \tag{1}
$$
The reverse arithmetic point $\psi^*$ is $(k,b)=(0,1)$, the origin of these coordinates; the finite character $\omega(\psi^*)$ is $(k,b)=(0,0)$. Then
$$
 F_d\in (X,Z)^{1+s_d}W[[X,Z]],\qquad
 F_d=Z\,G_d,\quad G_d\in(X,Z)^{s_d}W[[X,Z]].                                \tag{2}
$$
These are multiplicities in the complete two-variable series, with the original tame character fixed. In particular all its values on $pW\times pW$ belong to $p^{1+s_d}W$. No condition on a height regulator or on finiteness of a Tate–Shafarevich group is used.

Set $u=p-1$, and for $1\le l\le t$ use the classical characters and the actual Katz values
$$
 \epsilon_{tl}=\psi^{tu}(\psi^*)^{1-lu},\qquad E_{tl,d}=\mathcal K_d(\epsilon_{tl}).
 \tag{3}
$$
For $t>l$ these values are nonzero in characteristic zero and $v(E_{tl,d})\ge1+s_d$. In particular a single such value with valuation at most two implies finiteness of the usual original primary group. The two low-weight members $E_{21,d}$ and $E_{32,d}$ also recover the entire original one-layer logarithmic resolvent to its finiteness threshold. Let $z_0=c^{-1}-1$, $z_1=c^u-1$, and put
$$
 R_{p,d}=\sum_{a=1}^{p-1}\omega(a)^{-1}\log_p g_d(aS_1),\quad
 S_1=\Omega/\bar\pi,\quad
 H_{p,d}=\frac{\delta\langle\bar f\rangle}{4\bar f}
                     \left(1-\frac{\delta}{\pi\langle\bar\pi\rangle}\right).
$$
Here $g_d$ is the same normalized product of $x$ evaluated at all original signed dyadic lifts. With $B_d(0)=H_{p,d}R_{p,d}$ as in [the one-layer resolvent](R57-one-hundred-fifty-seventh-supplement-primitive-finite-characters-and-the-first-layer-valuation.md), one has
$$
 R_{p,d}\equiv
 H_{p,d}^{-1}\frac{z_0}{z_1}\big(3E_{21,d}-2E_{32,d}\big)
 \pmod{p^4W}.                                                                 \tag{4}
$$
In particular $v(R_{p,d})\le3$ is equivalent to $v(3E_{21,d}-2E_{32,d})\le2$. This is a congruence between the complete marked logarithmic sum and classical values at two weights, with no new auxiliary conductor.

## The actual component of the equivariant Fitting ideal

Write $\mathfrak p=(\pi)$, $\mathfrak p^*=(\bar\pi)$, $L=K(E_d[p])$, $L_\infty=K(E_d[p^\infty])$, and $\mathcal G=\operatorname{Gal}(L_\infty/K)=\Delta\times\Gamma$. Here $\Delta$ is the finite Teichmüller part and $\Gamma\simeq\mathbb Z_p^2$. Indeed, at $\mathfrak p$ inertia is trivial on the étale character $\psi^*$, while the product $\psi\psi^*$ is the cyclotomic character and the local inertia maps onto $\mathbb Z_p^\times$. At $\mathfrak p^*$ the roles reverse. Thus the pair of characters has full image in $(\mathbb Z_p^\times)^2$. The pro-$p$ part is the compositum of the two $\mathbb Z_p$-extensions of this imaginary quadratic field, as in [Agboola–Howard, §2.1](https://aif.centre-mersenne.org/item/10.5802/aif.2206.pdf). Let $\chi=\omega(\psi^*)|_\Delta$ and use the idempotent
$$
 e_\chi=|\Delta|^{-1}\sum_{\sigma\in\Delta}\chi(\sigma)^{-1}\sigma .
$$
Thus $\sigma e_\chi=\chi(\sigma)e_\chi$. Take $S=\{\mathfrak p\}$, $\Sigma$ the primes dividing $fp$, and let $X_S$ be the Galois group of the maximal abelian pro-$p$ extension of $L_\infty$ unramified outside $S$. Put $X_\chi=e_\chi X_S$ and $\Lambda=\mathbb Z_p[[\Gamma]]$.

[Kataoka, *Fitting ideals in two-variable equivariant Iwasawa theory and an application*, Tokyo J. Math. 45 (2022), Theorem 1.3, Definitions 2.6 and 2.14, Remark 2.15 and Corollary 5.3](https://arxiv.org/pdf/2008.02967), gives the Fitting ideal of $X_S$ over $\mathbb Z_p[[\mathcal G]]$ as $\mathcal L_{\Sigma,S}\operatorname{Fitt}^{[1]}(Z^0_{\Sigma\setminus S})$. The auxiliary module is the augmentation kernel from $\bigoplus_{v\in\Sigma\setminus S}\mathbb Z_p[[\mathcal G/\mathcal G_v]]$ to the trivial $\mathbb Z_p$. We can discard this factor here for an exact local reason. At $\mathfrak p^*$, inertia maps onto the Teichmüller units through $\chi$. At each odd $v\mid d$, the finite norm-quadratic part of $\psi^*$ is nontrivial on inertia. If the rational divisor of $d$ is split, its local norm character restricts to the quadratic residue character on the corresponding residue field. If inert, the finite-field norm maps onto the multiplicative group of the rational residue field, giving the same nontriviality. At the dyadic prime the primary-generator rule has the faithful $\mu_4$-character on $(\mathcal O/(1+i)^3)^\times$; the norm-quadratic character of odd modulus is unramified there. These old inertia images retain their nontrivial prime-to-$p$ parts on $E_d[\mathfrak p^*]$. In the abelian group $\Delta\times\Gamma$, a closed decomposition subgroup contains the prime-to-$p$ component of each of its elements, by taking powers that tend to zero on the pro-$p$ component and act identically on $\Delta$. Since the order of $\Delta$ is prime to $p$, $e_\chi$ kills every indicated permutation module and the trivial module. It kills their augmentation kernel as well. The shifted Fitting ideal of zero is the unit ideal, and the shifted presentation commutes with this direct-factor projection.

The remaining $\mathcal L_{\Sigma,S}$ is the push of the Katz measure at modulus $f$ by Kataoka's Theorem 2.13 and Remark 2.15(1); in Definition 2.14(1) the product over $S\setminus\{\mathfrak p\}$ is empty. The old deleted primes are precisely the old conductor primes. In this odd branch the old character is ramified at each, as just checked. The choice of the Néron Katz measure in (1) uses the local Frobenius convention $\epsilon(\operatorname{Fr}_{\mathfrak a})=\epsilon(\mathfrak a)$ used in that interpolation measure. Changing the ray-period generator to the original Néron frame multiplies the Mellin series by a unit: the tame scaling has its two Gaussian embeddings in $\mathbb Z_p^\times$, and a change of integral Igusa frame is an automorphism of $\widehat{\mathbb G}_m$, again a $\mathbb Z_p^\times$-scalar. Weight powers of these fixed units on the fixed Teichmüller branch are group-like factors times constant units. The fixed sign/first-unit translation specified in the reverse-branch formula has the same property. Hence the resulting principal ideal in $W[[\Gamma]]$ is the ideal of the series in (1), with the corresponding integral change to its displayed coordinates. No separate analytic Euler factor at the noninterpolating arithmetic point has been divided out. In particular the valuation $-1$ of the local coefficient inside $H_{p,d}$ is retained in (4).

## Specialization at the reverse arithmetic character

The proof of Kataoka's Corollary 5.3 records $\operatorname{pd}_\Lambda X_S\le1$ (its reference is Proposition 5.15 of his paper on Fitting invariants). The torsion module $X_\chi$ is a direct summand and has a square finite free presentation over the local domain $\Lambda$. Its determinant generates its ordinary zeroth Fitting ideal. This use of a square presentation avoids a specialization claim for the characteristic ideals of arbitrary torsion modules.

Write $A=E_d[\mathfrak p^{*\infty}]$. The usual group $\operatorname{Sel}(K,A)$ has corank $2+s_d$: $i$ interchanges the rational plus and minus Mordell–Weil spaces, conjugation interchanges the two Gaussian Tate–Shafarevich summands, and odd descent identifies the invariants with the rational primary group. The usual local image at $\mathfrak p^*$ has corank one by the local Kummer sequence at good reduction and the connected CM direction there. The subgroup of usual classes with zero localization at $\mathfrak p^*$ consequently has corank at least $1+s_d$.

Restriction embeds this subgroup in $\operatorname{Hom}_{\rm cont,\mathcal G}(X_S,A)$. To see the kernel assertion, $\mathcal G$ is abelian and has a central element whose action on $A$ differs from the identity by a unit; the corresponding central action on group cohomology gives $H^1(\mathcal G,A)=0$. Over $L_\infty$ the coefficients become trivial, so each restricted class is a homomorphism. It vanishes locally at $\mathfrak p^*$ and is unramified at every other prime outside $\mathfrak p$. Indeed for $v\nmid p$ the finite local Kummer image in $H^1(K_v,A)$ is zero since $E_d(K_v)\otimes\mathbb Q_p/\mathbb Z_p=0$. Unramifiedness alone suffices here. The resulting abelian pro-$p$ homomorphism factors through $X_S$. Its equivariance uses the actual character $\psi^*$ on the target. This agrees with [Agboola, Compositio Math. 143 (2007), §1.3, Theorem 3.1, (3.1)](https://web.math.ucsb.edu/~agboola/papers/bisi_compositio_2007.pdf), which identifies the dual full-tower restricted group with $X(L_\infty)(\psi^{*-1})$.

Consequently specialization of $X_\chi$ by $\Gamma\xrightarrow{\langle\psi^*\rangle}\mathbb Z_p^\times$ has $\mathbb Z_p$-rank at least $1+s_d$: its continuous homomorphisms to $\mathbb Q_p/\mathbb Z_p$ are exactly the equivariant homomorphisms above after choosing the CM coordinate on $A$. In the completed rational local ring at this arithmetic point, row and column operations split off an invertible block of the specialization rank. The complementary square block has size at least $1+s_d$ and every one of its entries belongs to the maximal ideal. Its determinant has total order at least $1+s_d$. In the integral coordinates of (1) the maximal ideal after inverting $p$ and completing is $(X,Z)$. Indeed the two pro-$p$ characters give a basis, $c$ generates $1+p\mathbb Z_p$, and the shift by the value of $\psi^*$ and the replacement of the second exponent by $k+b-1$ are invertible integral changes of power series variables. Vanishing of each coefficient of total degree less than $1+s_d$ over the fraction field gives its exact vanishing already in $W$. This proves the first assertion of (2).

## The critical divisor and the two-point comparison

[Agboola–Howard, Ann. Inst. Fourier 56 (2006), Theorem 2.1.4(2) and Corollary 2.1.5](https://aif.centre-mersenne.org/item/10.5802/aif.2206.pdf#page=19) treat the $\mathfrak p$-measure with precisely $e_{\omega(\psi^*)}$, followed by the twist by $\langle\psi^*\rangle$ and push to the anticyclotomic extension. The push is identically zero when the sign of $E_d/\mathbb Q$ is $+1$, as for both original curves. In (1) the character on $k+b=1$ is exactly $\psi^*(\langle\psi\rangle/\langle\psi^*\rangle)^k$; the varying quotient generates the anticyclotomic weight variable up to a unit since $p>2$. Thus $F_d(X,0)=0$, and $Z$ divides the integral series. Total degree now gives the second assertion of (2).

The exponents in (3) realize this same Teichmüller branch since $u=p-1$. They satisfy Katz's classical range $0\le lu-1<tu$. At $t=l$ the values vanish on the critical divisor. At $t>l$ the Euler product for $L(\epsilon_{tl}^{-1},0)$ converges absolutely to a nonzero number since $(1+(t-l)u)/2>1$. Its two ordinary factors are $1-\epsilon_{tl}(\mathfrak p)/p$ and $1-\epsilon_{tl}(\mathfrak p^*)^{-1}$, with their subtracted terms having valuations $tu-1$ and $lu-1$ respectively. Both factors are units. The old primes remain deleted, the local conductor at each prime above $p$ is zero in classical interpolation, and the archimedean gamma and period factors are nonzero. The exact numbers $E_{tl,d}$ in (3) retain all these factors. By (2), their valuations are at least $1+s_d$. The even parity of $s_d$ follows from the proved $p$-parity theorem for elliptic curves over $\mathbb Q$, the two rank-two Mordell–Weil groups and their positive signs, as in the one-layer resolvent. This proves the sufficient valuation test even when the observed value has valuation two.

For (4) take $x_t=c^{tu}-1$. The two points are $(x_2,z_1),(x_3,z_1)$, with $z_0,z_1$ of valuation one. The identities $z_0\equiv z_1\bmod p^2$ and $3x_2-2x_3\equiv0\bmod p^2$ follow from $u\equiv-1\bmod p$ and $c^a\equiv1+pa\bmod p^2$. For the integral power series $G_d$ the constant and the two linear terms therefore give
$$
 G_d(0,z_0)\equiv 3G_d(x_2,z_1)-2G_d(x_3,z_1)\pmod {p^2W}.
$$
All higher terms have valuation at least two at all three points. Multiplication by $z_0$ and the exact identity $B_d(0)=F_d(0,z_0)=H_{p,d}R_{p,d}$ prove (4), since $v(H_{p,d})=-1$. Neither absolute convergence at the off-diagonal weights nor the two-variable determinant supplies an upper bound at a varying prime. In particular, the identities here leave open whether infinitely many split $p$ give a value of valuation at most two for at least one of the two marked curves.
