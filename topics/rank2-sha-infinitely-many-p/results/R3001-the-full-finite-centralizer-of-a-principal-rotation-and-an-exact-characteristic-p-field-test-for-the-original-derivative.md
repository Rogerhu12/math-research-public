# R3001 — The full finite centralizer of a principal rotation and an exact characteristic-p field test for the original derivative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-full-finite-centralizer-of-a-principal-rotation-and-an-exact-characteristic-p-field-test-for-the-original-derivative.md)。以下保留全部证明正文。

# The full finite centralizer of a principal rotation and an exact characteristic-p field test for the original derivative

Keep $\mathcal F=\widehat E_1$, $\gamma=1+p$ and the [integral formal maps](../notes/2026-12-13-two-integral-formal-maps-on-the-original-connected-division-tower-and-the-exact-local-quotient-for-the-entire-usual-primary.md) $f_A,f_C$ on the same sufficiently large strong split ray. Reduce the maps and the formal group over $\mathbf F_p$, retaining the Néron parameter $t$. The input here consists of one map with coefficients **only modulo $p$**. For $m\ge1$, $d\ge1$, $N=p^m$ ask for
$$
 W\in t\mathbf F_{p^d}[t]/(t^N),\qquad
 [\gamma^{-1}]W([\gamma]t)-_{\mathcal F} W(t)=\overline f_D(t)
                          \pmod {t^N},\qquad D=A,C.                      \tag{1}
$$
There is no derivative constraint on $W$. The exact number of solutions is
$$
      \begin{cases}
      p^{m-1+d m(p-1)},&v_p(d)+v_p(c_D)\ge m-1,\\
      0,&v_p(d)+v_p(c_D)< m-1,
      \end{cases}
         \qquad c_A=U_A'(0),\quad c_C=U_C(0).                            \tag{2}
$$
Here $U_D$ are the original degree-360 unary series in the trivial tame component, and $v_p(0)=\infty$. The least residue field degree allowing a solution is $p^{(m-1-v_p(c_D))_+}$. In particular the first level at which the target has no solution over $\mathbf F_p$, if any, is $m=2+v_p(c_A)$. The whole usual primary of $E_{225}/\mathbf Q$ is finite exactly when there is such a level. No unramified degree bounded independently of $m$ then suffices.

## The homogeneous jets over an algebraic closure

Put $k=\overline{\mathbf F}_p$. We prove the following description for any height-one formal group over $\mathbf F_p$ with the ordinary multiplicative marking over $k$:
$$
 \{H:\ H([\gamma]t)=[\gamma]H(t)\bmod t^N\}
    =\coprod_{a\bmod p^{m-1}}
                \big([a]t+_{\mathcal F}\mathcal V_m\big),               \tag{3}
$$
where representatives of the indicated integers are chosen arbitrarily and
$$
  \mathcal V_m=\{H\in t^{N/p}k[t]/(t^N):
                                    H([\gamma]t)=H(t)\bmod t^N\}.
$$
The latter is both an ordinary linear subspace and a subgroup under the formal law. The formal logarithm truncated below degree $p$ identifies this subgroup with the additive space $\mathcal V_m$ over $\mathbf F_p$ in the sense of algebraic groups, with scalar extension to $k$. Indeed the coefficients through degree $p-1$ are integral, all monomials of total degree at least $p$ on these inputs vanish, and substitution preserves invariance. Its dimension is $m(p-1)$. In multiplicative coordinate $X=1+T$ the operator $X\mapsto X^\gamma$ permutes the basis $X^j$, $j\bmod N$, with one zero orbit and $p-1$ orbits for each valuation $0,\ldots,m-1$. All invariant elements of zero constant have order at least $N/p$: the singleton exponents are multiples of $N/p$, and at valuation $i<m-1$ an orbit sum is
$$
            X^j\sum_{l=0}^{p^{m-i-1}-1} X^{l p^{i+1}}
                         =X^j T^{N-p^{i+1}}.                          \tag{4}
$$
This proves the dimension assertion, and it also shows why arbitrary invariant jets cannot be discarded.

It remains to prove that every commuting jet is of the indicated form. This part is unchanged by the marking on both source and target over $k$. Write the output multiplicatively as $U(T)\in1+Tk[T]/(T^N)$, so that $U(X^\gamma-1)=U(T)^\gamma$. For $m=1$ all such jets commute and the formula holds. For $m\ge2$ put
$$
          B(T)=X\,U'(T)/U(T)=\sum_{j\bmod N} b_j X^j .
