# A cyclotomic norm ideal and the explicit second descent of actual cuspidal evaluations

**Proved.** Use a prime $r$ and the common nonsplit residual module $M$ of the
[explicit residual extension theorem](R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height.md).
Write
$$
 0\longrightarrow\mathbf F_p\longrightarrow M
              \longrightarrow\mu_p\longrightarrow0,\qquad
 K=F(\zeta_p),\qquad R=K(\sqrt[p]\eta),                           \tag{1}
$$
where $\eta$ is the explicit cyclotomic unit of that theorem. Assume $p\nmid[F:\mathbf Q]$ and let $S$ be all the places of $F$ above $rp$, also denoting by $S$ the places above them in extensions.

Write $V_S(F)$ for the classes in $F^\times/F^{\times p}$ whose valuations are divisible by $p$ away from $S$. For every actual evaluation $\alpha$ against the cuspidal class on the completed component, there is a canonical vanishing
$$
          \boxed{\mathfrak c_\eta(\alpha)=0
                              \text{ in }\operatorname{Cl}
                                   (\mathcal O_{K,S})/p.}        \tag{2}
$$
The ideal class is defined in Section 2, using a single norm equation in $R/K$. It lies in the cyclotomic eigenspace for $\operatorname{Gal}(K/F)$. The construction also applies to virtual units with a nonprincipal ideal before raising to the $p$-th power.

For any $\alpha\in V_S(F)$ satisfying the first norm equation, vanishing in (2) is equivalent to the existence of an $M$-valued cohomological lift unramified outside $S$. At the bad places there are additional local conditions. If $\alpha$ is a local $p$-th power at every place in $S$, these remaining conditions can be expressed by the explicit Hilbert-symbol equations in Section 5.

These assertions do not identify every Selmer lift with a Mordell--Weil point.

## 1. The first norm equation of an actual evaluation

The extension $R/K$ has degree $p$. Indeed the residual theorem shows this over $\mathbf Q(\zeta_p)$, and adjoining $F$ has degree prime to $p$. The field $K$ contains $\mu_p$. The extension is unramified outside the places above $p$, because its radicand is a unit.

Choose $\zeta_p$ to identify the two endpoint groups over $K$ with $\mathbf F_p$. Choose a generator $\sigma$ of $\operatorname{Gal}(R/K)$ so that the upper-right character of the residual extension has value one at $\sigma$. Thus on $G_K$ the common action is
$$
              g\longmapsto\begin{pmatrix}1&\beta(g)\\0&1\end{pmatrix},
                    \qquad \beta(\sigma)=1.
$$

An actual evaluation $\alpha$ is the projection of an actual $[p]$-Kummer class on $M$. In particular the connecting cup product of $\alpha$ with $\beta$ vanishes. Over $K$ this is the cyclic algebra for the pair $\eta,\alpha$, up to a nonzero scalar. The cyclic norm criterion gives
$$
                            N_{R/K}(x)=\alpha                     \tag{3}
$$
for some $x\in R^\times$, where a representative of $\alpha$ is now fixed. An actual evaluation is in $V_S(F)$ by good reduction away from $rp$.

The same necessary norm equation follows for any global class whose projection admits the local lifts everywhere. The cyclic algebra then vanishes at every place, hence globally by the Brauer local-global theorem.

## 2. An ideal class in the fixed cyclotomic eigenspace

Work with fractional ideals away from $S$ and use additive notation for their groups. For a virtual unit $\alpha$, write
$$
                           (\alpha)=p\mathfrak a
                                \quad\text{in }K\text{ away from }S.
$$
Let $j$ denote extension of ideals from $K$ to $R$ and $N$ the ideal norm back to $K$.

Equation (3) gives
$$
                         N\bigl((x)-j\mathfrak a\bigr)=0.
$$
The kernel of the ideal norm outside $S$ is $(\sigma-1)$ times the ideal group. On a split prime orbit this is the ordinary augmentation kernel. On an inert prime the norm is injective. There are no ramified primes to consider outside $S$. Hence there exists an ideal $\mathfrak b$ with
$$
                          (x)=j\mathfrak a+(\sigma-1)\mathfrak b .
                                                               \tag{4}
