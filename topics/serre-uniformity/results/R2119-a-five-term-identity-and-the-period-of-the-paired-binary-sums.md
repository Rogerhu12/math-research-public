# A five-term identity and the period of the paired binary sums

**Theorem (proved).** Let $p\equiv3\bmod4$ be prime, $n=(p-1)/2$, and use $f,b$ of [the binary sum theorem](R2119-one-reducible-line-from-two-binary-sums-in-the-dyadic-sign-module.md) on $G=\mathbf F_p^\times/\{\pm1\}$. Set
$$
 g(t)=\sum_{x\in G} f(x)f(tx),\qquad
 \mathcal S=\{\chi:b(\chi)b(\chi^{-1})\ne0\},\quad
 R=|\mathcal S|,\quad d=\operatorname{lcm}_{\chi\in\mathcal S}\operatorname{ord}\chi .
$$
All sums defining $g$ are binary. If $g\ne0$, then
$$
                            d^4\gg p,\qquad d^3 R\gg p.              \tag{1}
$$
Moreover, for relative density one of the primes $p\equiv3\bmod4$ there is a $\chi\in\mathcal S$ with
$$
                 \chi(2)\ne1,\qquad
             \operatorname{ord}\chi>p^{1/\sqrt{\log\log p}} .        \tag{2}
$$
In fact for any function $0<\epsilon(p)\to0$ one may use $p^{\epsilon(p)}$ in (2).

## 1. The five terms

For $t\notin\{0,-1,-2\}$ in $\mathbf F_p$ one has
$$
    g(t)+g(t+2)+g(t/(t+1))+g((t+1)/(t+2))+g(t/(t+2))=0 .            \tag{3}
$$
To prove it work in $\overline{\mathbf F}_2$, choose a primitive $p$th root $\zeta$, and put $d_x=\zeta^x+\zeta^{-x}$. On $G$ the matrix $D=(d_{xy})$ satisfies $D^2=1$. Indeed pairing $y$ with $-y$ converts the product sum to the two complete sums over $\mathbf F_p^\times$ at the difference and the sum of the indices. A nonzero frequency gives one and frequency zero gives zero in characteristic two.

Extend $f$ to $\mathbf F_p$ by $f(0)=0$. Its $0,1,1,0$ pattern on the least representatives gives $f(a-1)+f(a+1)=1+{\bf1}_{a=0}$, including at the boundaries. The additive transform therefore gives
$$
        (Df)(x)=F_x=1/d_x,\qquad
                    g(t)=\sum_{x\in G}F_xF_{tx}.
$$
For the second identity use $D^2=1$, symmetry, and the inversion of multiplicative shifts under $D$. In particular $g(t)=g(t^{-1})=g(-t)$.

Write $C_u=(1+\zeta^u)^{-1}$ for $u\ne0$ and choose a fixed set of representatives in the sum $J(t)=\sum_{x\in G} F_x C_{tx}$. Then $C_{-u}=1+C_u$ and $C_u+C_{2u}=F_u$, giving $J(t)+J(2t)=g(t)$. For $u,v,u+v$ nonzero one has
$$
          F_uF_v+F_{u+v}(F_u+F_v)=F_{u+v}(1+C_u+C_v).
$$
In fact $F_uF_v/F_{u+v}=(1+C_u+C_v)^2$ by direct substitution. Taking $u=-tx,\ v=(t+1)x$ and summing gives
$$
              J(t)+J(t+1)=g(t)+g(t+1)+g(t/(t+1)).
$$
Apply this first at $t/2$, using the doubling relation on each $J$ to obtain $J(t)+J(t+2)=g(t/(t+2))$. Adding the formula at $t$ and $t+1$ proves (3).

## 2. How large the period must be

The multiplicative Fourier support of $g$ in characteristic two is $\mathcal S$, since $|G|$ is odd. Its period subgroup $H$ in $\mathbf F_p^\times$ thus has index $d$ and contains $-1$. If $t+1\in H$, the first and third terms of (3) cancel, as do the second and fourth. Hence
$$
        g\big((x-1)/(x+1)\big)=0\qquad (x\in H,\ x\ne\pm1).
$$

