# R2907 — A fixed cubic cyclotomic unit evaluates the entire original ordinary logarithm on its actual exterior prime divisors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-fixed-cubic-cyclotomic-unit-evaluates-the-entire-original-ordinary-logarithm-on-its-actual-exterior-prime-divisors.md)。以下保留全部证明正文。

# A fixed cubic cyclotomic unit evaluates the entire original ordinary logarithm on its actual exterior prime divisors

Let $K=\mathbf Q(\omega)$, $\omega^2+\omega+1=0$. Take a sufficiently large strong prime $q$ for $A:y^2=x^3+225$ and the chosen embedding $K\hookrightarrow\mathbf Q_q$ at $\pi\mid q$. For $h\ge1$ set $n=q^h$ and $L=K(\zeta_n)$, using compatible primitive roots of unity. Define the global unit and the fixed algebraic constant
$$
 f(T)=\frac{1-\omega T}{1-\omega^{-1}T},\qquad
 \epsilon_h=f(\zeta_n),\qquad d_0=-\frac{1+\omega}{1-\omega}.
$$
Both factors of $\epsilon_h$ are units because $3q^h$ is not a prime power. The norm of $\epsilon_{h+1}$ to $L$ is $\epsilon_h$ since $q\equiv1\bmod3$. The constant $d_0$ is a $q$-adic unit.

For a split rational prime $l\ne q$ choose one prime $\mathfrak b\mid l$ in $K$. For $\lambda\mid\mathfrak b$ in $L$ define $k_\lambda\in\mathbf Z/n$ by the unambiguous equality in its residue field
$$
           \zeta_n^{\,k_\lambda}=\epsilon_h^{(N\lambda-1)/n}\pmod\lambda,
 \qquad    k_{q,h}(\mathfrak b)=\sum_{\lambda\mid\mathfrak b}k_\lambda .
$$
Then for **every** $U\in K^\times$ with $U\bar U=1$ and $U$ a unit at $q$ one has
$$
 \boxed{\quad
 \sum_{l\ {\rm split},\ l\ne q} v_{\mathfrak b}(U)\,k_{q,h}(\mathfrak b)
    \equiv (1-q^{-1})\,d_0\,\log_q U \pmod {q^h}.\quad}                 \tag{1}
$$
Each product in the sum is independent of the choice above $l$. Only the genuine divisor of $U$ enters.

In particular take the original double difference at any $r\ge h+1$,
$$
 U=\left(\frac{Q_{dq^r}Q_{dq^{r-2}}}{Q_{dq^{r-1}}^2}\right)^2,
 \qquad d\equiv1\bmod720,\quad q\nmid d.
$$
By the [complete ordinary symbol for these original elements](../notes/2026-12-11-two-multiplicative-differences-of-one-global-sequence-at-every-index-and-the-complete-ordinary-symbol.md), the right side of (1) is
$$
 12 d_0(1-q^{-1})\log_q(1+q)\,u_B^r a^*(d)\Lambda_q^*
                                  \pmod {q^h}.                           \tag{2}
$$
Every scalar outside $a^*(d)\Lambda_q^*$ is a specified unit. In particular the single choice $d=1$ detects every digit of the original ordinary derivative by a sum of finite-field power residues at its own exterior prime divisors. This identity holds for every sufficiently large strong $q$, including those with $\Lambda_q^*=0$.

## The absolute calibration at both places above the study prime

Use arithmetic Frobenius for local reciprocity and write $[a,b]$ for its value at $b$ acting on an $n$th root of $a$, divided by that root. For $u\in\mathbf Z_q^\times$ and the indicated local value of $\epsilon_h$ one has
$$
       [u,\epsilon_h]=
       \zeta_n^{(1-q^{-1})d_0\log_q u}.                                 \tag{3}
