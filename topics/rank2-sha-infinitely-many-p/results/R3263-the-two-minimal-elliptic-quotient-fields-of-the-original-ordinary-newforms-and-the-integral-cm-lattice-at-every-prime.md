# R3263 — The two minimal elliptic quotient fields of the original ordinary newforms and the integral CM lattice at every prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-two-minimal-elliptic-quotient-fields-of-the-original-ordinary-newforms-and-the-integral-cm-lattice-at-every-prime.md)。以下保留全部证明正文。

# The two minimal elliptic quotient fields of the original ordinary newforms and the integral CM lattice at every prime

Write $K=\mathbf Q(\sqrt{-3})$, $E=E_1/K$, and fix the embedding at $\pi$ for a sufficiently large split study prime $p=\pi\bar\pi$. For $D=B,C$ use the actual primitive ordinary newform quotient $A_D=A_{D,p}^+$ from the [fixed modular logarithm](../notes/2026-12-13-one-fixed-ordinary-modular-logarithm-for-the-entire-inverse-weight-diagonal-and-the-exact-gauss-cost-at-every-wild-depth.md). Its inducing character at a principal ideal is
$$
 \xi_D((\beta))=\delta_D((\beta))\,\beta/\omega(\beta),\qquad
 \delta_B=\Omega^{-1},\quad\delta_C=1.
$$
Here $\omega$ takes the Teichmüller lift at the chosen ideal. There exists one old positive integer $M$, independent of $p$, for which the following holds. Use ray class fields $H_0=K_{(M)}$, $H_1=K_{(M)\mathfrak p}$, $H_2=K_{(M)\bar{\mathfrak p}}$, and $H=K_{(Mp)}$, with $\mathfrak p=(\pi)$. Then $H_1,H_2$ are linearly disjoint cyclic extensions of $H_0$ of degree $p-1$, and $H=H_1H_2$.

Put $d=\varphi(p-1)$. Both $A_D$ have dimension $d$. For every number field $L$ containing $H_0$, with a fixed algebraic closure, one has
$$
 \dim_K\operatorname{Hom}_L^0(A_D,E)
    =\frac d2\big({\bf1}_{H_1\subset L}+{\bf1}_{H_2\subset L}\big).
                                                                         \tag{1}
$$
The superscript means tensoring homomorphisms with $\mathbf Q$, and $K$ acts through the target. The $d/2$ maps over $H_1$, after algebraic scalar extension, account for the ordinary differential in its specified coefficient embedding and the other embeddings fixing $K$. The other half becomes available over $H_2$. In particular a full elliptic product up to isogeny requires the whole degree-$(p-1)^2$ extension over $H_0$.

Over $H$ there is an isogeny
$$
             A_D\longrightarrow E^d
$$
whose kernel is killed by $Mp$. For $B$ the isogeny can be taken with degree prime to $p$. For $C$ the direct computation on the original newform Tate lattice bounds its $p$-primary kernel by order $p^2$, supported only at the identity and complex-conjugate diamond embeddings. This last upper bound allows the trivial kernel.

## Fields and the action on geometric homomorphisms

Take $M$ divisible by $6$, all fixed old conductors, and the conductor of $E$, such that an ideal with generator $\beta\equiv1\bmod M$ has $\psi_E((\beta))=\beta$ and $\delta_D((\beta))=1$. Enlarge it so only the identity among the global units is $1\bmod M$. The ray presentation, class number one, and the Chinese remainder theorem now identify $\operatorname{Gal}(H/H_0)$ with $(\mathbf F_p^\times)^2$. Its two characters $x,y$ send the ideal with old-normalized generator $\beta$ to $\omega(\beta),\omega(\bar\beta)$, respectively. They cut out $H_1$ and $H_2$ over $H_0$.

The Fourier coefficients of both newforms lie in $F=\mathbf Q(\mu_{p-1})$, since $K$ and all their old cubic values are contained in $F$. The values of their nebentype on the $p$-diamonds are all of $\mu_{p-1}$ by the inducing formula on rational ideals, taking identity at the old levels. These values belong to the Fourier coefficient field, also by the Hecke quadratic relation at good primes in the appropriate classes. Thus that field is $F$ and the newform quotient has dimension $d$.