For each $H$-coset $B$ count such $x$ with $(x-1)/(x+1)\in B$, calling the count $N_B$. Put $S_\rho=\sum_{x\in H,\ x\ne\pm1}\rho((x-1)/(x+1))$ for the **complex** characters of the quotient. If $\rho$ is nontrivial, expanding the indicator of $H$ gives $|S_\rho|\ll\sqrt p$ by the Weil multiplicative character bound. Indeed the complete sums have integrand $\rho_1(x)\rho(x-1)\rho^{-1}(x+1)$ with $\rho_1$ another quotient character. Written with a common generator, the exponent at $1$ is nonzero modulo its order, and the divisor is supported at at most four places. Removing the exceptional inputs changes the bound by a constant. Fourier inversion and Parseval yield
$$
   \left|N_B-\frac{|H|-2}{d}\right|\ll\sqrt p,\qquad
    \sum_B\left|N_B-\frac{|H|-2}{d}\right|^2\ll p .
$$
If $|H|\le4$ the conclusions are immediate. Otherwise a coset with $g\ne0$ has count zero, proving the first inequality of (1). The number of such cosets is $\gg d/R$: the multiplicative translates of the quotient function span a space of dimension $R$ over $\overline{\mathbf F}_2$, and any basis of translates covers every coordinate. Thus $(d/R)(p/d^2)^2\ll p$, proving the second inequality.

## 3. Nonzero autocorrelation in density one

For fixed positive odd $k<p$ the elementary calculation in [the two-shift test](R2119-an-exponentially-rare-true-pole-is-required-at-many-inert-levels-with-no-congruence-exception.md) generalizes to
$$
   g(k)+g(1)=\frac{k-1}2\frac{p+1}4+
               \sum_{\substack{1\le j<k\\j\ {\rm odd}}}
                       \left\lfloor\frac{jp}{4k}+\frac12\right\rfloor
                        \pmod2 .
$$
Indeed use representatives $2b$, $1\le b\le n$. Then $f(2kb)=b+\lceil\lfloor2kb/p\rfloor/2\rceil$ modulo two. The correction counts odd $j$ with $jp<2kb$. For each $j$ subtract from the $(p+1)/4$ odd $b$ the number up to $jp/(2k)$, which is the displayed floor.

Take a prime $k\equiv5\bmod28$ and $p\equiv7\bmod4k$. The first term vanishes, and adding $4k$ to $p$ changes the floor sum by the sum of the first $(k-1)/2$ odd integers, even. At the representative seven the parity is the count of odd $j$ in $(2k/7,6k/7)$, since the floor is one there and zero or two elsewhere. For $k=14r+5$ this counts the odd integers from $4r+3$ to $12r+3$, giving $4r+1$. Thus $g(k)\ne g(1)$.

For any finite set of these $k$, conditional on prime $p\equiv3\bmod4$, the additional congruences $p\equiv7\bmod k$ are independent with probabilities $1/(k-1)$ by the prime number theorem in arithmetic progressions. Their sum over the indicated primes diverges. Taking finite sets successively larger shows that $g\ne0$ in relative density one.

## 4. From the lcm to an individual order

Let $Y=X^\delta$ with fixed $0<\delta<1/8$. For primes $X<p\le2X$, the logarithm of the part of $p-1$ supported on primes $r\le Y$ is $\sum_{r\le Y}\sum_{j\ge1,\ r^j\mid p-1}\log r$. Its sum over these $p$ is
$$
                              \ll \delta X+o(X)
$$
with an absolute implied constant. For $r^j\le\sqrt X$ this follows by Brun–Titchmarsh and $\sum_{r\le Y}(\log r)\sum_{j\ge1}1/\varphi(r^j)\ll\log Y$. For larger powers the trivial count is $O(\sqrt X)$ per power and there are $O(X^{1/8}\log X)$ powers up to $2X$ to consider. Thus outside an upper relative proportion $O(\delta)$ the small-prime part is less than $X^{1/5}$, too small to contain $d$ by (1) when $g\ne0$. Some order in $\mathcal S$ must then have a prime divisor exceeding $X^\delta$. Every such character is nontrivial on two by §1 of the two-shift test. Since eventually $p^{\epsilon(p)}<X^\delta$, letting $\delta$ decrease proves (2), summing dyadic ranges for natural density.