$$
Define
$$
                  \mathfrak c_\eta(\alpha)=[N\mathfrak b]
                                 \quad\text{in }\operatorname{Cl}
                                           (\mathcal O_{K,S})/p. \tag{5}
$$

If $x$ changes by a norm-one element, Hilbert's theorem 90 changes $\mathfrak b$ by a principal ideal, up to an invariant ideal. Every invariant ideal outside $S$ is extended from $K$, so its norm contributes a multiple of $p$. The same argument handles a change of solution of (4). Replacing $\alpha$ by $\alpha y^p$ lets us replace $x$ by $xy$ and $\mathfrak a$ by $\mathfrak a+(y)$, with no change of $\mathfrak b$. This proves well-definedness. A change of the chosen generator of the cyclic group rescales the class by a nonzero scalar and preserves its vanishing.

Let $\Delta=\operatorname{Gal}(K/F)$. For $\tau\in\Delta$, the action on $\operatorname{Gal}(R/K)$ is
$$
                       \tau\sigma\tau^{-1}=\sigma^{d},
                         \qquad d=\omega(\tau)^{-1},
$$
by the weight $\omega^2$ of $\eta$. Conjugating (4) and factoring
$\sigma^d-1=(\sigma-1)(1+\cdots+\sigma^{d-1})$ gives
$$
                        \mathfrak c_\eta(\tau\alpha)
                                  =d\,\tau\mathfrak c_\eta(\alpha).
$$
Since $\alpha$ comes from $F$, its ideal obstruction belongs to the $\omega$ component. This is a statement about the actual selected character of the cyclotomic field, with $F$ varying.

## 3. The lifted cocycle and its ramification

Set
$$
                    D_\sigma=\sum_{i=1}^{p-1}i\sigma^i,\qquad
                    \gamma=x^{D_\sigma}.
$$
The group ring identity $(\sigma-1)D_\sigma=p-\sum_i\sigma^i$ gives
$$
                          \frac{\sigma\gamma}{\gamma}
                                      =\frac{x^p}{\alpha}.      \tag{6}
$$
Choose $y^p=\alpha$ and $z^p=\gamma$. For $g\in G_K$ let $t$ be the representative of $\beta(g)$ between zero and $p-1$. Define $u(g),b(g)\in\mathbf F_p$ by
$$
      g(y)/y=\zeta_p^{u(g)},\qquad
      g(z)/z=\zeta_p^{b(g)}
                 \frac{\prod_{i=0}^{t-1}\sigma^ix}{y^t}.
                                                               \tag{7}
$$
The second identity is possible by (6). The product formula extends periodically in $t$, since $N x=y^p$.

Taking products in (7) gives
$$
                   b(gh)=b(g)+b(h)-u(g)\beta(h).
$$
Therefore
$$
                       f(g)=(b(g)+u(g)\beta(g),u(g))            \tag{8}
$$
is an $M$-valued cocycle lifting the Kummer class of $\alpha$. Its restriction to $G_R$ is the pair of Kummer classes $(\gamma,\alpha)$.

Any other lift of $\alpha$ differs, in cohomology, by an element from $H^1(K,\mathbf F_p)$. On restriction to $R$ this multiplies $\gamma$ by an element $z_0\in K^\times$ modulo $p$-th powers. Conversely every such modification is available.

Because $R/K$ is unramified away from $S$, inertia outside $S$ is unchanged on passing to $R$. Thus the lift is unramified there precisely when the adjusted class $\gamma z_0$ has valuations divisible by $p$ away from $S$. The other coordinate $\alpha$ already has this property.

## 4. Exact equivalence with the ideal obstruction

Apply $D_\sigma$ to (4). Since $p$ is odd,
$$
 \begin{split}
             (\gamma)&=\tfrac{p(p-1)}2 j\mathfrak a
                         +(p-jN)\mathfrak b,\\
             (\gamma)&\equiv-jN\mathfrak b\pmod p.
 \end{split}                                                     \tag{9}
$$
Extension of ideals is injective modulo $p$ away from $S$, because each ramification index there is one. It follows that an element $z_0\in K^\times$ with
$$
                            \gamma z_0\in V_S(R)
