# The same residual Kummer class on arbitrarily large affine families through a specified short split circle

**已证明。** 固定一个真实分裂短圆 $L_0/K$，保持原来的全部 $137$ 标记、两条 $32$ 旗以及指定的首个研究素数 $p$。对每个 $m$，可以在独立的新分裂正则圆中取一个 $m$ 维特征子空间 $W$，使得每条 $\eta_0\eta,\ \eta\in W$ 的忠实通常因子都具有同一原整 Heegner 深度、同一条非零基域残 Selmer 直线，且其全通常 $p$ 主 Tate–Shafarevich 群被 $p$ 杀掉。在共同未删层上，适当的一个共同归一化给出的残类逐元素相同。若原首类的 Weil–Châtelet 像非零，则这些不同的实际度 $p$ 子域均分裂同一个指定类。

## The full array through one prescribed circle

Use $K=\mathbf Q(\sqrt{-7})$, $E=E_{137}$ and the exact short split-circle hypotheses. Let $q_0$ be the specified short prime, let $L_0$ be its actual ring-class degree-$p$ field, $C_0=\operatorname{Gal}(L_0/K)$, and let $\eta_0$ be a fixed faithful label with $\eta_0(t_0)=\zeta_p$. Put $e=p-1$, $\pi=\zeta_p-1$, $k=\mathbf F_p$. Write $w_0$ for the depth of the original completely marked Hall point in $A_{L_0}(K)_p$, and $r=w_0+1$. The integral leading-character trace on this circle has exact depth $r$. We use $r<e$: on the actual common short circles the long residual orbit estimate gives $e-w_0>1$ for all sufficiently large study primes. [The complete inert and split short points](R1082-common-study-primes-for-the-complete-inert-and-split-short-hall-points.md) and [the length theorem for the complete split point](R1082-the-complete-short-split-circle-heegner-point-bounds-the-length-of-its-faithful-usual-tate-shafarevich-group.md)

Take $D$ additional distinct regular primes $q_i$ with $p\parallel q_i-1$, splitting in $K,I=\mathbf Q(i),\mathbf Q(\sqrt{137})$, and $a_{q_i}(E)\ne2\bmod p$. There are arbitrarily many for the fixed $p$: choose a norm-one element of the residual Gaussian Cartan different from $1$ and lift its determinant to $1+p\bmod p^2$ by a principal local unit. At large $p$ Gaussian reciprocity supplies these units, in both factors when $p$ splits in $I$. The ramification-disjoint fixed ring-class and CM fields permit imposing the $K$ and real $137$ splittings. Equivalently one may use any of the already constructed regular split rows with these properties. No shortness is claimed for the new primes. Write $U$ for the compositum of the degree-$p$ fields, $G=\mathrm{Gal}(U/K)=k^{D+1}$. These factors are independent by their different ramified primes (or by the ring-class sequence for the class-number-one field with units $\{\pm1\}$). Choose generators $t_i$, with $t_0$ always the same generator as above.

At conductor $137\prod_{i=0}^D q_i$ take the actual marked CM point, complete the original quadratic genus sum at $137$, descend by its fixed twisting map, and take the prime-to-$p$ Hall traces at every $q_i$. Use both $32$ flags with their original anti-conjugate sign. Denote the resulting point in $E(U)_p$ by $P_U$. Equivalently use the single oriented branch and then the operator $1+g_{32}$ furnished by Fricke and the horizontal degree-$32$ ideal. The quadratic $137$ sign of that ideal is positive. The operator is an integral unit on all the characters used here, including the trivial character. All fixed torsion has been cleared. For $\mathbf a=(a_1,\ldots,a_D)\in k^D$, let $L_{\mathbf a}$ be the degree-$p$ field cut out by $(1,\mathbf a)$, so the image of $t_0$ is the same preferred generator $t$ in every quotient. Define in the single free $\mathcal O$-module $\mathscr P=E(U)_p\otimes_{\mathbf Z_p}\mathcal O$, $\mathcal O=\mathbf Z_p[\zeta_p]$,
$$
 \Theta(\mathbf a)=\sum_{g\in G}\zeta_p^{-(g_0+\sum_i a_i g_i)}gP_U .
 \tag{1}
