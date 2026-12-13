# R3160 — The first surviving primitive pole gives the exact inert denominator slope of the physical rotation inverse

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-first-surviving-primitive-pole-gives-the-exact-inert-denominator-slope-of-the-physical-rotation-inverse.md)。以下保留全部证明正文。

# The first surviving primitive pole gives the exact inert denominator slope of the physical rotation inverse

Fix the physical rank-two section $C=s_{225}=UP(w^6)$, in the Néron additive coordinate $z$ on $E_1:y^2=x^3+1$, with $w=x^{-1/2}=z+\cdots$ and $U=(\sigma/w)^{90}$. Clear the fixed denominators of $P$ and omit the fixed exceptional primes of the [two-type comparison](../notes/2026-12-10-one-rational-polynomial-and-the-two-local-jet-lattices-with-an-exact-factorial-quotient.md). Take a fixed nontorsion $g\in K^\times$, $K=\mathbf Q(\sqrt{-3})$, with $g\bar g=1$. We study the actual global germ
$$
      f_g(w^6)=\frac1{U(z)}\sum_{n>0}
               \frac{C^{(n)}(0)}{1-g^n}\frac{z^n}{n!}.
$$
Let $e_N$ be the least nonnegative $p$-denominator exponent of its coefficients through physical degree $N$ in $w$. At an inert prime put $r=p+1$, $m=\lfloor N/r\rfloor$. Suppose the image of $g$ together with $\mu_6$ generates $\mu_r$ modulo $p$. There is no generation requirement on its principal part. With $\delta^2=-3$, put $u=(1+p\delta)/(1-p\delta)$ and write $g=\omega u^s$, $s\in\mathbf Z_p$, $h=v_p(s)$. The nontorsion assumption makes $h$ finite.

* If the entire usual $\Sha(E_{225}/\mathbf Q)[p^\infty]$ is finite, then for all sufficiently large $N$,
$$
            e_N=h+m+v_p(m!)-t_p,                                    \tag{1}
$$
where $t_p$ is the valuation of the original inert angular derivative. The physical slope is $p/(p^2-1)$.
* If the group is infinite, one always has $e_N\le h+m/(p-1)$. There is an exact refinement. Among $1\le j\le h$ retain the indices at which the actual native angular series of the section is nonzero at a primitive $p^j$th root minus one. If this set is empty then $e_N=0$ for every $N$. Otherwise, writing $j_0$ for its least member, one has
$$
            e_N=\frac{m}{\varphi(p^{j_0})}+O_{p,g,C}(1).
                                                                         \tag{2}
$$
Thus even a genuinely surviving primitive pole contributes a physical slope only $1/((p^2-1)p^{j_0-1})$. The angular section can be represented by $F_p$ in the [global theta section comparison](../notes/2026-12-10-global-theta-sections-for-every-torsion-translated-weight-of-the-physical-ratio.md). All primitive orders in the test are values of an integral series. For odd $j$ they are also its actual finite flat orbital readings.

## Integral interpolation in the physical frame

Over $\mathcal O=\mathbf Z_p[\delta]$ put $T=\rho(u)-1$ and let $\epsilon$ average the full tame norm-one group. The integral frame and the angular action are as in (4)–(5) of the [two-type jet lattice](../notes/2026-12-10-one-rational-polynomial-and-the-two-local-jet-lattices-with-an-exact-factorial-quotient.md). The native jets are freely identified, with generator $\epsilon U$, with
$$
      \mathcal O[T]/P_{m+1}(T),\qquad
      P_k(T)=\prod_{i=0}^{k-1}(T-t_i),\qquad t_i=u^{ri}-1 .
                                                                         \tag{3}