$$
The Teichmüller part of $u$ is an $n$th power, so it suffices to take $u\in1+q\mathbf Z_q$. Apply the norm-coherent formula of [K. Iwasawa, On explicit formulas for the norm residue symbol, Theorem 1, pp. 158–159](https://www.jstage.jst.go.jp/article/jmath1948/20/1-2/20_1-2_151/_pdf/-char/en). In the notation $D=T\,d/dT$, the index for a norm-coherent $g(\zeta_n)$ paired with such $u$ is given, up to the common symbol convention, by
$$
 q^{-H}\log_q u\,
 \operatorname{Tr}_{\mathbf Q_q(\zeta_{q^H})/\mathbf Q_q}
                (D\log g)(\zeta_{q^H})\pmod {q^h}
$$
at any sufficiently large lifted depth $H\ge2h$, using the norm preimages $g(\zeta_{q^H})$ in the tower. The rational series $f(1+X)$ and its inverse are integral locally as $1-\omega^{\pm1}$ are units. Here the trace has an exact algebraic evaluation. Differentiating the product of $f(T\xi)$ over primitive $q^H$th roots $\xi$ yields
$$
 \sum_\xi(D\log f)(\xi)
   = \left.D\log\frac{\Phi_{q^H}(\omega T)}
                         {\Phi_{q^H}(\omega^{-1}T)}\right|_{T=1}
   =\varphi(q^H)(D\log f)(1)=\varphi(q^H)d_0 .
$$
The second equality follows by writing $\Phi_{q^H}(X)=(1-X^{q^H})/(1-X^{q^{H-1}})$ and using $\omega^q=\omega$. For $g(T)=T$ the same trace is $\varphi(q^H)$. To fix the sign directly, $[\zeta_n,u]$ is the action on $\zeta_{n^2}$ by the inverse of the norm of $u$ to $\mathbf Q_q$, so its multiplier is $u^{-\varphi(n)}$. Alternation gives the index of $[u,\zeta_n]$ as
$$
       (1-u^{-\varphi(n)})/n\equiv(1-q^{-1})\log_q u\pmod{q^h}.
$$
The trace comparison of $f$ with $T$ proves (3) with precisely this sign. In particular $(1-q^{-1})d_0\log_q(1+q)$ is a unit at every such $q$ with no regularity hypothesis.

The nontrivial automorphism of $K$ fixing $\zeta_n$ sends $\epsilon_h$ to its inverse and $U$ to its inverse. Thus the two local symbols $[U,\epsilon_h]$ at the places over $q$ are equal as elements of the same $\mu_n$. This accounts for both ordinary places with their actual orientations.

## The exterior residues and the product formula

At an exterior $\lambda\nmid q$ the element $\epsilon_h$ is a unit. Its $n$th roots lie in the maximal unramified local extension. Arithmetic Frobenius acts on these roots by the power residue $\zeta_n^{k_\lambda}$, so the index of $[\epsilon_h,U]$ at $\lambda$ is $v_\lambda(U)k_\lambda$. At $l\ne q$ the cyclotomic extension over $K$ is unramified; the valuations at $\lambda\mid\mathfrak b$ equal the valuation at $\mathfrak b$. If $l$ is inert or ramified in $K$, then $v_{\mathfrak b}(U)=0$. At split conjugate primes both the valuation and the residue index change sign. The product formula for $[U,\epsilon_h]$, with alternation at the exterior primes and (3) at the two ordinary places, now gives twice (1). Since $n$ is odd this proves (1).

The index can equivalently be obtained in one finite field per rational $l$. Write $s=\operatorname{ord}_n(l)$, choose a primitive $\xi\in\mathbf F_{l^s}$ of order $n$, and reduce $\omega$ at $\mathfrak b$. Then
$$
 k_{q,h}(\mathfrak b)=
 \sum_{a\in(\mathbf Z/n)^\times/\langle l\rangle}
       a^{-1}\operatorname{ind}_\xi
            \left(f(\xi^a)^{(l^s-1)/n}\right)\pmod n .
$$
Changing a coset representative to $al$ multiplies the index by $l$ and its prefactor by $l^{-1}$. Relabeling $\xi$ leaves the sum unchanged. This version applies also when $q$ divides the residue degree $s$; no division by $s$ is made.

Equation (2) leaves a concrete cancellation problem in the valuations of the original angular products. The nonzero entries on exterior prime divisors from the [native sparse-column theorem](../notes/2026-12-12-the-actual-native-kummer-extensions-at-prime-power-indices-and-their-exact-inertia-at-the-ordinary-prime.md) concern their valuations. For the original nonvanishing problem they must survive the signed sum against these particular residues for infinitely many different $q$.
