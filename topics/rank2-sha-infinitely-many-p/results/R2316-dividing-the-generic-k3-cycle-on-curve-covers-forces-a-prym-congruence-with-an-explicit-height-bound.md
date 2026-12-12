# R2316 — Dividing the generic K3 cycle on curve covers forces a Prym congruence with an explicit height bound

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-dividing-the-generic-k3-cycle-on-curve-covers-forces-a-prym-congruence-with-an-explicit-height-bound.md)。以下保留全部证明正文。

# Dividing the generic K3 cycle on curve covers forces a Prym congruence with an explicit height bound

Retain the non-CM $E=389\mathrm a1$, its primitive rational point $P$, and the nodal K3 divisor with normalization $\nu:E\to X$ of [R2312](../notes/2026-12-12-the-integral-zero-cycle-obstruction-after-principalizing-the-k3-residue-and-its-exact-generic-division-cost.md). Let $p>3$ be a sufficiently large study prime, $n=p^e$, and $Y:T\to E$ the $n$-covering specified by a usual Selmer class $y$. Its geometric linear part is $[n]$. In the applications its torsor class $\xi$ has exact order $n$ over $\mathbf Q$. We study divisibility after finite extensions of the function field which preserve the given number field of constants. The estimates depend directly on the Jacobian of the covering curve, including when its genus varies.

Let $K$ be a number field over which the data are defined. Assume that $P$ is primitive at $p$ in $E(K)/E(K)_{\mathrm{tors}}$ and that $E[p]$ is an absolutely simple $G_K$-module with scalar commuting algebra $\mathbf F_p$. These conditions hold for $K=\mathbf Q$ at the stated primes. They also hold at the moving minimal affine splitting fields used below. Let $C/K$ be smooth, projective and geometrically integral and $f:C\to T_K$ a nonconstant map of degree $d$. Its genus $g$ is positive. Put $J=\operatorname{Jac}(C)$, with its canonical principal polarization. Write
$$
 v=f^*:E\to J,\quad \Lambda=\operatorname{Hom}_K(E,J),\quad
 \langle u,w\rangle=u^\dagger w\in\operatorname{End}_K(E)=\mathbf Z.
$$
Here $\dagger$ is the transpose under the principal polarizations. The form is positive definite and symmetric, and $\langle v,v\rangle=d$ since $f_*f^*=[d]$ on $\operatorname{Pic}^0(T_K)=E$. The free lattice has rank $r$ between $1$ and $g$. Define $t$ by $v=p^t v_0$ with $v_0\in\Lambda-p\Lambda$. No assumption on $g$ relative to $p$ is required.

## An integral condition on the entire lattice

Suppose for $s\ge0$ that the cycle
$$
       s_f=\nu_*\big([Y(f(\eta_C))]-[O]\big)
                  \in\mathrm{CH}_0(X_{K(C)})
$$
belongs to $p^{e+s}\mathrm{CH}_0(X_{K(C)})$. Then
$$
             \langle\Lambda,v\rangle\subset p^s\mathbf Z.           \tag{1}
$$
In particular, if $t<s$ then $p^{s+t}\mid d$, and in general $p^{2t}\mid d$. At primes where the lattice is unimodular, (1) implies $p^{2s}\mid d$.

To prove (1), let $u\in\Lambda$ and temporarily choose over $\overline K$ a morphism $h:C\to E$ inducing $u^\dagger:J\to E$; an Abel map made using any geometric point of $C$ gives one. Any other such choice differs by translation. For a zero-cycle on $E^2_{K(C)}$ spread it to a codimension-two class on $C\times E_x\times E_y$. Intersect with the normalized Poincaré divisor pulled back along $(h,y)$ and push to $E_x$, subtract the analogous intersection along $(h,x)$ pushed to $E_y$, and take the degree-zero component. This gives a homomorphism
$$
                        \mathcal A_u:\mathrm{CH}_0(E^2_{K(C)})\to E(K).
