# The Cassels–Tate pairing for prime twists on the order-three Frobenius classes of the coefficient-225 curve

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and fix the rational points $P=(-6,3)$ and $Q=(6,21)$. There is a Chebotarev set $\mathcal P_{\rm CT}$ of rational primes of density $1/12$ with
$$
 q\equiv1\bmod 12,\qquad
 L(E^{(q)},1)\ne0,\qquad
 \Sha(E^{(q)}/\mathbf Q)[2^\infty]\simeq(\mathbf Z/2)^2.             \tag{1}
$$
Here $E^{(q)}$ is the quadratic twist. Both of the mod-two Kummer classes of $P,Q$ survive as Selmer classes on these twists. Their Cassels–Tate pairing is $1/2$. The set is disjoint from the set $\mathcal P_+$ of the [quadratic genus calculation](2026-12-10-quadratic-genus-characters-and-the-index-two-window-of-the-original-hankel-grid.md), where the mod-two Selmer group of the twist was zero.

Together these two sets have relative density $11/24$ in **every fixed invertible arithmetic progression contained in $q\equiv1\bmod 12$**. For the numerator ideal $J_m(L)$ of the original Hermite ratios of $E$ and $E_{5625}$, outside the finite exceptions of the ordinary comparison, one has
$$
 \begin{split}
 q\in\mathcal P_+\cup\mathcal P_{\rm CT},\quad 90\mid L,\quad
  (q-1)/(q-1,L)\ \text{even}
   \quad\Longrightarrow\quad
        v_{\mathfrak q}J_m(L)=0\quad(\mathfrak q\mid q,\ m\ge1).
 \end{split}                                                        \tag{2}
$$
In particular the test retains primes where the only available nontrivial tame character is quadratic. We give the governing group, its central sign and the dependence on the old local squareclasses.

## The governing extension for the two original points

Put $V=E[2]$. Write the Weil pairing $e:V\times V\to\mathbf F_2$ additively. Choose halves of the two points, giving cocycles $a,b:G_{\mathbf Q}\to V$. In the field $M=\mathbf Q(V,2^{-1}P,2^{-1}Q)$ their joint image is
$$
                   (a,b,\rho)(G_{\mathbf Q})=V^2\rtimes S_3,
