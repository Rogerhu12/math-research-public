# The Sylow two-component of the real marking and the two ordinary disks at primes one modulo four

**Theorem (proved).** Let $p>37$, $p\equiv1\bmod4$ be a nonsplit-normalizer prime for a non-CM rational elliptic curve with $v_2(J)=0$ and $\operatorname{den}J$ a square. Write
$$
           G=\mathbf F_p^\times/\{\pm1\},\quad s=|G|=Nm,\qquad
                    N=2^{v_2(s)},\quad m\ \text{odd}.
$$
Then $(-7/p)=-1$. The equivalence
$$
                    \boxed{\,J<1728\ \Longleftrightarrow\
                                      J\equiv1\bmod4\,}                  \tag{1}
$$
holds if **either** of the following is true.

* The order of $[2]$ in $G$ is even. This includes every $p\equiv5\bmod8$.
* $4\mid N$ and there is a divisor $d_0$ of $m$ for which $-1\in\langle2\rangle$ modulo $d_0$ and, putting $L=4m/d_0$,
$$
               p>\left(4L^2/\varphi(2L)\right)^{\varphi(2L)/2}.           \tag{2}
$$
  In particular $d_0=m$ requires only $p>256$ with this bound.

Without either condition the actual label on the real locus still agrees in its Sylow two-component with the appropriate CM label, up to the choice of the end of the path, as made precise below. The proof uses nonsemisimple coefficients in characteristic two.

## 1. The comparison with matching dyadic residue

Take the CM reference $P_0$ of discriminant $-7$ if $J\equiv1\bmod4$, and $-28$ if $J\equiv3\bmod4$. The ordinary good model, trace calculation, uniqueness of the nonsplit marking, congruence modulo four, and Hilbert comparison in [the original comparison, §1](R2119-an-archimedean-exclusion-from-the-ordinary-dyadic-disk-and-the-signs-of-the-original-half-products.md) and [the two-disk argument, §2](R2119-the-two-ordinary-disks-determine-the-real-type-for-every-prime-three-modulo-four.md) use no parity assumption on $s$. They apply verbatim: trace $\pm1$ forces inertness and the difference of signatures of the adjacent signed ratios is orthogonal to every ordinary unit signature of $F=\mathbf Q(\zeta_p)^+$. Here and below signatures are sign exponents modulo two.

As before the lattice parameter is $it$ in type $+$ and $p/2+it$ in type $-$, and the diagonal form is $Q_h=(A/h)x^2+h y^2$. Now $A$ is nonsquare. For either type one may reverse the two ends. In positive type use $\tau\mapsto-1/\tau$, replacing $h$ by $A/h$. In negative type use
$$
                         \begin{pmatrix}
                          p&-(p^2+1)/2\\2&-p
                         \end{pmatrix}\in{\rm SL}_2(\mathbf Z).
$$
This gives $p/2+i/(4t)$, with new horizontal vector $2\tau-p$ in the old lattice, hence new $h$ equal to $4A/h$ modulo sign. Both operations change the square class in $G$ and preserve the marked point. The coordinates of the point are changed before transporting any transversals.

Keep the reference label $h_0$ fixed at the usual CM parameter (so $A/h_0^2$ is $7/4$ or $7$ respectively). Reverse the actual path if necessary so that
$$
                         [h/h_0]=[c]^2 .
$$
Our unconditional label assertion is that $[h/h_0]$ has odd order. Equivalently with $a$ primitive in $\mathbf F_p^\times$, $c=a^k$, we have $N\mid 2k$. Write $[2]=[a^b]$, $[A/h_0^2]=[a^d]$, so $d$ is odd. Use exponents $u_0,u$ equal to zero in positive type and one in negative type for the reference and the actual point respectively.

## 2. Folding the two axes