$$
Indeed at each geometric vertical curve $C'\subset E_x\times E_y$ the two degree-zero contributions differ by the difference between a correspondence on $E$ and its Rosati transpose, evaluated at the point corresponding to $h$ of that vertical fiber. This difference is zero since $\operatorname{End}_{\overline K}(E)=\mathbf Z$. Changing $h$ by a constant has the same effect with the pushforward of the spread to $E_x\times E_y$ as correspondence. Chow localization and Galois invariance give the stated map, without requiring a $K$-rational Abel map.

Put $\epsilon(R)=[R]-[O]$ and abbreviate $V=Y\circ f$. As in R2312, the degree-four quotient correspondence pulls $s_f$ to $Z(P,V)=\epsilon(P)\boxtimes\epsilon(V)-\epsilon(V)\boxtimes\epsilon(P)$. We have
$$
                       \mathcal A_u(Z(P,V))=-6n\langle u,v\rangle P. \tag{2}
$$
In detail the degree of the normalized Poincaré divisor on $(h,V)$ is $\deg(V-h)-\deg V-\deg h$. Degrees here are pullback degrees of the origin bundle, zero for a constant map. Since $V_*=n f_*$, the expression is $-2n\langle u,v\rangle$ by the two mixed terms in the product of the morphism with its transpose. Thus the first contribution from $\epsilon(P)\boxtimes\epsilon(V)$ is $-2n\langle u,v\rangle P$. The subtracted term is $V_*h^*P=n\langle u,v\rangle P$. The values on switched factors are opposite, giving (2). Taking its image modulo torsion in $E(K)$ proves (1). Applying (1) to $v_0$ gives $p^{s-t}\mid\langle v_0,v_0\rangle$ when $t<s$, and $d=p^{2t}\langle v_0,v_0\rangle$ proves the stated degree divisibilities.

## The precise finite group shared with the complementary abelian variety

Choose a basis $u_1,\ldots,u_r$ of $\Lambda$ and let $\alpha:E^r\to J$ have these columns. Write $A$ for its image and $B=\ker(J\to A^\vee)$ for the complementary abelian subvariety, where the map is the principal polarization followed by the dual of $A\hookrightarrow J$. Its kernel is connected by dualizing the exact sequence for the quotient $J/A$. Then $\dim A=r$ and $\operatorname{Hom}_K(E,B)=\operatorname{Hom}_K(B,E)=0$. Indeed the independent maps to $J$ span its full $K$-isotypic factor of type $E$ in the rational isogeny category, and the polarization supplies the complementary factor. This assertion concerns isogeny over $K$; the complement may acquire extra elliptic subvarieties over extensions.

The isogeny $\alpha:E^r\to A$ has degree prime to $p$. Otherwise its kernel on $E[p]^r$ is nonzero. As a submodule of a direct sum of one absolutely simple $G_K$-module with scalar endomorphisms, this kernel then contains the image of $E[p]\to E[p]^r$ given by a nonzero scalar column $(c_i)$. Lift that column to integers. The homomorphism $\sum c_i u_i$ kills $E[p]$ so factors over $K$ through the isogeny $[p]$ on $E$, contradicting the basis property modulo $p$. In particular $v_0$ is injective on every $E[p^a]$.

Put $G=(\langle u_i,u_j\rangle)_{ij}$ and let $p^{a_1},\dots,p^{a_r}$ be its $p$-adic elementary divisors, permitting zeros among the exponents. Then, as finite $G_K$-modules,
$$
              (A\cap B)[p^\infty]\simeq
                          \bigoplus_{i=1}^r E[p^{a_i}].             \tag{3}
$$
Indeed $A\cap B$ is the kernel of the restriction of the principal polarization to $A$. Pulling it back by the prime-to-$p$ isogeny $\alpha$ preserves its primary kernel. The resulting homomorphism from $E^r$ to its dual is the integer matrix $G$ under the product principal polarization. The $p$-adic Smith normal form computes (3); invertible $p$-adic matrices act on all finite $p$-power torsion. This proof also identifies the particular subgroup relevant to $f$. If $a=s-t>0$, (1) implies that every $\langle u_i,v_0\rangle$ is divisible by $p^a$. Hence
$$
                 v_0(E[p^a])\subset A\cap B,\qquad
                 \max_i a_i\ge a.                                  \tag{4}