$$
Here $\Theta(\mathbf a)$ belongs to the eigentensor with $g$ acting on point coordinates by multiplication by $\zeta_p^{g_0+\sum a_i g_i}$. There is no division by the order of a stabilizer; the unweighted sums along the kernel of the character are retained. The point module has no $p$-torsion by disjointness of its odd ring-class extension from the elliptic division field, with the fixed $137$ twist trivialized before applying the disjointness to $E_1$.

At $\mathbf a=0$ every new prime is traced out. For split auxiliary $q_i$ the actual norm is $a_{q_i}(E)-\sigma_{\mathfrak q_i}-\sigma_{\bar{\mathfrak q}_i}$, from the two horizontal branches and the other descending neighbors. On any character unramified at that prime its value reduces to $a_{q_i}(E)-2\ne0\bmod p$. Thus $\Theta(0)$ is the original integral character trace times a unit, including any tame unit from the choice of twisting map. Its $\pi$-valuation is precisely $r$ even in $\mathscr P$. Indeed $E(L_0)_p\hookrightarrow E(U)_p$ is saturated since $E(U)[p]=0$, and multiplication by $\pi$ cannot change the eigencondition in a torsion-free lattice. The same saturation holds for every $L_{\mathbf a}$. If some $a_i=0$ the trace at that prime can be removed by the displayed unit to recover the primitive-conductor object. At primes where $a_i\ne0$ the character is genuinely ramified. All these operations retain the entire physical $137$ packet.

## From an integral eigentensor to the common residual Selmer group

We give the diagonal normalization. For any of these fields $J/K$ let $t$ be the image of $t_0$, and $A_J=\ker(\mathrm{Res}_{J/K}E\to E)$. Multiplication by $t-1$ identifies $\mathcal O=\mathbf Z_p[t]/(1+\cdots+t^{p-1})$ with the integral augmentation ideal. Consequently each integral eigentensor $b\in\mathscr P$ with the prescribed character corresponds to a unique $T\in A_J(K)_p$. To see integrality without an idempotent, represent $\mathcal O$ as the quotient of the group ring, multiply by $t-1$ in this quotient-to-ideal isomorphism and then read the identity coordinate of the resulting equivariant $p$-tuple of points. Its other coordinates are the conjugates of $T$, whose sum is zero. Conversely an equivariant sum-zero tuple is recovered by the inverse integral isomorphism. The kernel of $G\to\operatorname{Gal}(J/K)$ fixes every point coordinate, so the calculation in $E(U)_p$ agrees with the one in $E(J)_p$.

In the rational faithful point space put $H=T/(t-1)$. The tensor for $T$ is
$$
             b=\sum_{i=0}^{p-1}t^iH\otimes\zeta_p^{-i}.
$$
Now $N_tH=0$. To reduce $b$ modulo $\pi$, first eliminate the coefficient $\zeta_p^{p-1}$ using $1+\zeta_p+\cdots+\zeta_p^{p-1}=0$. The excluded index is $i=1$. Each remaining coefficient $t^iH-tH$ is integral. Adding these coefficients gives
$$
            \bar b=N_tH-ptH=-\frac{pt}{t-1}T
                        \quad \text{in }E(J)_p/p .
 \tag{2}
$$
For the global $(t-1)$-Kummer class $y(T)$, identify $A_J[t-1]=E[p]$ by the **diagonal** embedding in the restriction of scalars. If $(t-1)V=T$ in $A_J(\overline K)$, then $pV=(p/(t-1))T$. At $J$ the identity component of $V$ is a $p$-division point of the identity component of this last expression. It follows that $\mathrm{res}_J y(T)$ is exactly the $p$-Kummer class of $(p/(t-1))T$. Also $(t-1)(p/(t-1))T=pT$, and so (2) gives the equality, with sign,
$$
                    \kappa_p(\bar b)=-\mathrm{res}_U y(T).
 \tag{3}