$$
exists precisely when $[N\mathfrak b]$ is zero modulo $p$ in the $S$-class group. By Section 3 this is equivalent to existence of an $M$-lift of $\alpha$ over $K$ unramified outside $S$.

As $[K:F]$ is prime to $p$, corestriction divided by $[K:F]$ carries such a lift back to $F$ and retains the class $\alpha$. It stays unramified away from $S$. The reverse implication follows by restriction. This proves the claimed equivalence over $F$.

Every actual $[p]$-Kummer lift is unramified outside $S$. Thus (2) follows as a necessary condition. The vanishing of the initial Hilbert symbols for (3) alone did not include this requirement on the ideal in (5).

## 5. Explicit bad-place equations in the locally trivial case

Assume now that $\alpha$ is a $p$-th power in every $F_v$ for $v\in S$, and that (2) holds. Choose $z_0$ as in Section 4.

At a place $w\mid S$ of $K$, choose $y_w\in K_w$ with $y_w^p=\alpha$. In the cyclic étale algebra $R\otimes_K K_w$ solve
$$
                              \frac{\sigma d_w}{d_w}=x/y_w .
$$
The norm is one, so this is possible by Hilbert's theorem 90, also in the split algebra. Formula (6) gives
$$
                              B_w=\frac{\gamma z_0}{d_w^p}
                                            \in K_w^\times .    \tag{10}
$$
By (7)--(8), the adjusted local lift is now the image of the constant-line Kummer class of $B_w$, using the fixed identification with $\mu_p$ over $K_w$.

Let $\mathcal S^\vee$ be the dual isogeny Selmer group over $F$ of the
[exact local isogeny theorem](R2119-exact-local-isogeny-selmer-conditions-and-the-moving-ray-class-group.md).
For the given $\alpha$ the remaining test for the existence of a global $M$-Selmer lift over $F$ is
$$
     \boxed{\sum_{w\mid S}
              \operatorname{inv}_w(B_w,B)_p=0
                       \quad\text{for all }B\in\mathcal S^\vee .} \tag{11}
$$
Here the symbol is the local cup product, using the fixed identification of the constant factor with the roots of unity over $K$, and $B$ is restricted from $F$.

To verify this, first corestrict the chosen $M$-lift to $F$ and divide by $[K:F]$. At every $v\in S$, its quotient class is zero, so its local defect has a representative in $H^1(F_v,\mathbf F_p)$. The allowed subspace of that group is the local $\phi$-Kummer condition. This follows from the exact Kummer diagram for the factorization of multiplication by $p$ through the constant line. A possible ambiguity coming from the connecting image of local $\mu_p$ already belongs to this allowed subspace.

Away from $S$ the lift is unramified, the good local condition. The question is whether one can adjust the constant coordinate globally by a character to satisfy the allowed subspaces at all the remaining places, retaining the good condition elsewhere. Poitou--Tate duality for the constant module identifies the obstruction to this adjustment with the sum of local pairings against every class of the orthogonal Selmer group $\mathcal S^\vee$.

The local projection formula expresses that sum as $[K:F]^{-1}$ times the left side of (11). At places outside $S$, both representatives satisfy the unramified conditions and their contribution is zero. This proves necessity and sufficiency of (11) for the Selmer lift. It also proves that the vanishing is independent of the choices in (10).

In particular (11) is necessary for the actual evaluations in this locally trivial case. Even if the displayed tests vanish, passage from Selmer to the actual Mordell--Weil image remains a further issue.

## References

* [The explicit residual extension](R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height.md), for the cyclotomic character, its radicand and its integral model.
* [The exact local isogeny theorem](R2119-exact-local-isogeny-selmer-conditions-and-the-moving-ray-class-group.md), for the allowed constant-kernel local conditions and the dual Selmer group.
* J. S. Milne, *Arithmetic Duality Theorems*, second edition (2006), Chapter I, Section 4, for Poitou--Tate duality. [Author's text](https://www.jmilne.org/math/Books/ADTnot.pdf).
* A. Morgan and A. Smith, *The Cassels--Tate pairing for finite Galois modules* (2023 manuscript version), Theorem 1.3 and Definition 3.2, for the equivalent pairing through local lifts. [Paper](https://arxiv.org/pdf/2103.08530).