$$
To see the inclusion directly, $\alpha^\dagger v_0$ is exactly the column of these pairings. The map $A^\vee\to (E^r)^\vee$ dual to $\alpha:E^r\to A$ is an isomorphism on $p$-primary torsion. Thus the vanishing of the column on $E[p^a]$ places its image in $B$. This is an injection of the whole two-dimensional coefficient at the stated thickness. When the complement has dimension one it gives an isomorphism with the $p^a$-torsion of an elliptic curve which is not $K$-isogenous to $E$.

There is also a geometric strengthening when $r_{\mathrm{geom}}=\operatorname{rank}\operatorname{Hom}_{\overline K}(E,J)<p$, and the residual image over $K$ contains $\mathrm{SL}_2(\mathbf F_p)$. Let $K'/K$ be the common definition field of this geometric lattice. Its finite Galois group acts faithfully on a rational vector space of dimension $r_{\mathrm{geom}}-1$: split off the fixed line generated by $v$ using a Galois-invariant positive form. Consequently $[K':K]$ is prime to $p$, since a nontrivial rational representation of a cyclic group of order $p$ on which it acts faithfully has dimension at least $p-1$. The original mark remains primitive by the trace map on the torsion-free Mordell–Weil quotients. The residual image over $K'$ is a normal subgroup of index prime to $p$ in the old image, and contains $\mathrm{SL}_2(\mathbf F_p)$ since its elementary unipotents have order $p$ and generate that group. Apply (1)–(4) over $K'$; the content of $v$ at $p$ is unchanged because dividing the homomorphism by $p$ when possible gives a unique, hence $K$-rational, homomorphism. The resulting isotypic part is now the full geometric one, its orthogonal complement is defined over $K$ by uniqueness, and (4) gives an injection defined over $K$ into a complement containing no copy of $E$ even up to geometric isogeny.

## A single height bound for all the relevant primes

Let $D_K=[K:\mathbf Q]$ and
$$
   H_J=\max(1,\log D_K,h_F(J)),\qquad
   \Xi_J=\big((7g)^{8g^2}D_K H_J\big)^{2g^2},
$$
where $h_F$ is the stable Faltings height in the original normalization. For every finite collection $\mathcal P$ of primes where $E[p]$ is absolutely simple with scalar commutant one has
$$
                  \prod_{p\in\mathcal P} p^{v_p(\det G)}\le \Xi_J. \tag{5}
$$
In particular the product extends to all such primes. If maps to several torsors and applications of (1) take place on the same $C/K$, with one $s_p,t_p$ at each distinct prime, then
$$
         \sum_{p\in\mathcal P}(s_p-t_p)_+\log p
             \le\sum_{p\in\mathcal P}v_p(\det G)\log p
             \le 2g^2\log\big((7g)^{8g^2}D_K H_J\big).             \tag{6}
$$
The quantity controlling all primes in this bound is the height of the one actual Jacobian. For a single prime with $a=s-t>0$, it yields $H_J\ge p^{a/(2g^2)}/((7g)^{8g^2}D_K)$.

