# Two square classes of fixed cusp coefficients give an all-prime logarithmic depth for the genuine anticyclotomic CM Selmer group

Retain $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and the anticyclotomic degree-$7^{b-1}$ layers $K_b^-$ of the [fixed-layer theorem](2026-12-13-a-single-layer-supports-the-whole-usual-selmer-group-on-the-anticyclotomic-seven-adic-tower-at-density-one-of-the-original-ordinary-primes.md). There is a constant $A$ independent of $p$ such that for every sufficiently large split rational study prime $p$ **every** primitive central Fourier coefficient at depth
$$
                        b>5v_7(p^6-1)+A                                \tag{1}
$$
is a study unit. At every such $p$, including those where the reduction is anomalous at some auxiliary layer, all the ordinary Selmer groups at higher levels come by restriction from a layer with $b=O(\log p)$. The new uniformity concerns all values of $c=v_7(p^6-1)$. The finite set of excluded vertical primes does not increase with $c$.

## One old modular form

Write $L=7^c$ and use the fixed full prime-to-7 old level $M$ from the linked proof. There is a single weight-one form $B$ on the full old-level curve, over a fixed number field, whose evaluations after quotient by $\langle P'+tQ'\rangle$ give the tame sum in that proof. Indeed sum the transported old weight-one evaluations over the six fixed isogenies of degrees one or three, with the old lifts and differential factors specified there. The old isogeny and the cyclic group of order $L$ have coprime orders, so interchanging their quotient order gives the same old marking and normalized differential. The arguments $P',Q'$ only enter after $B$ is defined.

This is a holomorphic weight-one form at the cusps as well. For the old section it suffices to check a Tate curve with multiplier $q$ at an old marked point $z=\zeta q^\alpha$, $0\le\alpha<1$. The function with divisor $u^2[0]-[u]^*[0]$ is, up to a constant and a monomial, $\vartheta(z)^{u^2}/\vartheta(z^u)$ for the multiplicative Tate theta product. Its logarithmic derivative is a sum of logarithmic derivatives at $z,z^u$ and a constant. Reducing both exponents to $[0,1)$ by the theta translation formula, the product expansion has no negative $q$-powers. When an exponent is zero the corresponding unit coordinate differs from one, since the old point is nonzero of order coprime to $u$. All denominators in the fixed old cusp expansions are supported on a finite set. The fixed old isogeny translates have the same property by the Tate description of cyclic quotients. Equivalently $B$ extends to the Hodge bundle $\omega$ at a fixed compactified full level after inverting finitely many primes.

On the curve with full level $ML$ consider the holomorphic weight-one section
$$
 \mathcal H_{L,\xi}(A,P',Q')=
        \sum_{t\bmod L}\xi^t B\big(A/\langle P'+tQ'\rangle\big),        \tag{2}
$$
where the old frame is transported and the quotient differential has unit pullback. Each summand stays holomorphic at every cusp by the same Tate curve description. Outside the old finite set and 7 it is integral in every characteristic, since the isogenies are étale on smooth fibers and any differential scale at a cusp is a power of 7. On every geometric component of the full-level curve
$$
                  \deg\omega\le C_M L^3.                               \tag{3}
$$
For instance the pullback of the weight-twelve discriminant has degree the index over the $j$-line, which is bounded by $C_M|\mathrm{SL}_2(\mathbf Z/L)|$. The same bound holds in good reduction since the Hodge line bundle spreads over the base of full level.

## A finite set of coefficients detects every nonzero component at every level

Fix the geometric component, i.e. the Weil pairing of each of the two full frames. Take an old Tate frame $(\zeta_M^e,q^{1/M})$, with $e\in(\mathbf Z/M)^\times$ chosen for its pairing. Choose a new frame $(q^{1/L},\zeta_L^s)$, with $s$ a unit modulo $L$ chosen for its pairing. Sign conventions in the pairing may be absorbed in $e,s$. Put $\xi=\zeta_L^w$. The quotient at $t$ in (2) is a Tate curve of multiplier $q_t=q^{1/L}\zeta_L^{st}$ and the quotient map on the uniformizing multiplicative group is the identity. In the cusp parameter $Q=q^{1/(ML)}$, take
$$
            Q_t=\zeta_L^{st M^{-1}}Q,\qquad Q_t^M=q_t .
$$
The old target frame is $(\zeta_M^e,Q_t^L)$ since $Q_t^L=q^{1/M}$. Thus the expansion used for $B$ is one fixed series
$$
                 B_{e,l}(Z)=\sum_{k\ge0}a_{e,l,k} Z^k,\qquad
                              l=L\bmod M .