$$
In particular $t_0=0$ and $v_p(t_i)=1+v_p(i)$ for $i>0$. This is an isomorphism onto the full integral summand in the $U$ frame. Its polynomial coordinates of degree at most $m$ therefore have exactly the same common denominator as that jet. Changing from monomials to the monic Newton basis $P_0,\ldots,P_m$ is integral with integral inverse. Write $\epsilon C=b(T)\epsilon U$ in the full module. The series $b$ is integral, $b(0)=0$, and $v_p(b'(0))=t_p$ with infinity allowed. Indeed the reference $V$ and $U$ are both cyclic, with the same nonzero constant after averaging, so $b=F_p$ times an integral series unit; the primitive nonvanishing tests are also unaffected. The cited original comparison identifies $b'(0)\ne0$ with finiteness of the entire usual primary.

The $\mu_6$ action on these original holomorphic series is trivial, since all degrees are divisible by six. Every other tame summand in their support has a character taking $\omega$ to a nonidentity root by the residual generation assumption. On it $1-\rho(g)$ is invertible integrally at every jet level: in increasing degrees its diagonal consists of $p$-units. Equivalently, the principal action is unipotent modulo $p$ at every finite level. Such a summand has no constant. Its unique solution to $(1-\rho(g))B=C$ is integral. Thus $e_N$ is exactly the native exponent in (3).

Set
$$
      H(T)=\frac{b(T)}{1-(1+T)^s},\qquad H(0)=-b'(0)/s.
$$
It is regular at zero. The polynomial of the physical inverse in (3) is the unique interpolant with values $H(t_i)$ for $1\le i\le m$ and value **zero** at $t_0$. Indeed $\rho(u)$ is diagonal in additive degree, with eigenvalues $u^{ri}$ on the native summand, and cyclicity gives a nonzero component of $\epsilon U$ at every index. The original inverse prescribes its additive constant to be zero.

Factor $s=p^h a$ with $a\in\mathbf Z_p^\times$. Then $1-(1+T)^s$ is $((1+T)^{p^h}-1)$ times an integral power series unit, since $((1+Z)^a-1)/Z$ has unit constant. Cancel $T$ and every cyclotomic factor dividing the numerator. This gives
$$
        H(T)=\frac{B(T)}{D(T)},\qquad
        D(T)=\prod_{j\in J}\Phi_{p^j}(1+T),\qquad B\in\mathcal O[[T]] .
                                                                         \tag{4}
$$
Here $J$ is exactly the retained set above. Each factor is Eisenstein over the unramified coefficient field, so vanishing at one root is equivalent to divisibility of the numerator, by integral distinguished division. If $J$ is empty, $H$ is integral. Otherwise put $j_0=\min J$, $\kappa=1/\varphi(p^{j_0})$, $d=|J|$. The coefficients $H_l=[T^l]H$ satisfy $v_p(H_l)\ge-d-\kappa l$. Indeed $v_p(D(0))=d$ and $D(T)/D(0)$ is the product of $1-T/\alpha$ over its roots $\alpha$, all of valuation at most $\kappa$.

Let $H^{[m]}$ be the polynomial interpolating $H$ at all $m+1$ nodes, including its true value at zero. Its $k$th Newton coefficient is the convergent sum
$$
 \sum_{l\ge k} H_l\,h_{l-k}(t_0,\ldots,t_k),
$$
where $h_i$ is the complete homogeneous symmetric polynomial. This is the divided difference of a monomial, obtained by the Newton recursion or from the generating series $\prod_i(1-t_i Z)^{-1}$. Its $l$th term has valuation at least $-d-\kappa k+(1-\kappa)(l-k)$ since all nodes lie in $p\mathcal O$. Thus $H^{[m]}$ costs at most $d+\kappa m$ denominator digits. For $J$ empty the cost is zero.

If $b'(0)=0$ this is the physical polynomial. For the reverse inequality in (2) choose a root $\alpha$ of the least surviving factor. Then $v_p(\alpha)=\kappa<1$, $B(\alpha)\ne0$ and $v_p(\alpha-t_i)=\kappa$ for every node. The integral series $p^{e_N}(B-DH^{[m]})$ vanishes on all these nodes. It is divisible by $P_{m+1}$ in $\mathcal O[[T]]$ by successive distinguished division. Evaluation at $\alpha$ gives
$$
             e_N\ \ge\ (m+1)\kappa-v_p(B(\alpha)).
$$
Together with the preceding upper bound this proves (2), including its limiting slope. If no primitive pole survives, (4) is integral and the physical polynomial is integral for every $m$.

If $b'(0)\ne0$, the physical polynomial is
$$
       H^{[m]}(T)-H(0)
           \frac{\prod_{i=1}^{m}(T-t_i)}
                {\prod_{i=1}^{m}(-t_i)} .
$$
The leading coefficient of the second term attains its entire denominator exponent $h+m+v_p(m!)-t_p$ once positive. This eventually exceeds the bound $h+m/(p-1)$ for the first term. Ultrametricity gives (1). The argument shows exactly where the factor $p$ between the two maximal slopes comes from: the interpolation node at zero has been prescribed by the physical constant.

## The single global first inverse at both types

At a split prime with the same residual generation condition, [the ordinary residual-generator estimate](../notes/2026-12-13-a-residual-generator-already-separates-the-full-ordinary-finiteness-slope-from-all-primitive-wild-poles-of-the-original-rotation-inverse.md) gives $e_N\le h+3N/(p(p-1))$ for this very same $f_g$, for either value of the ordinary primary. Consequently at any collection of such split primes and such inert primes with infinite primary, restricted to $p\le N$ and $h\le H_0$, their total contribution to the logarithm of the ordinary prefix denominator is $O_{H_0}(N)$. This follows from $\sum_{p\le N}\log p=O(N)$ and $\sum_p\log p/(p(p-1))<\infty$. For unbounded $h$ one still gets $\sum_{p\le N} h_p\log p+O(N)$ over the chosen primes. The [individual global growth bound](../notes/2026-12-11-a-logarithmic-family-of-rotation-denominators-with-the-exact-common-inert-defect-and-large-individual-growth.md) is at least $\tfrac14 N\log N$ along a subsequence. Contributions from failed tame generation, high principal depth, and exterior primes are still uncontrolled by this comparison.