Use coefficients in $\mathbf F_2$ and encode a vector on colors $i=[4h_0a^j]$ by the polynomial with $j$-th coefficient its value there, in
$$
                         \mathcal R=\mathbf F_2[z,z^{-1}]/(1+z^s).
$$
Let $\varepsilon(x)$ indicate the upper half of the least positive representatives, $D_v(x)=\varepsilon(vx)+\varepsilon(x)$, and set
$$
                   U(z)=\sum_{j=0}^{s-1} D_a(a^j)z^j,\qquad
                   L_t(X)=(1+X^t)/(1+X)\quad(t\in\mathbf Z).
$$
The Laurent polynomial $L_0$ is zero. $U(1)=1$ by telescoping since $a^s=-1$. Also $D_a$ is the signature of the circular unit $(\zeta^a-\zeta^{-a})/(\zeta-\zeta^{-1})$ in the standard index. Its translates therefore test all correlations with $U$ regardless of the factor $4h_0$ in the indexing.

The signature difference of the adjacent ratios equals $(1+z^{-1})F(z)$ with
$$
 F(z)=U(z)^2
   \left\{ L_{-k}(z^{-2})+
          z^d\left(L_{k-bu}(z^{-2})+L_{-bu_0}(z^{-2})\right)\right\}.      \tag{3}
$$
To justify this formula, transport the reference pairs by $(x,y)\mapsto(cx,y/c)$. In comparing two rectangular paths with this choice of frames, the sign difference on nonzero $x$ is $D_c(x)$ per opposite pair, and on $x=0$ it is $D_{1/c}(y)$, by the even-lift calculation of §2 of the original comparison. The imaginary factor at $x=0$ is the same for the paired terms being compared. This cancellation is valid also with zero or two pairs on that axis in each color. Off both axes, $(x,y)$ and $(x,-y)$ have identical changes, hence cancel. Crossing the cusp on the actual path adds $u H(cx)$ on the original axis $y=0$ and crossing on the reference path adds $u_0H(x)$ there, by the [single-row parity computation, §1](R2119-an-unconditional-square-class-restriction-on-all-odd-order-poles-for-every-large-prime.md). Here $H(x)=D_{1/2}(x)$. Thus the $x$-variable contributes $D_{c/2^u}(x)+D_{1/2^{u_0}}(x)$, and the $y$-variable contributes $D_{1/c}(y)$.

The vector $D_{a^t}$ has polynomial $U(z)L_t(z^{-1})$ by telescoping. Passing to the square of the axis coordinate doubles every exponent, pushing the two preimages onto their common color. This is substitution $z\mapsto z^2$, with the additional shift $z^d$ on the $x$-axis. Changing the lift of a multiplier by $-1$ adds a constant before this substitution and contributes zero afterwards since each fiber has even size. Passing to adjacent colors now proves (3).

The ordinary unit test gives
$$
                    (1+z^{-1})F(z)U(z^{-1})=0\quad\text{in }\mathcal R . \tag{4}
$$
We use the displayed Laurent representatives for the computations of vanishing orders. Multiplying the braces in (3) by $1+z^{-2}$ gives exactly
$$
            R(z)=1+z^{2k}+z^{d+2bu_0}(1+z^{-2k+2b(u-u_0)}).             \tag{5}
$$

## 3. The primary factor at one

Equation (4) at $z=1$ requires $\operatorname{ord}_1 R\ge N+1$: both copies of $U$ are units there, the adjacent factor has order one, and the divisor used to form the braces has order two. Put $e=d+2bu_0$, odd. In characteristic two (5) is
$$
       (1+z^{2k})(1+z^{e-2k})+
                 z^{e-2k}(1+z^{2b(u-u_0)}).
$$
The first term has order $1+2^{v_2(2k)}$, and if $u\ne u_0$ the second has order $2^{v_2(2b)}$, with order infinity for a zero term. The finite orders have opposite parity, so cannot cancel. We obtain $N\mid 2k$ in every case, and $N\mid b$ in the unlike case. This proves the unconditional label assertion and (1) if $[2]$ has even order. When $p\equiv5\bmod8$, $2$ is nonsquare and $b$ is odd.

