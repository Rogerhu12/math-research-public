# Excess central orders at all original points outside two aligned quadratic families

**Proved.** Let $p$ be a sufficiently large exceptional prime for a non-CM $E/\mathbf Q$. Use its actual projective $p$-field $L$, rotation group $T$ of order $p+1$ and imaginary Cartan quadratic field $K$. Put
$$
          J=j(E),\qquad D=\mathbf Q(\sqrt{J-1728}),
                  \qquad M=\mathbf Q(\sqrt{-3}).
$$
The actual binary image is $S_3$ by [R2065 (12)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md), and $D$ is its quadratic field. Use the actual cubic character $\gamma$ over $M$ for $M(\sqrt[3]J)$, either orientation. Say that **the wild images agree** if wild inertia at three on the projective $p$-field and on the three pairings of the four three-lines has order three in each projection and order three on the product.

Outside the two cases listed below there are $\gg p^2$ distinct pairs $(\{\alpha,\alpha^{-1}\},W)$ with the following property.

* The first entry is a regular split inducing pair at $p$. The second is an irreducible orthogonal Artin representation of dimension two or four, factoring through the compositum of the three projective fields at $2,3,p$.
* For some non-CM weight-two newform $f$ of trivial character with this principal parameter at $p$, of exact level among $p^2,4p^2,9p^2,36p^2$, the order at $1$ of $L(f\otimes W,s)$ is at least two for positive sign or at least three for negative sign.

In fact for **each** $\alpha$ of order $r>4$ one gets $\gg p$ such $W$. Negative sign is needed only as one alternative when $D$ is real. No pole hypothesis is used.

The cases left out are the following.

1. $D=K$, unramified at two and three, and
   $$
              J=(12-3w^2)^3,\quad
              K=\mathbf Q\big(\sqrt{-3(w^4-12w^2+48)}\big),
              \quad w\in\mathbf Q,\quad v_3 w\ge1,\quad v_2 w\in\{0,1\}.
   $$
   Here three is inert and two is split for odd $w$ and inert for $v_2w=1$.
2. $D=K=M$, $J=1728-3u^2$ for $u\in\mathbf Q$, $J$ is not a cube in $\mathbf Q_3$, $3\mid v_2 J$, and the wild images do not agree. Necessarily $v_3u\le1$.

These are exceptions to the deduction, not existence claims. No finiteness of the set of forms with excess zeros is asserted.

## 1. Independent fields

Let $\nu$ have order $m$ on $T$, and write $U=\operatorname{Ind}_K^{\mathbf Q}\nu$. In the arguments with a size threshold take $m>8$ and $h(m)h(r)>C$, where $h(a)=a/2^{\omega(a)}$ and $C$ is absolute. This discards only boundedly many characters since $h(a)$ tends to infinity. We can usually restrict to characters killing $T[6]$, still $\gg p$ choices.

If $D\ne K$, apply [the actual binary-neighbour theorem](R2119-prescribed-split-parameters-and-excess-central-order-for-the-actual-binary-neighbours-of-every-original-point.md). The Artin factor is $U$ tensored with the standard representation of the binary image, or in the real alternative $U$ alone. Suppose henceforth $D=K$. If $K\ne M$ and $J$ is not a rational cube, use [the independent ternary theorem](R2119-positive-central-zeros-at-every-large-principal-series-and-every-clean-independent-rotation.md) with the clean $\nu$ and no binary sign.