$$
The argument with completed point lattices is obtained by reducing integral points at finite precision before passing to the completion. Changing from $t-1$ to $z=t^{1/2}-t^{-1/2}$ multiplies the isogeny by $t^{-1/2}$, acting trivially on the diagonal $E[p]$.

Every such $y(T)$ is in the *usual* $\mathrm{Sel}_p(E/K)$. At the primes where $J/K$ ramifies the residual local group vanishes by regularity. At unramified good places, including those above $p$, restriction on the local Weil–Châtelet group is injective: norm on the dual elliptic points is onto, by finite-field Lang and the unramified formal trace. Hence $A_J(K_v)_p=(t-1)(\operatorname{Res}_{J/K}E)(K_v)_p$. For $T=(t-1)B$ a local division is given by $B-\mathrm{diag}(\mathrm{Tr}B/p)$ in the norm kernel, where the diagonal component denotes a chosen division point. Its Kummer is the negative of the ordinary $p$-Kummer class of the trace. At split places the same formula applies on the product, and at the bad places $2,137$ the residual local group is zero for the allowed $p$. These observations prove the required inclusion in the original local conditions and also show equality when needed. Restriction on $H^1(K,E[p])$ to $U$ is injective since $E(U)[p]=0$.

## Keeping an entire nonzero vector in a fixed dimensional space

For $0\le j\le r$ let $C_j(\mathbf a)\in E(U)_p/p$ be the coefficient of $\pi^j$ in (1) modulo $\pi^{r+1}$. The expansion is literal since $r+1\le e$ and $\mathcal O/\pi^{r+1}\simeq k[\pi]/(\pi^{r+1})$. Each coordinate of $C_j$ is a polynomial of total degree at most $j$: expand $(1+\pi)^{-g_0-\sum a_i g_i}$ by integral binomial coefficients and reduce. The denominators $j!$ are units. Different integer lifts of the finite-field indices give the same coefficients. We have $C_j(0)=0$ for $j<r$ and $C_r(0)\ne0$.

Suppose that on a linear subspace through $0$ the coefficients below $j$ have already been made zero. Then $\Theta(\mathbf a)/\pi^j$ is integral there and is still an eigentensor. Applying (3) to it, the Kummer of the *whole* vector $C_j(\mathbf a)$ belongs to
$$
                         \mathrm{res}_U\mathrm{Sel}_p(E/K).
$$
This space has dimension $s=\dim_k\mathrm{Sel}_p(E/K)$, independent of $D$. Since point Kummer on $E(U)_p/p$ is injective, the vectors $C_j(\mathbf a)$ on this subspace span a space of dimension at most $s$. Choose coordinate linear forms on this span and extend them linearly to $E(U)_p/p$. Thus imposing $C_j(\mathbf a)=C_j(0)$ requires at most $s$ scalar polynomial equations of degrees at most $j$. It does not require as many equations as the growing Mordell–Weil dimension over $U$.

Here is the finite-field count that allows a flat of any prescribed dimension. Given at most $s$ polynomials of degree at most $b<p$ on $k^D$, a linear subspace of dimension $d$ on which they have their values at $0$ extends by a vector $v$ if the coefficients of every positive power of $t$ in $F(u+tv)$ vanish identically in the $d$ coordinates of $u$. For the $t^h$ coefficient there are at most $\binom{d+b-h}{d}$ monomials, each coefficient of degree at most $h$ in $v$. On a fixed complement of the subspace, the sum of degrees of the equations is at most $s\sum_{h=1}^b h\binom{d+b-h}{d}$. When the complement dimension exceeds this number, Chevalley–Warning supplies a nonzero solution because $0$ is already a solution. This proves the extension claim; restricting a polynomial of degree $<p$ to the subspace has its usual polynomial meaning over $k$. Iterating gives a prescribed output dimension for sufficiently many input directions. Choose initial $D$ sufficiently large by working backwards through the *finite* list $j=0,\ldots,r$, with this same bound $s$ at every stage. Apply the construction successively: for $j<r$ impose zero, and at $j=r$ impose the complete nonzero vector $C_r(0)$.