$$
Differentiation preserves the ideal $(T^N)$, and the functional equation makes $B$ invariant under $X\mapsto X^\gamma$. Thus the $b_j$ are constant on each orbit.

Use the Cartier identity on the logarithmic differential $B\,dX/X=dU/U$, which gives
$$
              b_{pj}^{1/p}=\sum_{i\equiv j\bmod N/p}b_i
                                      \qquad(j\bmod N/p).                \tag{5}
$$
To check precisions, Cartier in $T$ keeps terms $T^{rp+p-1}dT$ with coefficient replaced by its $p$th root and exponent by $r$. Terms of order at least $N$ therefore affect only orders at least $N/p$. It fixes $dU/U$, as follows by factoring a polynomial lift with unit constant into linear factors and using the geometric series. On $X^j dX/X$ it gives zero if $p\nmid j$ and $X^{j/p}dX/X$ otherwise. This follows by exactness for $p\nmid j$ and extraction of $p$th powers for multiples of $p$. Reducing the original differential modulo $T^{N/p}$ now yields (5).

For every nonzero $j\bmod N/p$ all $p$ lifts belong to one orbit, so the sum on the right is zero. Therefore $b_i=0$ at all nonzero multiples of $p$. The equation at zero then forces $b_0\in\mathbf F_p$. Only the unit orbits remain, so (4) gives $B(T)=b_0+O(T^{N-p})$. Choose $a_0$ representing $b_0$ in $0,\ldots,p-1$. The derivative of $U X^{-a_0}$ vanishes up to order $N-p-1$. It follows that
$$
           U=X^{a_0} V(T^p)\,Z(T),\qquad Z(T)\equiv1\bmod T^{N-p+1},
                  \quad V(0)=1 .
$$
Every such $Z$ commutes: the substitution changes $T$ first in degree $p$, and $Z^p=1$ in this quotient. Hence $V$ itself commutes at precision $N/p$ because $(X^\gamma-1)^p=(1+T^p)^\gamma-1$. Induction gives $U=X^a$ times a factor congruent to one modulo $T^{N/p}$, and that factor commutes. It is invariant since raising it to $\gamma$ is the identity. Returning to the original formal group gives (3). The cosets are disjoint because the first term of $[a-a']t$ for distinct representatives has degree $p^{v_p(a-a')}$ by height one.

## Descent and the exact digit

By the [unramified lifting equation (5)](../notes/2026-12-13-the-exact-transferred-kummer-symbol-on-every-base-element-and-a-single-unramified-division-by-difference-field.md), there is a solution $F$ of (1) over $k$ at every precision, obtained by reducing one integral map. In the original coordinate, for coefficient Frobenius $\varphi$,
$$
                F^{\varphi^d}-_{\mathcal F}F=[-d c_D]t .
$$
All other solutions are its translates by (3). The integer endomorphisms in (3) are defined over $\mathbf F_p$. Therefore for the existence of a solution over $\mathbf F_{p^d}$ it is necessary that $[d c_D]t$ belong to $\mathcal V_m$. By height one this requires $v_p(d c_D)\ge m-1$. Conversely at that valuation it belongs to the indicated space: its order is at least $N/p$ and it commutes, hence is invariant. On $\mathcal V_m$, $\varphi^d-1$ in the formal group law is surjective over $k$ by the truncated logarithm and additive Frobenius subtraction in a basis over $\mathbf F_p$. Thus we can correct $F$ by an element of $\mathcal V_m$ to obtain a rational solution. Each of the $p^{m-1}$ cosets of the homogeneous kernel then has $p^{dm(p-1)}$ rational elements by the same description. This proves (2).

In the full disk the homogeneous centralizer consists exactly of $[a]t$ with $a\in\mathbf Z_p$: the representatives in (3) are compatible and the invariant errors have order tending to infinity. If $c_A=0$, the reduced lifting map itself has coefficients in $\mathbf F_p$. If $c_A\ne0$, the coefficients of any full solution generate the union of the finite fields of $p$-power degree over $\mathbf F_p$. Indeed the coefficient Frobenius law gives that upper bound at every finite precision, and (2) forces the degrees to be unbounded. The unresolved step is to prove failure of (1) over the prime field at some precision for infinitely many distinct primes.
