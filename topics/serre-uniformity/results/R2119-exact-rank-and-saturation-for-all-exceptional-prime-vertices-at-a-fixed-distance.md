# Exact rank and saturation for all exceptional-prime vertices at a fixed distance

Use the hypotheses of [the two-block theorem](R2119-two-full-cyclic-blocks-of-actual-points-at-every-depth-of-the-exceptional-prime.md), in particular good reduction at $p$ up to quadratic twist and the admissible full auxiliary prime $r>p$. Write $n=p+1$, $d_m=(p-1)p^{m-1}$ and
$$
 l_0=\min\{l\ge2:r^{l-1}\ge p^{10}\},\qquad
 H_{m+1,N}=\mathbf Q(\mathbf P E[p^{m+1}],\mathbf P E[r^N]).
$$
Use the same $J_r,\mathfrak m,W_l$. For $m\ge1$, $N\ge l_0$ let $\mathcal L_{m,N}$ be the $\mathbf Z_p$-span in
$$
              ((J_r(H_{m+1,N})/{\rm tors})\otimes\mathbf Z_p)_{\mathfrak m}
$$
of the following actual sibling differences, projected to this component.

* Use every vertex $E_m$ obtained by quotienting $E$ by a cyclic subgroup of order $p^m$.
* On each such vertex use every nonsplit-normalizer marking on $E_m[p]$.
* Transport it through each initial $r$-path and take sibling differences at lengths $l_0\le l\le N$.

**Theorem.** The full lattice $\mathcal L_{m,N}$ is $p$-saturated, and
$$
 \boxed{\displaystyle
       \operatorname{rank}\mathcal L_{m,N}
            = n d_m\sum_{l=l_0}^N\operatorname{rank} W_l
            = n d_m (r+1)(r^{N-1}-r^{l_0-2}). }                 \tag{1}
$$
Its reduction is detected by localization of full Kummer classes at $p$. Every tame character occurs on the multiplicity space of each $W_l/p$, with one full wild block of length $d_m$ per character over a splitting field. The rational contributions for $1\le m\le M$ are independent over the common field $H_{M+1,N}$ and give the same formula with $d_m$ replaced by $p^M-1$. We make no claim of joint integral saturation across distinct $m$.

## 1. Auxiliary paths realizing a full set of special maps

Fix the vertex at distance $m$, and let $X$ denote its geometric good special fiber. We will also use this argument starting at $E$ itself. Enlarge the unramified coefficient base for any finite set of data. Use the graph of [the projective quaternionic marking calculation](R2119-unconditional-local-detection-at-all-large-cyclic-degrees-in-every-supersingular-disc.md), §§1–2, at modulus $p$ (their $b=1$). Its vertex number is $V\ll p^4$. A vertex consists of a supersingular target $Y$ and an invertible projective marking in $\operatorname{Hom}(X,Y)/p$. Write $s=l-1$.

For every vertex in the compatible norm part the number of cyclic paths of length $s$ to it is
$$
          2(r+1)r^{s-1}/V+O((s+1)r^{s/2}),
$$
by the entrywise consequence of the norm estimate in the cited proof. Even with two forbidden incoming edges one such path exists. Indeed each forbidden edge costs at most the unrestricted count of length $s-1$ paths to its predecessor, at most $2(r+1)r^{s-2}/V+O((s+1)r^{(s-1)/2})$ for $s\ge2$, and at most one for $s=1$. The ratio of the original error to the main term tends uniformly to zero since $r^s\ge p^{10}$, and $r>p$.

Fix $Y$ and one compatible marking $f_0$, available by the surjectivity of the residual norm. On $Y$ choose two $r$-lines so that the logarithmic differential of their modular-unit quotient is nonzero on the marked deformation disc. This follows from [the logarithmic moments](R2119-auxiliary-logarithmic-moments-and-uniform-detection-in-both-elliptic-residue-discs.md), as in §2 of the two-block theorem. Forbid those two lines as reverse edges at the end of the paths. Thus we may use the **same** two outgoing lines for all the markings below, even at a special invariant.

Choose coordinates on the formal group of $Y$ diagonalizing the Teichmüller scalars and with $[p](Z)=Z^{p^2}+\cdots$ at the special point. In the local endomorphism order $\mathcal O_p$ with radical $\mathcal P$, the classes $1+\mathcal P$ modulo $p=\mathcal P^2$ have norm one modulo $p$ and their formal maps begin
$$
                          Z+bZ^p+\cdots,\qquad b\in\mathbf F_{p^2}