On the resulting $m$-dimensional subspace $W\subset k^D$, every $\Theta(\mathbf a)$ has exact valuation $r$ and
$$
          \pi^{-r}\Theta(\mathbf a)\bmod\pi
                 =\pi^{-r}\Theta(0)\bmod\pi
                      \quad\text{in }E(U)_p/p .
 \tag{4}
$$
The integral point corresponding to the eigentensor on each side is primitive by (3), saturation and (4). The resulting original residual Kummer classes in $H^1(K,E[p])$ are **equal**, since restriction is injective. On the common level their value differs from the $L_0$ primitive-conductor normalization by the fixed nonzero residue of the product of its imprimitive Euler factors. Multiplying every point by the inverse of this single scalar normalizes the common value to that of $L_0$. When each point is further expressed at its own minimal conductor its extra factors are explicitly $a_{q_i}(E)-2\bmod p$ for the absent $i$. They preserve the same residual line. Any two choices of faithful generator within its true rank-one lattice also give the same line. In particular the complete signed Hall parents at minimal conductor have depth $w_0$, since the integral character trace is $(t-1)$ times the parent and all omitted Euler factors are units.

## Actual usual ramifications of the construction

Apply the length proof on each $J=L_{\mathbf a}$. The fixed conductor there is $137q_0\prod_{a_i\ne0}q_i$ and the faithful character is the single order-$p$ character cut out by $(1,\mathbf a)$, including the fixed quadratic genus at $137$. Every newly ramified place is regular with vanishing local $H^1$. The finite character field is still disjoint from the $E_1$ division field by the same disjoint finite ramification sets. The true initial Heegner term has exact integral depth $r$ by (4), so the same auxiliary-row induction yields
$$
  \operatorname{rank}_{\mathcal O} A_J(K)_p=1,\qquad
  \Sha(A_J/K)[p^\infty]\simeq M_J\oplus M_J,\qquad
  \operatorname{length}_{\mathcal O}M_J\le r,\qquad p\,\Sha(A_J/K)[p^\infty]=0 .
$$
For each such field all local point norms on $p$-completions onto $E(K_v)_p$ are surjective: this was proved above at unramified good places; at the ramified and fixed bad places the target is zero. The exact sequence of abelian varieties for the norm kernel thus gives
$$
 0\longrightarrow E(K)_p/N_{J/K}E(J)_p
 \longrightarrow\Sha(A_J/K)[p^\infty]
 \longrightarrow\ker\big(\mathrm{cor}:\Sha(E/J)[p^\infty]\to\Sha(E/K)[p^\infty]\big)
 \longrightarrow0.
$$
In particular $p(t-1)\Sha(E/J)[p^\infty]=0$ and $(t-1)^{r+1}\Sha(E/J)[p^\infty]=0$. Since $r+1\le p-1$, expanding $N_t=\sum_{i=0}^{p-1}(1+(t-1))^i$ gives $\mathrm{res}\circ\mathrm{cor}=[p]$ on the whole original usual $p$-primary group over $J$.

Finally the image of the primitive $(t-1)$-Kummer line in the Weil–Châtelet group is exactly the cyclic capitulation kernel over $J$. Indeed this kernel is $A_J(K)_p/(t-1)E(J)_p$ and a generator is represented by the genuine primitive faithful point. If the common line has nonzero Weil–Châtelet image, *every one* of the $p^m$ degree-$p$ subfields just constructed kills that very class. If the common line is the Kummer of an original point, all their point norm images modulo $p$ contain this same line, by the norm-kernel Kummer sequence. The center $L_0$ is unchanged throughout. These statements do not assert that a preassigned different Sha element capitulates or that the original Sha group is finite.
