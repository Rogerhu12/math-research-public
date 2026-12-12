# R2465 — Full rectangular tame tangents for the global CM complex and the strict fiber at an anomalous place

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-full-rectangular-tame-tangents-for-the-global-cm-complex-and-the-strict-fiber-at-an-anomalous-place.md)。以下保留全部证明正文。

# Full rectangular tame tangents for the global CM complex and the strict fiber at an anomalous place

Fix $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $r$ sufficiently large of either type, and a single CM line $T$ over the completed CM integers $O$, with residue field $k$. Write $V=T/r$, $V'=V^*(1)$, with the dual taken over $k$. Here we work over $K$ and allow **one-sided** auxiliary directions. There is no sign constraint from descent to $\mathbf Q$.

Use the global complex $C_0$ unramified outside the bad and study places, with **no local condition at the study places**. Let $v,w$ be the two primes over a split $q$ with $q\equiv1\bmod r$ at which both CM eigenvalues are one modulo $r$. At $v$ define
$$
       C_v=\operatorname{fib}(C_0\longrightarrow R\Gamma_{\rm ur}(K_v,T)).
$$
This imposes strictness at $v$, retaining the unramified condition at $w$. Interchange $v,w$ to define $C_w$. The same notation will be used with auxiliary twists unramified at $v,w$. Write $\bar C$ for residual derived specialization.

**Theorem.** Put $d=\dim_k H^2(\bar C_0)$. The first coefficient matrices on $H^1\to H^2$ of $\bar C_0$ from regular one-sided auxiliary directions trivial at every prescribed old place span the whole $d$ by $d+1$ matrix space over $k$. For $\bar C_v$, let $W_v$ be the image of $H^1(\bar C_v)$ in global cohomology, and use the natural subspace $H^0(K_v,V)$ as the first column in degree one. The same kind of directions give zero on this column and span **all square matrices**
$$
                   W_v\longrightarrow H^2(\bar C_v).
$$
The assertion holds also at $w$. The finite sets of columns of the parameter space needed for these three span assertions may be taken together, at distinct primes, with arbitrarily large prescribed cyclic depths. Two additional one-sided directions can give independent Frobenius linear forms for $v$ and $w$. Here a direction is at a prime ideal above a rational prime $\ell\equiv1\bmod r^b$ with Frobenius $-1$ on $E[r]$ for any requested depth $b$. Triviality at old places for the span assertions is only required on the order-$r$ reductions.

## The two cohomology spaces

The global residual complex has amplitude one and two by absence of invariants and cohomological dimension, and the Euler characteristic gives the difference of dimensions one. Added regular primes have zero local complex, since neither the line nor its Tate dual has Frobenius invariants there. The unramified complex at $v$ reduces to $[k\xrightarrow{0}k]$ in degrees zero and one. If $c_v$ is the rank of localization from $H^1(\bar C_0)$ at $v$, then
$$
    \dim W_v=d+1-c_v,\qquad
    \dim H^2(\bar C_v)=d+1-c_v,\qquad
    0\to H^0(K_v,V)\to H^1(\bar C_v)\to W_v\to0.                 \tag{1}
