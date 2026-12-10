# R1677 — The two reduced groups over a prescribed rational line

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-all-prescribed-rows-without-derivatives-and-the-two-reduced-groups-over-a-rational-line-field.md)。以下保留全部证明正文。

# All prescribed rows without derivatives and the two reduced groups over a rational-line field

Use $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$, $p$ sufficiently large as in [the simultaneous evaluation theorem](../notes/2026-12-10-all-prime-powers-of-the-rational-heegner-residue-and-one-alternating-scalar-through-the-entire-selmer-tower.md). Write $S_M=\operatorname{Sel}_{p^M}(E/\mathbf Q)$, $d=\dim S_1=n+2$, $T=\Sha(E/\mathbf Q)[p^\infty]$, $\delta=\operatorname{corank}T$. Write $T_0=T/T_{\rm div}=\bigoplus_{i=1}^{n-\delta}\mathbf Z/p^{a_i}$, counting individual elementary divisors. The negative twist has one point direction and trivial usual primary.

For every $M\ge1$ and any primitive rational point direction $x$ modulo $p^M$ there exist $n+1$ distinct admissible primes, totally ramified in a cyclic ring class slope field $D/F$ of degree $p^M$, whose strict ordinary positive group is exactly $\langle x\rangle$. For $B=\Sha(E/D)[p^\infty]$ and $B_0=B/B_{\rm div}$ one has
$$
 \boxed{\quad B_0^+\simeq\bigoplus_{i=1}^{n-\delta}\mathbf Z/p^{M+a_i},
          \qquad B_0^-\simeq(\mathbf Z/p^M)^n.\quad}                 \tag{1}
$$
The signs are for any reflection. Rotation acts trivially on $B_0$. Restriction embeds $T_0$ as $p^M B_0^+$. Equality of the numbers of generators in (1) is equivalent to original finiteness, even if some auxiliary primitive layer has no point. This holds at every depth for every unit slope in the construction, independently of Heegner nonvanishing.

## Independent rows without derivatives

Choose any $d-1$ rows $S_M\to\mathbf Z/p^M$ with independent restrictions to $S_1=S_M[p]$, identifying the order-$p$ target with the residue field. At each stage prescribe the next whole row on $S_M$ and a primitive value on the negative point. If the current negative residual switched group is one-dimensional also prescribe nonvanishing on that line at the new place. These choices are possible with arbitrary extra depth by the joint signed translation argument of [the row theorem](../notes/2026-12-10-prescribed-selmer-lines-at-every-depth-and-the-exact-character-support-of-the-cyclic-kernel.md). In the negative dual avoid at most two proper subspaces. Any fixed finite set of primes may be excluded.

By the [one-place switching argument](../notes/2026-12-10-a-no-loss-heegner-flag-in-every-residual-dimension-and-an-upper-bound-from-one-initial-trace.md), the positive residual group remains the joint strict group since each independent new row is nonzero there, cutting its dimension by one. The negative dimension alternates from one to zero and back. When zero it increases by one, and when one the prescribed evaluation removes that dimension. This uses the two isotropic lines in each local sign plane and Poitou–Tate self-duality. As $d$ is even, the terminal group is one positive dimension. In particular [the reflected pairing theorem](../notes/2026-12-10-a-free-cyclic-selmer-lattice-and-the-entire-divisible-defect-of-every-one-line-switch.md) applies. Given $x$, take the rows of an embedding $S_M/\langle x\rangle\hookrightarrow(\mathbf Z/p^M)^{d-1}$ as in the row theorem. The switched group at level $M$ is precisely $\langle x\rangle$, because it contains this strict line of order $p^M$ and has no greater order.

## Descent after division by the maximal divisible subgroup

Write $H=\ker(\operatorname{Res}_{D/F}E\to E)$, $R=\operatorname{Res}_{D/F}E$ and $z=\sigma-1$ for a rotation generator minus one. Let $W\subset H^1(F,E)[p^\infty]$ consist of classes locally trivial after restriction to $D$. It contains $T$, identified with the full usual primary over $F$. Let $U$ be the image in $H^1(F,E)$ of the switched group at precision $M$. Before imposing the rational direction, for all the independent row choices just made there is an exact identity
$$
                        B_0\simeq W/(T_{\rm div}+U)                 \tag{2}
$$
by elliptic restriction.

Indeed $C=\Sha(H/F)[p^\infty]$ is divisible by the reflected pairing theorem. The map $R\to H$ given by $z$ has kernel the diagonal $E$ and restricts to $z$ on $H$. Multiplication by $z$ on $C$ is onto since it is an isogeny and $C$ is divisible. For every element of $B$ subtract the image of a member of $C$ to kill its projection to $C$ under $z:R\to H$. The remaining class comes from $H^1(F,E)$ and hence from $W$ by exactness and Shapiro. Take the primary component. The image subtracted was divisible. Further, $B_{\rm div}$ is the sum of the images of $T_{\rm div}$ and $C$, by the isogeny $E\times H\to R$ and divisibility.

Thus a class of $W$ mapping to zero in $B_0$, after subtraction from $T_{\rm div}$, has restriction coming from some $u\in C[z]$. Lift $u$ to the $z$-Selmer group, which is the switched group. The embedding $H[z]=E[p^M]\to R$ is diagonal, so its elliptic image in $U$ has exactly the same restriction. The remaining kernel of restriction on the entire Weil–Châtelet group is also contained in $U$. It is the projection of $H(F)^\wedge_p/zH(F)^\wedge_p$ by the cyclic inflation calculation of the row theorem. Conversely $U$ maps into the image of $C$, hence into $B_{\rm div}$. This proves (2), including the trivial action of rotations.

## The rational strict case

Now $U=0$ since the switched line is represented by rational points. Abbreviate $m=p^M$ and write $f_M=\log_p|T_0[m]|$. Then $B_0=W/T_{\rm div}$ and restriction embeds $T_0$. At each of the $n+1$ conductors the local elliptic kernel is a copy of $\mathbf Z/m$ in each sign. Elsewhere the local kernel is zero by unramified good norm surjectivity and the fixed bad-place exclusions. At a conductor this follows either by local norm duality or by the two split finite and transverse coordinates for the constant $E[m]$. In particular $mW\subset T$.

On $W[m]$ the attainable localizations are exactly the annihilator of the corresponding ordinary Selmer rows by finite Poitou–Tate. Lift the elliptic classes through $E[m]$, relaxing the ordinary condition just at the conductors, and project modulo the finite condition there. In the positive sign the order of the ordinary Selmer group is $p^{(2+\delta)M+f_M}$ and the joint kernel has order $m$. The negative point row has order $m$. Thus
$$
 \begin{aligned}
 \log_p|W[m]^+|&=\delta M+f_M+(n+1)M-((2+\delta)M+f_M-M)=nM,\\
 W^-&\simeq(\mathbf Z/m)^n.
 \end{aligned}
$$
Here the negative row is primitive and $W^-$ is already killed by $m$. Divisibility of $T_{\rm div}$ permits any element of $(W/T_{\rm div})[m]$ to be represented in $W[m]$, so $\log_p|B_0^+[m]|=(n-\delta)M$.

Trace on reduced groups is onto $T_0$ by adjointness to the injection of $T_0$ and perfection of the reduced Cassels–Tate pairings. Restricting that trace gives multiplication by $m$ since rotation acts trivially. Thus $mB_0^+=\operatorname{res} T_0$. Every factor of $T_0$ must come from one of length $M+a_i$ on the positive side. These factors already use the entire $(n-\delta)M$ length killed by $m$, leaving no additional shorter factor. This proves (1).