$$
with the standard action on $V$. Moreover $a,b$ are an $\mathbf F_2$-basis of $\operatorname{Sel}_2(E/\mathbf Q)$; both come from rational points. The full two-descent and the joint field are proved for these exact points in the [fixed two-descent and the full joint field](2026-12-10-quadratic-genus-characters-and-the-index-two-window-of-the-original-hankel-grid.md), using the [original PARI certificate](https://github.com/Rogerhu12/math-research-public/actions/runs/48509495992/job/149023806618).

The class of $a\cup_e b$ in $H^2(\mathbf Q,\mu_2)$ is zero. Its restriction at every place is zero by isotropy of the local Kummer image, and the Brauer group of $\mathbf Q$ embeds in the sum of the local Brauer groups. Choose a continuous normalized cochain $\gamma:G_{\mathbf Q}\to\mathbf F_2$ with $d\gamma=a\cup_e b$. Define a group $\widetilde G$ by
$$
 (v,w,t,g)(v',w',t',g')=
  (v+gv',w+gw',t+t'+e(v,gw'),gg'),
 \qquad v,w\in V,\quad t\in\mathbf F_2,\quad g\in S_3 .              \tag{3}
$$
The cocycle identity shows that $(a,b,\gamma,\rho)$ is a homomorphism into this group. Its image projects onto $V^2\rtimes S_3$. Choose $v,w$ with $e(v,w)=1$ and any lifts in the image of $(v,0,1_{S_3})$ and $(0,w,1_{S_3})$. Their commutator is the nontrivial central kernel element $z=(0,0,1,1_{S_3})$. Thus the image is **all** of $\widetilde G$, of order 192. Write $\widetilde M$ for the fixed field of the kernel. The central kernel is in the derived group, so abelianization agrees with that of $V^2\rtimes S_3$. Both copies of $V$ have zero coinvariants, giving
$$
       \operatorname{Gal}(\widetilde M/\mathbf Q)^{\rm ab}=C_2,
               \qquad \widetilde M\cap\mathbf Q^{\rm ab}=K.           \tag{4}
$$

We can choose $\gamma$ so that $\widetilde M$ is unramified outside $2,3,5$. Indeed $M$ already has this property by good reduction and the étaleness of the halves of the two integral sections at every good odd prime. At each odd prime $\ell\nmid30$ at which the lift ramifies, inertia maps into the central kernel in (3). Its quadratic inertia character is the unique nonzero quadratic character of tame inertia. Add to $\gamma$ the global quadratic character of the product of all such $\ell$. Its inertia restriction agrees at every one of them, it is unramified at all other odd primes outside $30$, and it has zero coboundary. This changes the lift but preserves (3) and (4). We use this choice below.

For $\sigma=(v,w,t,g)\in\widetilde G$ with $g$ a three-cycle, put
$$
             \epsilon(\sigma)=t+e((g-1)^{-1}v,w)\in\mathbf F_2.
                                                                         \tag{5}
$$
It is a class function on these elements, as follows either from (3) by conjugation or from Morgan's Frobenius formula. The two central lifts of each element with linear part $g$ have opposite values.

## The pairing and the old local corrections

Write $D=q$ for a prime $q\equiv1\bmod12$, outside the fixed bad set, and take the quadratic character $\chi_q$ of $\mathbf Q(\sqrt q)$. On $V$ it changes none of the underlying Galois action. At the real place it is trivial. At $3,5$ one has $H^1(\mathbf Q_\ell,V)=0$. At $2$ the twist is split or unramified quadratic, with unchanged local mod-two Kummer image on this particular curve. The verification uses the surjectivity of the unramified norm on the type IV model and its formal group, as detailed in the [quadratic genus calculation](2026-12-10-quadratic-genus-characters-and-the-index-two-window-of-the-original-hankel-grid.md). Every other place away from $q$ has the common unramified condition. If $g=\rho(\operatorname{Fr}_q)$ is a three-cycle then $H^1(\mathbf Q_q,V)=0$, by local duality and the Euler characteristic since $V^g=0$. Thus the full twisted Selmer group is the very same two-dimensional subspace with basis $a,b$.

First assume $q\equiv1\bmod120$, so $\chi_q$ is trivial over $\mathbf Q_2,\mathbf Q_3,\mathbf Q_5$ and $\mathbf R$. Proposition 3.3 of [Morgan, *Hasse principle for Kummer varieties in the case of generic 2-torsion*](https://doi.org/10.1112/plms.70066) applies to this *single ramified prime*. In his notation the local primitive of $a$ at $q$ is the unique $(g-1)^{-1}a(\operatorname{Fr}_q)\in V$. Since the untwisted pairing of $a,b$ is zero, the formula yields
$$
       \operatorname{bit}(\operatorname{CTP}_{\chi_q}(a,b))
            =\epsilon(\operatorname{Fr}_q)\quad\text{in }\mathbf F_2. \tag{6}
$$
Here $\operatorname{bit}$ is the isomorphism identifying $\tfrac12\mathbf Z/\mathbf Z$ with $\mathbf F_2$.

For the other old squareclasses we need the local formula **before** setting the old terms to zero. We explain its use to retain all progressions. In the proof of [Morgan, Proposition 3.3, equation (3.6)](https://arxiv.org/pdf/2309.02374#page=11), the sum of the two pairings on their common Selmer classes is computed on the quadratic induction extension of $V$ by $V$. The middle module is the induced module from the kernel of $\chi_q$, the inclusion $i$ is diagonal, and the quotient map is the sum. With the fixed cocycles above, take the global lift $f$ given by $f(s)=1\otimes a(s)$ in the model $\mathbf F_2[\mathbf Z/2]\otimes V$ with group action on the first factor through $\chi_q$. At a place $v$ the local term is the invariant of
$$
       i^{-1}(f_v-\phi_v)\cup_e b_v-\chi_{q,v}\cup\gamma_v .         \tag{7}
$$
Here $\chi_{q,v}$ is written additively and $\phi_v$ is any local cocycle in the induced local Kummer condition mapping to $a_v$. The local choices exist since $a$ lies in the intersection of the two Selmer groups. Formula (7) is the cochain construction for the sum of the untwisted and twisted Cassels–Tate pairings; this construction on their intersection is also proved in [Morgan–Smith, *Field change for the Cassels–Tate pairing*, §8.2](https://doi.org/10.1007/s40993-024-00545-2). The proof expresses the local data through the quadratic étale algebra over $\mathbf Q_v$ and the fixed $E,a,b,\gamma$. In particular two identical quadratic characters of $G_{\mathbf Q_v}$ give the same local term by taking identical $\phi_v$. At good unramified places the entire cocycle is unramified and has invariant zero. At $q$ the proof gives exactly (5). The remaining local terms at $2,3,5,\infty$ are fixed on each invertible residue class $c\bmod 120$ contained in $1\bmod12$: that congruence fixes the squareclass of the unit $q$ in each local field. Accordingly there are fixed bits $\kappa_c$ with $\kappa_1=0$ such that
$$
      \operatorname{bit}(\operatorname{CTP}_{\chi_q}(a,b))
            =\epsilon(\operatorname{Fr}_q)+\kappa_c
        \qquad(q\equiv c\bmod120,\ \rho(\operatorname{Fr}_q)
                                     \text{ a three-cycle}).         \tag{8}
$$
No evaluation of the remaining bits is required to count the primes. Equivalently each bit is given directly by the sum of the four fixed terms (7).

Define $\mathcal P_{\rm CT}$ by requiring that the right side of (8) be one. Since the pairing on an elliptic curve is alternating, its matrix on the common two-dimensional Selmer group is then nonsingular. The kernel of the pairing on $\operatorname{Sel}_2$ is the image of $\operatorname{Sel}_4$. In particular the Mordell–Weil rank is zero and the $2^\infty$-Selmer corank is zero. To see also the stated finite group, $E^{(q)}(\mathbf Q)[2]=0$ as on the untwisted curve, so its finite rational Mordell–Weil group contributes nothing modulo two. Hence $\Sha[2]$ has dimension two. An element of order four in $\Sha$ would have nonzero double in the kernel of its pairing with all of $\Sha[2]$, by bilinearity. This proves the group in (1). The [published rank-zero two-adic converse for CM curves, Burungale–Tian, Theorem 1.1](https://annals.math.princeton.edu/2026/203-1/p01) now gives $L(E^{(q)},1)\ne0$. The nonzero $2$-primary subgroup of this twist occurs at the descent prime $2$.

## Counting on the original strides

In any fixed invertible progression contained in $1\bmod12$, first intersect with the residue classes modulo $120$. In every compatible resulting class the Frobenius on $K$ is trivial, and (4) gives the uniform Chebotarev distribution on the entire inverse image of $A_3$ in $\widetilde G$. The two order-three linear parts have combined fraction $2/3$. For every choice of the two translations the two central lifts are equally frequent, and exactly one satisfies (8). Thus the relative density of $\mathcal P_{\rm CT}$ is $1/3$ on each progression, and the absolute density is $1/12$. The earlier $\mathcal P_+$ asks for identity linear part and two independent translations, of relative density $(1/3)(6/16)=1/8$ there. This proves the claimed relative $11/24$, or absolute $11/96$ for the union.

At $q\equiv1\bmod12$ the quadratic character on $\mu_{q-1}$ under the split CM marking is $\theta_{(q-1)/2}$. For a local pair $(x_1,x_2)$ it is the quadratic symbol of $x_1/x_2$, equal to that of the norm $x_1x_2$. Globally it is therefore the quadratic twist in (1), with its full primitive conductor and the original old CM character. On both sets it has nonzero central value. The [split angular transfer, (6) and its final section](2026-12-10-the-split-prime-support-of-the-original-hankel-ideals-from-tame-central-values.md) applies at this index whenever $(L,q-1)\mid(q-1)/2$, giving (2) on the original ideals, including the two ordinary Euler factors and the separate inner contribution.

In particular for fixed $90\mid k$, $a=v_2(k)$ and $c(k)=\sum_{d\mid k}\varphi(d)/\varphi(\operatorname{lcm}(3,d))$, the exact index-two window of excluded primes has total logarithmic weight
$$
 \lim_{X\to\infty}\frac1{X\log X}
 \sum_{X<n\le2X}\ \sum_{\substack{q\le X,\ q\in\mathcal P_+\cup\mathcal P_{\rm CT}\\
                              q-1\mid2kn,\ q-1\nmid kn}}\log q
            =\frac{11\,c(k)}{24(a+1)}.                                \tag{9}
$$
Indeed the prime occurs for $X/e_q+O(1)$ indices when $e_q=(q-1)/(k,q-1)$ is even and for none otherwise. The total floor error divided by $X$ is $O(1)$. Expand the gcd into the divisor sum of $\varphi(d)$ and work in each fixed progression $1\bmod\operatorname{lcm}(12,2^{a+1},d)$. Weighting $\log q/(q-1)$ gives the density there times $\log X+o(\log X)$ by partial summation. The divisor sum over its 2-part yields $1$ in place of the factor $a+1$ in $c(k)$, exactly as in the [index-two window formula](2026-12-10-quadratic-genus-characters-and-the-index-two-window-of-the-original-hankel-grid.md). This proves (9). The window consists of nonnative primes, so its removal improves the available support estimate. The capacities of the remaining primes, including the native primes with $q-1\mid kn$, still have to be controlled to deduce an infinite-prime assertion about $E$ itself.