$$
For $C_0$ put $W_0=H^1(\bar C_0)$. By compact Poitou–Tate duality $H^2(\bar C_i)^*$ is a subspace $U_i$ of global $H^1(K,V')$, for $i=0,v,w$. It has zero condition at the study places, no condition at $i$ if $i=v,w$, and unramified condition elsewhere outside the fixed bad places. The old bad complexes vanish for large $r$. In particular $U_v$ can include classes ramified at $v$. The dual global space injects as indicated because the extra strict places on the dual side have no residual local invariants. The fiber at $v$ agrees with the zero local condition in the complex allowing ramification there, by the localization triangle.

Let $u$ be a one-sided additive character unramified outside its regular prime and locally zero at the old places, including $v,w$ and the study places. Twist by $1+\varepsilon u$ over $k[\varepsilon]/\varepsilon^2$. The connecting map kills the $H^0$ column by naturality of the boundary from the local complex, since that complex has constant deformation there. The remaining map pairs $W_i$ with $U_i$. In minimal free bases this is the coefficient of the linear parameter of the differential, by applying the differential to a constant lift.

## Frobenius variation on the rectangular space

Fix one $i$ and bases $x_j$ of $W_i$ and $z_l$ of $U_i$ represented by cocycles. Every $x_j\cup z_l$ under the evaluation pairing is locally trivial in degree two: one of the classes is locally zero at each exceptional place, and unramified cups at all other places vanish. This includes the strict fiber because $x_j$ is locally trivial at $i$ even for a ramified $z_l$. By the Brauer local-global injection extended to $k$ choose finite continuous cochains $f_{jl}$ with
$$
                     d f_{jl}= x_j\cup z_l
                \quad\text{in } k(1).
$$
Include all primes of ramification of the cochains as well as the prescribed old primes in a finite set $\Sigma$.

Here is the governing calculation for the connecting map. It is the version of [the finite cup calculation](../notes/2026-12-12-the-exact-independent-denominator-laws-of-one-integer-quaternionic-moment-over-varying-auxiliary-primes.md) over $K$ with two different coefficient lines. Use a prime $\mathfrak l$ of degree one outside $\Sigma$ and a power-residue logarithm for $u$ there. Take Frobenius $\gamma$ acting as $-1$ on $V,V'$ and trivially on $\mu_{r^b}$. Normalize representatives so that $x_j(\gamma)=z_l(\gamma)=0$ by subtracting coboundaries, fixing these choices for the following variations with unchanged cocycle evaluations. Obtain the primitives after normalization by the cup coboundary formula; no new ramification beyond $\Sigma$ is necessary.

Up to a common nonzero factor the matrix entries are $f_{jl}(\gamma)$ when $u$ is locally zero at $\Sigma$. In fact the global obstruction on the first class is represented up to sign by $u\cup x_j$. Pair with $z_l$ in compact supports. The resulting global degree-three cochain is the differential of $\pm u\cup f_{jl}$. Subtracting this primitive leaves the sum of local degree-two invariants. At the old places the deformation is constant, so the first-order local terms are zero, including the chosen strict null homotopy, and $u\cup f_{jl}$ is locally zero. At $\mathfrak l$ the two normalized classes are zero as cochains, so the local correction for their cup may be taken zero. There $f_{jl}$ is unramified and is a cocycle, and pairing its value on Frobenius with the tame character gives the stated formula by local reciprocity. At places outside the enlarged set everything is unramified. This proof also explains why a potentially ramified dual class at the strict place is allowed.

Put $B_0=K(E[r],\mu_{r^b})$ and adjoin the $r$th roots of prime generators for $\Sigma$ to get $B$. Include conjugates when necessary. The two residual characters on $V,V'$ are distinct over $k$ by the large CM image, even in the inert case where they are Frobenius conjugates. The restrictions of all $x_j$ and $z_l$, in their respective bases, are **jointly linearly independent as $k$-valued functions** on $G_B$. Indeed restriction to $G_{B_0}$ is injective on both cohomology groups by inflation-restriction and the central scalar $-1$ acting on the coefficients. This scalar is available with cyclotomic component one, by the large residual CM image and the prime-to-$r$ degree of the division field over $K$ after accounting for $\mu_r$. On the radical group over $B_0$ a lift acts trivially by Kummer theory, so the restriction to $G_B$ preserves independence within each family. Across the two families their $k$-spans transform by distinct characters under conjugation. No independence as two unrelated copies of the additive group of $k$ is being assumed.

Choose $\gamma$ over the indicated linear action, fixing the chosen radicals. This is possible since the scalar acts trivially on the radical kernel and one may correct the lift, or take the order-two lift in the preimage of the scalar and the trivial cyclotomic action. The residue logarithms at old places then vanish by the principal-ideal description of the ray character, as $h_K=1$ and the six units are killed. For $h_1,h_2\in G_B$ left multiplication of $\gamma$ by their commutator preserves these data and all the normalized evaluations of the cocycles. The change of $f_{jl}(\gamma)$ is, up to a fixed sign,
$$
           x_j(h_1)z_l(h_2)-x_j(h_2)z_l(h_1).
$$
This follows by restricting the cochain identity to the subgroup with trivial coefficient action. These matrices span every rectangular matrix over $k$: the displayed alternating tensors are independent by joint linear independence of the underlying functions. Equivalently the vectors of their simultaneous evaluations span the full coordinate space over $k$, and the alternating bilinear formula can be extended to that span in each argument. This last distinction is important over $\mathbf F_{r^2}$.

Chebotarev in a finite quotient realizing all data gives degree-one auxiliary ideals with the stated Frobenius choices, using a prime above each to fix the residue identification. Passing to a normal closure over $\mathbf Q$ and choosing the Frobenius in the subgroup fixing $K$ gives split rational primes. Differences of the resulting matrices are in the span of actual tangent matrices. Fixed finite lists of exclusions cause no problem. As $b$ varies the number required is bounded by the dimension of the matrix space plus one for each family, so the three assertions can be achieved with a fixed finite number of distinct directions.

Finally the radicals for generators of $v$ and $w$ are independent over $B_0$, by valuations there since $B_0$ is unramified over $q$. For the two extra directions choose their residue logs separately as $(1,0)$ and $(0,1)$, up to the Artin orientation. This proves the Frobenius assertion without requiring the tangent values of these last two directions to vanish.