For each embedding $\sigma_a$ of $F$ with $a\in(\mathbf Z/(p-1))^\times$ its two-dimensional representation over $K$ is the sum of $\sigma_a\xi_D$ and $\sigma_a(\xi_D^c)$, using the associated adic characters, where $c$ conjugates ideals. This follows by comparing the good split and inert Euler factors of the theta induction with the modular Tate representation; semisimplicity and Chebotarev give the identification. Over $H$ the two characters are the two characters of $E$, in possibly reversed order. Hence $A_D$ is $H$-isogenous to $E^d$ by the isogeny theorem. All geometric homomorphisms from $A_D$ to $E$ are then defined over $H$, since all endomorphisms of $E$ are defined over $K$. [Ribet, §4](https://math.berkeley.edu/~ribet/Articles/annalen_253.pdf), [Faltings, isogeny theorem](https://doi.org/10.1007/BF01388432)

To compute descent, choose the embedding of the central $K$ on the target corresponding to $\psi_E$. Over $H_0$ the source line having that infinity type in the $\sigma_a$ summand is $\sigma_a\xi_D$ when $\sigma_a|_K=1$, and $\sigma_a(\xi_D^c)$ otherwise. Dividing by $\psi_E$ leaves $x^{-a}$ in the first case and $y^{-a}$ in the second. For instance the second uses $\sigma_a(\bar\beta)=\beta$ and evaluates the Teichmüller factor of the conjugate ideal before applying $\sigma_a$. These are the inverse characters on scalar-extended homomorphisms to $E$. Indeed after restriction to $H$ a homomorphism in the chosen target embedding is free to take the unique matching line to the target. The two characters of $E$ on $G_H$ are distinct by their infinity types. This accounts for all $d$ geometric homomorphism dimensions after scalar extension. Invariants under $G_L$ give (1), since $\gcd(a,p-1)=1$ in every case and half of the embeddings fix $K$. Equivalently pullback of the target differential identifies these lines with their corresponding modular eigenlines over the algebraic closure. This compares the specified differential after allowing algebraic coefficients on the homomorphisms.

## A central order on the original integral lattices

Use any one of the preceding $H$-isogenies to transport the scalar central $K=\operatorname{End}^0(E)$ onto $A_D$. It is independent of the isogeny, since scalar matrices are central. Write $T_\ell=T_\ell(A_D)$. We claim that $(\mathbf Z+Mp\mathcal O_K)T_\ell\subset T_\ell$ at each $\ell$. For $\ell\mid Mp$, choose $\tau$ with $\mathcal O_K=\mathbf Z[\tau]$ and use the ideal generated by $c_0=1+Mp\tau$. It is coprime to $Mp\ell$, trivial in the ray group, and its Artin action on the $\ell$-adic Tate module of $E$ is $c_0$, in arithmetic Frobenius convention. One can take a lift of this Artin element from $G_K$, using the abelian CM representation and the ray quotient simultaneously. It lies in $G_H$, so on $A_D$ its action is the same central $c_0$. Subtracting the identity gives the claim. Using inverse reciprocity gives the same stabilizer. For $\ell\nmid Mp$, choose $c_0\equiv1\bmod Mp$ whose reduction modulo $\ell$ is a unit generating $\mathcal O_K/\ell$ as an algebra. At a split $\ell$ choose distinct nonzero entries; the small primes $2,3$ already divide $M$. The identical Artin argument and Nakayama give stability under the entire $\mathcal O_K\otimes\mathbf Z_\ell$.

Let the complex period lattice of $A_D$ be $\Lambda$ in the scalar holomorphic CM realization. The Tate lattice inclusions just proved give $Mp\,\mathcal O_K\Lambda\subset\Lambda$ by comparison with all finite completions of the homology lattice. Passing to $\mathcal O_K\Lambda$ gives an isogeny killed on its kernel by $Mp$. The finite kernel is $G_H$-stable by the central action on the Tate lattices, so the quotient is defined over $H$. The saturated lattice is a free $\mathcal O_K$-module of rank $d$ since $\mathcal O_K$ is a PID. Its $\mathcal O_K$ basis spans the complex tangent space, and thus is also a complex basis. This identifies the new torus with $E^d$ over the algebraic closure. This isomorphism descends to $H$ because all geometric rational homomorphisms to $E^d$ are defined there; integral homomorphisms inject into the rational ones.

## The original study-prime lattice

At $p$ the diamonds of order $p-1$ split $T_p$ integrally into $d$ rank-two lattices, one per embedding $\sigma_a$ of $F$. Their projectors have denominator prime to $p$. On each rational summand the two inducing lines are the two eigenspaces for the central $K\otimes\mathbf Q_p$. To prove integral splitting there it suffices to find a Galois operator on the lattice whose two eigenvalues differ by a unit, since its spectral projectors are then integral.

For $B$ choose a principal ideal with generator $\beta\equiv1\bmod p$ and $\Omega((\beta))$ a primitive cube root, by choosing the old ray class and the two $p$-residues independently. The ray generator can be taken prime to the relevant conductors. In this argument use $G_K$, which already acts diagonally on the inducing lines. Complex conjugation on $K(\sqrt[3]{3})/K$ inverts the cubic Galois group. Thus at the conjugate ideal the cubic value is inverted, while $\beta,\bar\beta$ and both Teichmüller values reduce to one. In each embedding the two eigenvalues have distinct reductions. This proves full saturation at $p$ on the original $B$ quotient.

For $C$ let the two nonzero residues of $\beta,\bar\beta$ vary independently and denote them by $x_0,y_0$. When $\sigma_a$ fixes $K$ the ratio of residual eigenvalues is $(x_0/y_0)^{1-a}$. When it conjugates $K$ the ratio is $(y_0/x_0)^{1+a}$. All components therefore split except possibly $a=1,-1$, respectively. On either exceptional rank-two lattice $L$ we already have $p eL\subset L$ for the central split projector $e$, by the order calculation and $p\nmid M$. Its saturation is $eL+(1-e)L$, and the quotient is $eL/(eL\cap L)$, killed by $p$ and generated by at most one element since $eL$ has rank one. This gives the asserted $p^2$ bound for the full kernel. The calculation locates the possible failure of integral saturation on this particular original lattice without deciding its presence in the two exceptional components.