In fact every $K$-isogeny $\psi:J\to E^r\times B$ kills $A\cap B$. Its projection to $E^r$ kills $B$ and its projection to $B$ kills $A$ by the two Hom vanishings. Such an isogeny exists by Poincaré reducibility and the construction of $A$. Theorem 1.9(1) of Gaudron and Rémond supplies one of degree at most $\Xi_J^2$ using $J$ as the reference variety and $K$ itself as the extension in their theorem. On the other hand its kernel contains the groups (3) simultaneously for every $p$, giving the square of the product in (5) as a divisor of that single degree. This proves (5) and (6). See [É. Gaudron and G. Rémond, *Nouveaux théorèmes d'isogénie*, Mém. Soc. Math. France 176 (2023), Theorem 1.9](https://lmbp.uca.fr/~gaudron/art20.pdf).

For fixed $K$, bounded $g$, and a fixed finite set of places outside which $J$ has good reduction, Faltings's finiteness theorem for principally polarized abelian varieties gives a finite list of possible polarized $J$. Thus one finite exceptional set of primes suffices to make (1) imply $p^{2s}\mid d$ for all such covers, all torsors and all depths, subject to the original mark condition. Indeed use the finitely many fixed Gram determinants, or their bounded heights in (5). For one prime, the largest elementary-divisor exponent supplies a uniform additive bound on $s-t$ across this entire collection. See [G. Faltings, *Finiteness Theorems for Abelian Varieties over Number Fields*, statements (a)–(c)](https://www-fourier.univ-grenoble-alpes.fr/~lefourns/contenu/Zywina/Faltings.pdf).

## Genus one, moving constants, and the period of the target

For $g=1$ one has $A=J$, $B=0$, so all $a_i$ vanish and every cover buying $s$ additional powers satisfies $p^{2s}\mid d$. This holds for unpointed genus-one covers too. A separate period bound is useful before changing constants. Put $m=\operatorname{ord}(\xi|_K)$, an odd $p$-power. The degree of every closed point of $T_K$ is divisible by $m$ by corestriction. The canonical divisor of $C$ is represented by a $K$-rational divisor (take any nonzero rational differential defined over $K$). Its pushforward to $T_K$ has degree $2g-2$. It follows that
$$
                           m\mid(g-1).                              \tag{7}
$$
Thus any ramified geometric cover of $T_K$ has genus at least $m+1$ by Riemann–Hurwitz and (7). In particular over the original $\mathbf Q$ there is no ramified cover of genus between two and $p^e$ for an exact-order $p^e$ class. For maps from the same $C$ to torsors at distinct primes, the product of their respective residual periods over $K$ divides $g-1$. A constant field splitting $\xi$ makes precisely that factor in (7) disappear.

The genus-one bound has actual equality in the natural constant field from R2312. Suppose $\operatorname{ord}\xi=p^e$ and take $K=\mathbf Q(b)$ for any point $b$ of the finite affine zero fiber of $Y:T\to E$. Its degree is $p^{2e}$. The normal subgroup $G_{\mathbf Q(E[p^\infty])}$ acts transitively on that zero fiber. Given an element of $G_{\mathbf Q}$, a subsequent element of this normal subgroup can return its image of $b$ to $b$. Thus the $p$-adic linear image over $K$ is the same full linear group as over $\mathbf Q$. Moreover $P$ remains primitive at $p$ modulo torsion over $K$. If $P=pR$ modulo torsion there, first multiply by an integer prime to $p$ killing the prime-to-$p$ part of the torsion error. On the full $p$-power division field the resulting $R$ is a prime-to-$p$ multiple of a $p$-division point of $P$, up to a $p$-power torsion translate. Independence of the two translations on the affine zero fiber and the marked division fiber, proved in R2312, gives its pair with $b$ an orbit of size $p^{2e+2}$ under that normal subgroup. This contradicts $[K:\mathbf Q]=p^{2e}$ (alternatively the full residual image already forbids nonzero $p$-torsion over $K$).

Use $b$ as origin, so $T_K=E$ and $Y(t)=p^e t$. For the constant-preserving cover $f=[p^s]:E\to E$ the generic point value is $Y(f(t))=p^{e+s}t$. As $\nu_*([R]-[O])$ is a homomorphism of $R$, it follows directly that $s_f$ is $p^{e+s}$-divisible. This cover has degree $p^{2s}$, the minimum among all genus-one covers over $K$. It has precisely this divisibility depth: another step at the same cover would require $p^{2s+2}\mid p^{2s}$. This is an equality for the cycle on the K3 itself. An arbitrary cover claiming a smaller $p$-valuation of its degree must have $t<s$, must contain the actual subgroup (4) in its complementary abelian variety and must satisfy the height cost (6).

The inequalities give unconditional arithmetic constraints on attempts to principalize and then divide the actual generic cycle. They allow the square-degree covers furnished by multiplication and leave open the critical reduction of the principalized zero-cycle modulo $p^e$. The genus bound applies before constant splitting, whereas the optimal higher-divisibility example uses a moving constant field. Deriving the original usual-primary finiteness from these constraints still requires an independent construction that forces critical nonvanishing or forces division with costs violating them at infinitely many primes.
