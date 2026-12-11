# A two-step bound for every higher elementary divisor of the actual ball

Keep the common ambient free module and notation of [the reduction rank theorem](R2119-the-exact-reduction-rank-of-the-whole-ball-in-the-exceptional-isogeny-tree.md), including the root. Put
$$
             \mathcal S_i=\operatorname{Sat}(\mathcal U_i),\qquad
             D_i=\mathcal S_i/\mathcal U_i,\quad D_i=0\ (i\le0).
$$
The convention at zero agrees with root saturation. For $i\ge0$ identify $D_i$ with its image in $D_M$ by inclusion: distinct sphere spans are independent in characteristic zero, so this inclusion is injective.

**Theorem.** For $2\le i\le M$,
$$
                              p D_i\subset D_{i-2}.                           \tag{1}
$$
In particular the exponent of $D_M$ divides $p^{\lceil M/2\rceil}$. The number of its elementary divisors divisible by $p^j$ is at most
$$
            w_N\,c_{M-2(j-1)},\qquad
         c_t=\begin{cases}
           0&t\le0,\\
           p-2&t=1,\\
           n(p-1)p^{t-2}-2&t\ge2.
        \end{cases}                                                         \tag{2}
$$
Equality holds for $j=1$. The estimate uses the actual first two projective fields even when the first congruence image is cyclic.

## 1. A restriction on the outer component of an integral point

Let $\mu$ denote the residual multiplicative Kummer projection over the common field. We claim for $i\ge1$ that
$$
     z\in\mathcal S_i,\quad\mu z=0
              \quad\Longrightarrow\quad z\in\mathcal S_{i-1}+\mathcal L_i.    \tag{3}
$$
Use the translating element $\tau$ of [maximal fixed-distance rank](R2119-maximal-fixed-distance-rank-for-arbitrary-exceptional-pairs-and-failure-of-joint-saturation.md). Write $s=p^{i-1}$, $d=(p-1)s$, $T=\tau-1$, $\sigma=\tau^s$. The norm $1+\sigma+\cdots+\sigma^{p-1}$ acts as $p$ on the lower rational spans and zero on the outer span. It follows that
$$
                    pz=P+Q,\qquad P\in\mathcal L_i,\quad Q\in\mathcal S_{i-1}
$$
by separate saturation. The reduction $\bar P$ is fixed by $\sigma$ and hence lies in $B_i$, the span of the last derivatives. For each vertex $v$ of distance $i$ use one marking map $X_v$ on the siblings. We can thus write
$$
                     \bar P=\sum_v(\sigma-1)^{p-2}\bar X_v(w_v).
$$
The $w_v$ range over the direct sum of the reduced sibling modules. One can argue separately on each type and each multiplicity coordinate by equivariance. More explicitly all maps from the same simple auxiliary module use identical transported vectors, so their relations on arbitrary inputs are obtained by tensoring relations on multiplicities with that module. Choose any lifts of these inputs.

On each outer vertex $(\sigma-1)^{p-1}/p$ is integral in the translation ring $\mathbf Z_p[\sigma]/(N_\sigma)$ and has constant residue $-1$ modulo $\sigma-1$ by the cyclotomic equation. The map $\mu$ is unchanged by this last translation on the outer vertices. The equation for $pz$ therefore gives
$$
                    0=\mu((\sigma-1)z)=-\sum_v\beta_v(w_v),
$$
where $\beta_v=\mu X_v$. The error $p\mathcal L_i$ in $P$ makes no contribution because after division it is acted on by $\sigma-1$. For $i=1$ the $\beta_v$ are independent by [the multiplicative relation theorem](R2119-exactly-one-relation-on-each-higher-sphere-of-multiplicative-projections.md), so $P\in p\mathcal L_i$, giving (3). For $i\ge2$ only a common vector $w_v=w$ can remain.

## 2. Excluding the common vector

Choose one vertex over each initial line $x$ at distance $i$, together with its predecessor, and choose the other markings by $\tau$-translation over each $x$. For $h=i,i-1$ let $X_h$ be the sum of the $n$ chosen representatives at distance $h$, evaluated on the same lift of $w$. We can take the representative of $\bar P$ to be $T^{d-1} X_i$ by the top operator identity of maximal fixed-distance rank. Moreover
$$
            Z=\big(T^{d-1}X_i-T^{d_{i-1}-1}X_{i-1}\big)/p
$$
is integral by [the common rooted derivative](R2119-one-and-the-same-pointed-modular-unit-for-every-cyclic-derivative.md). Indeed the power of the normalized translation realized by $\tau^{p^{h-1}}$ over a given $x$ is the same at both distances, being the same first lower left matrix entry. The common-scalar ambiguity of the Kummer formula disappears over the projective field as in §3 of maximal fixed-distance rank. Thus $z-Z$ lies in $\mathcal L_i+\mathcal S_{i-1}$.

For $d_h=(p-1)p^{h-1}$ write
$$
                \Phi_{p^h}(1+T)=T^{d_h}+p f_h(T),
                       \qquad f_h\in\mathbf Z[T],\quad f_h(0)=1 .
$$
The left side kills the entire $h$-th layer. Apply $\mu T^{s-1}$ to $Z$. The upper contribution is $-T^{s-2} f_i(T)\mu X_i$, which equals $-T^{s-2}\mu X_i$ since $T^{s-1}\mu X_i=\sum_x\gamma_x(w)=0$ in the notation of the multiplicative relation theorem. The lower contribution is zero since $T^{s-2}\mu X_{i-1}=0$ by $s-2\ge s/p$ and the permutation cycle lengths there. For the error in $\mathcal L_i$ the result is in the span of the $\gamma_x$. For the error in $\mathcal S_{i-1}$ the operator $T^{s-1}$ modulo $p$ is the reduction of $1+\tau+\cdots+\tau^{s-1}$. On this lower rational span the latter operator lands in the root span and therefore on integral points in $\mathcal L_0$, by root saturation. Its projection is in the image of $\beta_0$.

If $w\ne0$, the vanishing of $\mu z$ would now give precisely the extra relation excluded in §§2–4 of the multiplicative relation theorem:
$$
                    T^{s-2}\mu X_i\in\langle\beta_0,\gamma_x:x\rangle .
$$
The exclusion there is an exclusion in the sum of the actual sibling images by absolute simplicity and independence of the auxiliary action. This contradiction proves (3).

## 3. The two-step inclusion

Now take any $z\in\mathcal S_i$, $i\ge2$, without assuming $\mu z=0$. Use the same norm to write $pz=P+Q$ with $P\in\mathcal L_i$, $Q\in\mathcal S_{i-1}$. The image of $P$ modulo $p$ still lies in $B_i$ since it equals $-\bar Q$, fixed by the last translation. In particular $\mu Q=-\mu P=0$. Apply (3) one level lower, obtaining $Q\in\mathcal S_{i-2}+\mathcal L_{i-1}$. This is (1).

The group $D_1$ is killed by $p$ by the first norm argument in the reduction rank theorem. Iterating (1) therefore proves the exponent bound. The number of elementary divisors divisible by $p^j$ is the minimal number of generators of $p^{j-1}D_M$. This is bounded by that of $D_{M-2(j-1)}$ since it is a subgroup of that finite abelian $p$-group. The first counts for these groups are exactly $w_N c_t$ by the reduction rank theorem, proving (2).

The argument gives upper bounds at all heights. It only uses last translations and actual Kummer classes, without assuming that the reductions of arbitrary divisions are themselves represented by nearby unscaled markings.