$$
with **all** $b$ occurring. Indeed the kernel of the tangent map is $\mathcal P$, and a radical uniformizer has height one, so its degree-$p$ coefficient is nonzero. Composition with units varies this coefficient by the full residue multiplicative group. It lies in $\mathbf F_{p^2}$ by commuting with $[p]$ and comparing the first terms of the height-one map. Adding the identity does not change this coefficient because all nonlinear group-law terms involve both inputs. Terms of degree one and $p$ are unchanged by adding a multiple of $p$ in the endomorphism ring at this supersingular point.

Take the paths with markings $h_b f_0$ so obtained, with $b=0$ the reference. After special identification the actual reduced isogenies agree with these prescriptions up to scalar modulo $p$. Their degrees are the same and $h_b$ has norm one modulo $p$, so the relative scalar is $\pm1$ and may be made one by a sign. Thus on the formal groups of the lifted targets the composition of the $b$-path map with the inverse of the reference path map is an integral isomorphism whose reduction begins as above. This uses the inverse on formal groups, which exists because the degree is prime to $p$. The outgoing pair lifts uniquely on each target, giving elements $w_b\in W_l$.

## 2. The required derivatives in positive characteristic

Work first at $E_m$, $m\ge1$, over $K_m$. All notation for this local tower is from the two-block theorem. In particular the absolute index is $np^{m-1}$ and the Hasse order is one in integer normalization. Let $v$ be a tame eigenuniformizer at this level.

On the characteristic-$p$ deformation disc of the fixed marked target choose a Teichmüller eigen-coordinate $Z$ on the formal group. Multiplication by $p$ factors through Frobenius; the exponents are divisible by $p$ and congruent to one modulo $p-1$. Thus through degree $p^2$ it has just the terms
$$
                           x Z^p+ Z^{p^2}.
$$
Here we have normalized the unit coefficient of $Z^{p^2}$ by scaling with a $(p^2-1)$-st root, choosing the same special coordinate. The coefficient $x$ is a parameter since the Hasse invariant has simple zeros on the fine chart. We may rigidify the chart by an auxiliary prime-to-$p$ basis and work with fixed special identifications. The two outgoing lines give one invertible function on this disc, with logarithmic differential $f(x)\,dx$, $f(0)\ne0$.

Use the characteristic-$p$ truncation modulo $v^{n+1}$ if $m\ge2$ and modulo $v^n$ if $m=1$. Write $x$ for the evaluation at the reference target, $x=a v+\cdots$, $a\ne0$. Write $x'$ for that at the target indexed by $b$. The isomorphism of §1 has expansion $t_0 Z+t_1 Z^p+\cdots$ with $t_0\equiv1,\ t_1\equiv b\bmod v$. Commuting it with multiplication by $p$ and comparing the two degrees gives
$$
                 x'=x t_0^{1-p},\qquad t_0+t_1 x^p=x't_1^p+t_0^{p^2}.
$$
With $c=b^p$ this gives through degree $n=p+1$, wherever the truncation permits,
$$
                 x'=\frac{x}{1-cx}-2c^p x^{p+1}\pmod{v^{p+2}}. \tag{2}
$$
Indeed $t_0=1+cx'-b x^p\bmod v^{p+1}$ and $t_0^p=1+c^p x^p\bmod v^{p+1}$. For $m=1$ we only use the terms of degree less than $n$.

For $1\le j\le n/2$, the coefficient of $v^{j-1}dv$ in $f(x')dx'$ is a polynomial in $c$ of degree $j-1$ with leading coefficient
$$
                           j a^j f(0).
$$
This follows from the derivative of $x/(1-cx)$, since every additional factor of $x'$ lowers the possible degree in $c$. At $m\ge2$ also take $j=n$. The coefficient of $v^p dv$ has degree $p$ in $c$ with leading coefficient $-a^{p+1} f(0)$. Indeed at degree $x^p dx$ the geometric fraction contributes $(p+1)c^p$ to the derivative and the second term of (2) contributes $-2(p+1)c^p$. All earlier degrees and all terms from $f(x')-f(0)$ have smaller $c$-degree. Since $c$ ranges over $\mathbf F_{p^2}$ each required coefficient is nonzero for some path.