## 4. A trace in the odd-order case

Suppose the types differ and $N\mid b$, and assume the second criterion. Let $\mathcal H(z)$ encode $H(a^j)$ in the standard index. It equals $U(z)L_{-b}(z^{-1})$ up to a constant vector with polynomial $(1+z^s)/(1+z)$. For every $d_0$-th root $\lambda$ in $\overline{\mathbf F}_2$, we claim
$$
                       \operatorname{ord}_\lambda\mathcal H\ge N/4 .
$$
If $\lambda^b=1$, the multiplier alone has order at least $N-1$ and the same bound holds for the constant vector. Otherwise $R$ has order at most one there. Indeed at a common zero of $R,R'$ the last parenthesis of (5) vanishes since the exponent outside is odd. Then $\lambda^{2k}=1$ and $\lambda^{2b}=1$, impossible. By (4), at this $\lambda\ne1$,
$$
                    2\operatorname{ord}_\lambda U+
                         \operatorname{ord}_{\lambda^{-1}}U\ge N-1 .
$$
The two orders are equal since inversion on $d_0$-th roots is a Frobenius power, and $(N-1)/3\ge N/4$. This proves the claim, hence
$$
                     \mathcal H(z)=0\bmod(1+z^{s/L}).
$$
In other words, for $w\in\mathbf F_p^\times$ of order $2L$,
$$
                     \sum_{j=0}^{L-1}H(w^j x)=0\quad(x\in\mathbf F_p),
                                                                            \tag{6}
$$
extending $H(0)=0$.

Let $\xi$ be a primitive $p$-th root in characteristic two. For $t\ne0$, the additive Fourier transform satisfies
$$
            \sum_x H(x)\xi^{2tx}=\frac1{\xi^t+\xi^{-t}}.
$$
Indeed the odd signed representatives run from $1-s$ to $s-1$ in steps of two, so the geometric sum gives $(\xi^{2st}+\xi^{-2st})/(\xi^{2t}+\xi^{-2t})$. Transforming (6), using the same powers modulo sign for $w$ and $w^{-1}$, and clearing denominators, gives
$$
                  \sum_{j=0}^{L-1}\prod_{0\le k<L,\ k\ne j}
                          (\xi^{w^kt}+\xi^{-w^kt})=0                     \tag{7}
$$
for all $t$, including zero since $L>1$.

For a primitive complex $2L$-th root $\eta$, consider the multiset of exponents $\sum_{k\ne j}\pm\eta^k$ mapping to (7) via $\eta\mapsto w$. Choose a real linear functional on the plane whose absolute values on $\eta^0,\ldots,\eta^{L-1}$ are distinct and nonzero. The maximum on this multiset occurs exactly once: omit the smallest absolute value and take the positive choice at every remaining index. Its difference from any other term is a nonzero algebraic integer $\alpha=\sum c_k\eta^k$ with $|c_k|\le2$. Orthogonality on the $L$ odd powers of $\eta$ gives
$$
                    \sum_{r\bmod 2L,\ r\ {\rm odd}}
                           \left|\sum c_k\eta^{rk}\right|^2
                         = L\sum c_k^2\le4L^2 .
$$
Restricting to the primitive powers and applying arithmetic-geometric mean gives $|\operatorname{Norm}(\alpha)|\le(4L^2/\varphi(2L))^{\varphi(2L)/2}$. By (2) none of these differences vanishes after reduction to $\mathbf F_p$ at $\eta\mapsto w$. Thus one exponent in (7) occurs exactly once modulo $p$, contradicting Fourier inversion. This proves (1) under the second criterion.

This comparison leaves the remaining odd orders of $[2]$, as well as the points with matching real type and label. It uses even pole orders throughout.