$$
It depends only on $e,l$: replacing $L$ by $L+M$ in the old second frame changes it by an integral power of the Tate multiplier. The local differential is the multiplicative one throughout. On (2) the coefficient of $Q^k$ is $L a_{e,l,k}$ if $w+skM^{-1}=0\bmod L$, and zero otherwise. More generally, keeping the component fixed, replace its new frame by $((q^{1/L})^h,\zeta_L^{s h^{-1}})$ for any $h\in(\mathbf Z/L)^\times$. Its line at $t$ now has multiplier $q^{1/L}\zeta_L^{s h^{-2}t}$. The coefficient is therefore $L a_{e,l,k}$ when
$$
                    w+s h^{-2}kM^{-1}=0\bmod L.                       \tag{4}
$$

For each of the finitely many triples $(e,l,\kappa)$ with $\kappa$ a nonzero square class mod 7, choose one $k$ of that class with $a_{e,l,k}\ne0$ if one exists. Suppose (2) is nonzero in characteristic zero on the given component. Its expansion at the cusp with $h=1$ is nonzero, so there is such a coefficient in the class of $-wM/s$ modulo 7. For the one fixed $k$ chosen for that class, (4) has a solution at *every* power $L$ of 7 having these data, since a unit square mod 7 is a square mod $7^c$. Exclude the finite set of primes at which any of the finitely many chosen nonzero old coefficients or their conjugates fails to be a unit, as well as the fixed old bad primes. The cusp expansion at the frame with this $h$ proves that (2) is nonzero after reduction on each component where it was nonzero in characteristic zero, for all $c$ simultaneously.

## The zero count and the local exceptional character

Beyond a fixed initial depth, the characteristic-zero nonvanishing of the full positive-sign central characters supplies a nonzero component occupied by the marked parents for each primitive $\xi$, as proved in the linked note. A missing primitive Fourier coefficient modulo $p$ would force (2) to vanish at $7^{b-2c}/6$ or more distinct reduced parents on that same component. This is where ordinary reduction and its endomorphism ring $\mathcal O_K$ are used. Together with (3) and the finite old-coefficient test this is impossible if $7^{b-2c}/6>C_M7^{3c}$. Increasing $A$ absorbs the fixed initial depth and the condition $b>2c+1$. This proves (1).

For the Selmer assertion write $p=\mathfrak p\bar{\mathfrak p}$, let $\pi$ generate $\mathfrak p$, let $s=v_7(p-1)$ and put
$$
 d_\mathfrak p=v_{\lambda}\big((\pi/\bar\pi)^6-1\big)-1 .
$$
The anticyclotomic Frobenius at $\mathfrak p$ is represented by $\pi/\bar\pi$ modulo the tame units. This formula is independent of the CM generator after taking its sixth power. A character of order $7^{b-1}$ therefore has order $7^{\max(b-1-d_\mathfrak p,0)}$ at that Frobenius. The same statement holds at the other study place with the ratio inverted. In the maximal one-place study division tower $K_b^-(E[\mathfrak p^\infty])$ inertia at $\mathfrak p$ surjects on the study-division Galois group by ordinary CM local reciprocity and fixes $K_b^-$. Adjust a Frobenius lift by inertia so that it acts trivially on all the one-sided study division points. Its image on $K_b^-$ remains Frobenius, so it belongs to the finite prime-to-$p$ part of the decomposition group. If $b-1>d_\mathfrak p+s$, the auxiliary character on this element has order greater than $7^s$ and cannot equal the tame cyclotomic character, whose order divides $p-1$. This rules out the local exceptional character in Lamplugh's Theorem 7.7 even at anomalous places. This use of local decomposition generalizes the corresponding [one-sided cutoff](2026-12-13-an-explicit-logarithmic-stabilization-depth-for-the-actual-class-groups-of-all-one-sided-cm-division-layers-and-the-two-original-characters-of-the-full-division-field.md).

One has $d_\mathfrak p=O(\log p)$: the nonzero algebraic integer $\pi^6-\bar\pi^6$ has absolute norm bounded by $4p^6$, while $\bar\pi$ is a $\lambda$-unit. Its nonvanishing follows from the different ideals $(\pi),(\bar\pi)$. Also $c,s=O(\log p)$. At all sufficiently large $p$, (1), this local cutoff and the usual CM main-conjecture argument of the linked proof kill both full primary Selmer components at all larger depths. Prime-to-$p$ descent gives the claimed stabilization including divisible parts.