For clarity these are logarithmic **differentials of units in a truncated ring**, not truncations of the characteristic-zero logarithm. The coefficient at $v^{j-1}dv$ has tame weight the $j$-th power of the character on $v$, giving the paired type $\{\theta^{\pm j}\}$ of [the higher tame criterion](R2119-the-missing-differential-term-in-the-higher-tame-characters-of-the-exceptional-tower.md), since the last wild step raises that character to the $p$-th power. Projecting the actual points by the integral tame idempotent preserves this nonzero coefficient on their multiplicative projection, up to the fixed nonzero scalar of the cuspidal pairing. All smaller positive weights in the indicated range are absent from this type, including for $j=n$ the trivial type. Thus the projected unit has exact depth $j$: one can remove the constant and any earlier $p$-divisible power by taking off $p$-th powers in the truncated ring, while a first term of positive order prime to $p$ has nonzero logarithmic differential. Lifting these removals is valid through the specified precision. This proves all the required depth assertions with $m\ge2$, and all the nontrivial tame types with $m=1$.

## 3. The tame-invariant class at the first vertex layer

Now $m=1$. Use §1 starting instead at $E$, so that the targets have unramified good models. For such paths take a lift of the Teichmüller eigen-coordinate on the universal deformation over an unramified coefficient ring, and denote the degree-$p$ coefficient of $[p]$ again by $x$. This is a relative parameter by reduction; at the unramified targets it lies in $p\mathcal O$. Over this ring, comparing coefficients of degree $p$ for the isomorphism in §1 gives
$$
               t_0 x+t_1 p^p=p t_1+x't_0^p,\qquad
                                (x'-x)/p\equiv-b\bmod p .
$$
Thus the ratios of the corresponding last-edge unit values to the reference last-edge value, after subtracting the constant by taking a quotient, have first principal unit coefficient $-b f(0)$ at depth one over the unramified base. These span a space of dimension at least two over $\mathbf F_p$.

On transferring the $r$-paths to $E/P$ for a $p$-line $P$, the tame average of the multiplicative projection is exactly the original class at $E$. Indeed $I$ acts regularly on $P$ and fixes the $r$-data. For a fixed last edge on an intermediate curve $Z$, with $r$-line $C$, one has
$$
    \prod_P u_r(Z/P,C_P)=u_r(Z,C)^{p+1}.
$$
This follows by multiplying the isogeny-square identity
$u_r(Z/P,C_P)/u_r(Z,C)=u_p(Z/C,P_C)/u_p(Z,P)$ over $P$: the product of $u_p$ over all lines is constant on the invariant line as a modular unit with only one possible cusp. Transport along the initial paths bijects the $p$-lines. The average divides by $n$, a $p$-unit. The preceding two-dimensional space therefore occurs in the trivial tame projection over $K=K_1$, at depth $n$. Its depth is exact there since $n$ is prime to $p$ and below the unit threshold.

Put $L=K_2$ and use $\mathcal A,\mathcal B,q,h$ as in the two-block theorem. We detail why a suitable one of these invariant unit classes supplies the missing block. The map $h$ on formal $K$-points has image exactly the points of order at least three, by its derivative of order two and Hensel on inputs of order at least one. The quotient therefore has two residue layers at orders one and two. On them $I$ acts trivially and by a nontrivial character respectively, by the coordinate weights of §2 of the higher tame criterion (a rational generator $D$ of $\ker q$ has order one over $K$). The invariant layer has dimension the residue degree. Under $h$-Kummer any point of order one in $\mathcal A$ gives unit depth $p+1$: over $K(\mu_p)$ its break is $p-(p-1)/2$ by the isogeny formula, corresponding to depth $p+1$ over $K$. To check the unit assertion, a class of valuation nonzero modulo $p$ would have the full break $p e(K(\mu_p))/(p-1)$ by taking a $p$-th root of a uniformizer times a unit. The other orders are distinguished by the multiplicative break formula. In particular the invariant Kummer image contains all the unramified-base unit classes just constructed: the invariant unit subspace is the image of the units of $K_0$ by norm and averaging, of precisely the residue degree by the principal-unit filtration there.

Choose a tame-invariant sibling combination $A$ on $E_1$ for which the descended multiplicative class is outside the $\mathbf F_p$-line of $D$ under $h$-Kummer. It can thus be represented by $P_0\in\mathcal A(\mathfrak m_K)$ of order one with leading residue outside the line of $D$ in the first layer. Then $qP_0$ has order **exactly** $p$ over $K$. At that order the leading polynomial of $q$ is a unit times the $p$-th power plus a nonzero linear term, and its $p$ roots are the leading residues of the rational kernel.

Write $A=P_0+hT$ over $L$. The wild trace of $A$ is zero, so the formal norm of $T$ satisfies
$$
                         N_{L/K}T=-qP_0
$$
by $hq=[p]$ and $\mu_p(K)=1$. We claim $v_L(T)=1$. Suppose instead it is at least two. The formal logarithm on $\mathcal B$ satisfies
$$
              \log_{\mathcal B}T\in\mathcal O_K+\mathfrak m_L^2 .
$$
Here is a verification. Write $z$ for the parameter of $T$ and $h_p,q_1$ for the degree-$p$ coefficient of $h$ and linear coefficient of $q$. Since $v_L(h'(0))=2p$, $v_L(q_1)=(p-1)p$ and $e_L=p(p+1)$,
$$
                 [p]_{\mathcal B}(z)=q(h(z))
                           \equiv q_1 h_p z^p\bmod\mathfrak m_L^{e_L+2}.
$$
Indeed $h(z)$ has order at least $2p$, all degrees less than $p$ are divisible by the respective derivatives, and the higher terms give the stated precision. The logarithm on $[p]T$ differs from its argument by order at least $e_L+2$ by the integral invariant differential and the usual denominator $i$ in degree $i$. Dividing by $p$ proves the assertion: for a uniformizer $u$ of $L$, $u^p/N_{L/K}u=1\bmod\mathfrak m_L^2$ by the break $n$, and $z^p$ agrees with an unramified coefficient times $u^{2p}$ modulo $\mathfrak m_L^{2p+2}$. The coefficient $q_1 h_p/p$ is in $K$ of $L$-order $-2p$.

But $\operatorname{Tr}_{L/K}\mathfrak m_L^2\subseteq\mathfrak m_K^{p+1}$ by the different exponent $e_L-2$, and the trace of $\mathcal O_K$ has the same bound. This contradicts the logarithm of $-qP_0$, which has exact order $p$ over $K$ by the logarithm isometry there at that depth. Hence the claim.

Now $\Delta A=h(\Delta T)$ with $\Delta T$ of order $1+n=p+2$. The next $p-3$ differences raise order by $n$ at each step since the input exponents start at two modulo $p$ and avoid zero. The final additive $q$-Kummer input thus has order $p^2-p-1$, prime to $p$, giving break $p+1$. In particular the first-layer top operator is nonzero on the trivial tame type. This proves the missing case without assuming the earlier high-layer normalization for this character.

## 4. Matching the upper bound

For every $l$ the two-block theorem, the higher tame criterion and §§2–3 give at least $n$ blocks of length $d_m$ on the multiplicity space of $W_l/p$, since the paired characters exhaust the cyclic tame group. Their localized independence and the torsion argument in the two-block theorem give the lower bound in (1).

For the opposite bound there are $np^{m-1}$ vertices counted by kernels. For each vertex, variation of the marking at $p$ contributes at most $p-1$ copies of $W_l$ in characteristic zero. We spell out the representation-theoretic bound. Choose one full $p$-frame at the vertex and transport it along the $r$-paths. The sibling divisors with that full level are of degree zero on the common determinant component for each pair of siblings. Changing the nonsplit-normalizer marking is obtained by composing the pushforward to $J_r$ with the full-level group action before evaluating these divisors. On the selected newform the translates of the pullback span the finite cuspidal representation of dimension $p-1$ by the [unique fundamental system calculation](R2119-a-unique-fundamental-eisenstein-p-adic-system-at-a-non-wieferich-auxiliary-level.md), §§2–3: the level-$r$ new vector is fixed, and the nonsplit-normalizer invariant line at $p$ is translated in its one finite type. Equivalently apply this on the full adelic curve, with all determinant components, to each of the two Tate coordinates of the same newform; the group acts on the finite type and trivially on the Galois multiplicity factor. Thus the span of the maps themselves has dimension at most $p-1$, also after dualizing and restriction to the chosen components, by faithfulness on rational Tate modules. The bound applies to their evaluations even if the full frame needs a larger definition field. The projected maps for all markings at one vertex therefore have joint rank at most $(p-1)\operatorname{rank}W_l$.

Summation gives (1) as an upper bound. The localized independent vectors already found span a saturated lattice of this rank, so the full generated lattice coincides with it. Finally work over the common larger field. On the span for depth $m$ the wild generator acts through its quotient of order $p^m$, and the norm of the last order-$p$ subgroup is zero by the unipotent trace for **every** vertex at distance $m$. Thus only characters of exact order $p^m$ occur in characteristic zero. Distinct depths give independent rational spaces, and $\sum_{m=1}^M d_m=p^M-1$.

This accounts for the maximal rank supplied by all the indicated markings at each distance. It does not force nonzero trace to the original vertex, and the resulting larger Mordell–Weil groups are over varying fields.