When $J=t^3$ is a rational cube put $P=t^2+12t+144$ and $K_3=\mathbf Q(\sqrt{-3P})$. For pairwise distinct $K,M,K_3$ use [the opposite ternary directions](R2119-prescribed-positive-central-zeros-from-the-two-opposite-ternary-directions-of-a-rational-cube.md). If $K_3=M$, then $P$ is a square. By §1 there the two blocks of two lines are individually Galois stable. In particular a pair of distinct three-lines is stable as a set, giving containment in a split Cartan normalizer at three. This is excluded for $p>37$ by Pedro Lemos, [*Some cases of Serre's uniformity problem*, Theorem 1.4](https://arxiv.org/pdf/1808.03110).

## 2. Single inductions

We give the remaining local arguments explicitly. For $D=K$ the binary sign is $\chi_K$. It is absorbed on induction from $K$. On the binary sign marking alone use [the binary split-parameter theorem](R2119-every-prescribed-split-parameter-on-the-binary-marking-alone-and-almost-linearly-many-types-per-rotation.md). For the marking with the three pairings and optionally the binary sign use [the simultaneous theorem](R2119-every-large-split-parameter-at-every-original-rotation-with-exact-reflection-and-cubic-choices.md). The finite types are the binary sign at two if used and the finite standard of the three pairings at three if used.

Here are details of the specialization to a single induction. On $G_K$ select $\nu$ and, when using the pairings, one of the two cubic labels. For a rational cube the latter is trivial on $G_{KM}$, and one can select the trivial reflection eigenline of the permutation standard when the image is a reflection. When $K=M$ the product character is $\Omega=\nu\gamma^{\pm1}$, allowing trivial $\gamma$. In the binary-only case or the rational-cube case write $\Omega=\nu$. All these characters are anticyclotomic and have order $>2$, since the order drops by at most three. The nonzero projection gives the induction of $\Omega$ in the actual point module. In particular no disjointness of the two cubic quotients is required.

Alternatively, to check the simultaneous choice directly, use the Borel and rotation filters of [the binary-neighbour argument, §2](R2119-prescribed-split-parameters-and-excess-central-order-for-the-actual-binary-neighbours-of-every-original-point.md) on the full projective marking times the indicated finite quotients. Multiply on the small factors by the integral sign and standard projectors up to bounded denominators. For a specified cubic label use the generator $c$ of the order-three subgroup in the pairing group. If $3\nmid rm$ the two cubic labels are in the same rational orbit over the other labels. Otherwise only one of $r,m$ is divisible by three. On the corresponding cyclic filter of order $a=r$ or $m$ with generator $z$ select the desired relation by summing the powers zero through two of $c z^{\pm a/3}$. This cuts down to one rational orbit by the Chinese remainder theorem since $(r,m)\mid 2$. The reflection eigenline for a cube instead uses $1+\tau$ for the actual transposition $\tau$. All these polynomials are nonzero on the formal marking by the bijective Borel-times-rotation factorization and the small regular representations. They have componentwise degree zero by $m>2$. By [the uniform torsion bound](R2119-a-uniform-integral-relation-bound-on-arbitrary-projective-markings-by-two-unramified-hecke-correspondences.md) they give a nonzero point projection even after applying $T_5$ (use seven and eleven for the two corrections). Its norm is $\ll p^3/(h(m)h(r))$, and the five-isogeny supports are disjoint. This also removes any CM system from $M$, where five is inert. At two the sign type cannot be induced from a ramified quadratic field since conductor two would require an unramified inducing character there, impossible with trivial center. A CM field ramified at $p$ is ruled out by $r>4$ as in the binary-neighbour theorem. Thus no other CM fields occur.

Write $\pi$ for the unitary parameter of a surviving form. In the single-induction cases we use the anticyclotomic rank-zero implication over $\mathbf Q$ of J. Nekovář, *Level raising and anticyclotomic Selmer groups for Hilbert modular forms of weight two*, Theorem A, as in the independent ternary theorem. The nonzero point class gives central vanishing. At infinity the sign is one. Away from the selected small factors each finite local parameter is an inverse pair, so duality gives local sign $\chi_{K,v}(-1)$. The product of these characters over all finite places is $-1$.

## 3. Ramification of the common field

If two ramifies in $K$, take only the binary sign and a clean $\nu$. The rotation character over the local quadratic field at two is unramified, since projective inertia there is a subgroup of $A_4$ for potentially good reduction, and its cyclic part in $T$ has order dividing six. For potentially multiplicative reduction the projective inertia away from $p$ is trivial here. The unramified local character has order at most two by inversion and extends to an unramified quadratic or trivial character $\mu$ of the base since the extension is ramified. Thus the two local constituents are $\mu$ and $\mu\chi_{K,2}$. By [the binary sign calculation](R2119-the-binary-sign-forces-an-exact-level-four-times-p-squared-zero-at-every-original-point.md), for a quadratic or trivial $\eta$ one has
$$
          w(\pi_2\eta)=\eta(-1)
              \begin{cases}-1&\eta\text{ unramified},\\
                              1&\eta\text{ ramified}.\end{cases}
$$
The product at two is $-\chi_{K,2}(-1)$, so the global sign is positive.

Suppose $J$ is a rational cube and three ramifies in $K$. Use just the three pairings and a clean $\nu$. The rotation character over the ramified quadratic at three is unramified for the analogous reason with projective inertia a subgroup of $S_3$. Again both constituents are quadratic or trivial. All quadratic twists of $\pi_3$ are isomorphic to $\pi_3$ and the local product is one by [the calculation at three](R2119-a-fixed-cubic-decoration-forces-a-rankin-zero-at-every-rational-point-of-the-nonsplit-normalizer-curve.md). The global sign is $-\chi_{K,3}(-1)=+1$ by ramification at three.

For any remaining rational cube we must therefore have $K\ne M$ and $K=K_3$. Comparing $J-1728=(t-12)P$ with $-3P$ gives $t=12-3w^2$ and $P=9(w^4-12w^2+48)$. Put $F=w^4-12w^2+48$. For $v_3 w\le0$ the valuation of $-3F$ is odd. For $v_3w\ge1$ the unit $-F/3$ is $2\bmod 3$. A pole at two is impossible for the original point (a denominator prime is at least $2p-1$ by the Tate-curve restriction), so $v_2 w\ge0$. If $4\mid w$ locally then $F/16\equiv3\bmod4$, giving ramification. For odd $w$ one has $-3F\equiv1\bmod8$, and for $v_2 w=1$ one has $-3F/16\equiv5\bmod8$. This proves the restrictions of case 1.

## 4. Common Eisenstein field and a noncube

Now $K=D=M$ and $J$ is not a rational cube. Use the three pairings. At three the local sign for $\pi_3$ tensored with the induction of $\Omega$ is $+1$ for trivial wild restriction and $-1$ otherwise, by the fixed cubic calculation. Indeed its restriction on residue units is trivial by the scalar condition, any quadratic unramified part is absorbed and the wild character has order dividing three. The other finite places without binary decoration contribute one since $\chi_M$ is unramified there.

If $J$ is a cube locally at three, use a clean rotation. If the wild images agree, use instead every rotation nontrivial on $T[3]$ of sufficiently large order. This gives $\gg p$ choices because $3\mid p+1$ here. Pick the cubic label to cancel its restriction on wild inertia. Either construction gives sign $+1$.

If $J$ is not a local cube at three and $3\nmid v_2J$, take a clean rotation and add the binary sign. The wild cubic is nontrivial at three since a nontrivial local Kummer cubic cannot be unramified over $M_3$ with the nontrivial conjugation acting by inversion. At two the clean rotation is unramified over $M_2$, and trivial there since two is a scalar uniformizer. Thus the induction at two is the tame standard $V_2$ coming from the ramified cubic. The binary sign is absorbed. As in [the dyadic computation](R2119-the-complete-wild-and-dyadic-corrections-for-every-ternary-rotation-in-the-independent-case.md), $\pi_2=\mu V_2$ with $\mu$ unramified and $\mu(2)^2=-1$. The tensor $\pi_2 V_2$ is the sum of the dual pair $\mu,\mu^{-1}$ and $\pi_2$, so contributes $-1$. This cancels the minus at three. The remaining case is exactly case 2, with $v_3u\le1$ since $1728(1-(u/24)^2)$ is a local cube when $v_3u\ge2$ by the cube map on principal units.

Finally the number of distinct Artin factors for each $\alpha$ loses at most an absolute factor from the number of rotations. On the kernel of both small projective fields the rotation character is recoverable up to inversion by restriction to that subgroup inside $G_K$, and the index there is bounded. The same count applies to the real alternative. There are $\gg p$ distinct split parameter pairs, finishing the proof.
