# R2443 — The native wild period paired with its inverse and a fixed-weight test for ordinary degree two

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-native-wild-period-paired-with-its-inverse-and-a-fixed-weight-test-for-ordinary-degree-two.md)。以下保留全部证明正文。

# The native wild period paired with its inverse and a fixed-weight test for ordinary degree two

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and take a sufficiently large good split prime $r$. In the same native anticyclotomic group $\Gamma$ use the ordinary definite quaternionic theta element $\vartheta$ of $E$ and the primitive Katz measure $K_0$ on the branch of the arithmetic CM character $\phi$ of $E$. Use the fixed vector and CM periods of [the genuine wild order theorem](../notes/2026-12-12-the-ordinary-wild-discriminant-exactly-cancels-the-gauss-factor-in-the-genuine-toric-order.md) and [the ordinary unary divisor theorem](../notes/2026-12-12-the-complete-zero-divisor-and-unit-content-of-the-original-ordinary-unary-measure.md). Write $f^*(T)=f((1+T)^{-1}-1)$, and extend scalars to the complete unramified coefficient DVR containing the ordinary markings. Then for a unit $c_r$,
$$
                        \vartheta\vartheta^*=c_r K_0 K_0^*.        \tag{1}
$$
In particular at every primitive native character, their normalized cyclotomic valuations are equal, including at zeros. If $M_0$ is the actual Mellin transform of the degree-$90$ unary theta section on the unit ball, we obtain
$$
 \begin{split}
     \mu(\vartheta)&=0,\qquad
     \lambda(\vartheta)=\lambda(K_0)=2\lambda(M_0),\\
     v_{\pi_n}\vartheta(\chi)&=2v_{\pi_n}M_0(\chi^\alpha),
               \qquad \pi_n=\zeta_{r^n}-1
 \end{split}                                                     \tag{2}
$$
for $\chi$ primitive of order $r^n$; $\alpha\in\mathbf Z_r^\times$ is the change of generator in the unary divisor theorem. In particular [the native residual equality](../notes/2026-12-12-one-pure-wild-sample-determines-the-entire-native-residual-tower-below-the-cyclotomic-threshold.md) is finite at every such prime with
$$
                  \dim_{\mathbf F_r}\operatorname{Sel}_r(E/N_\infty)
                                =4\lambda(M_0).
$$

Put $\rho=\langle\widehat\phi/\widehat{\bar\phi}\rangle$ for the projection of the CM ratio to the principal units in the chosen ordinary embedding. For **every positive integer $k$**, the following are equivalent:
$$
           \lambda(\vartheta)=2
            \quad\Longleftrightarrow\quad
           v_r K_0(\rho^k)=2(1+v_r k).                            \tag{3}
$$
Otherwise the right-hand valuation is at least $2(2+v_r k)$. The argument of $K_0$ here denotes evaluation of the already $\phi$-twisted branch at $\rho^k$. Its interpolated Hecke character has type $(1+k,-k)$; the finite correction to $\phi(\phi/\bar\phi)^k$ is the inverse $k$-th power of the Teichmüller part of the CM ratio. Thus $k=1$ gives a fixed infinity type $(2,-1)$ and varying finite conductor, with exact required valuation two. If $r-1\mid k$, the correction is trivial, and (3) is equivalent to $v_r(C^{(k)}(0))=1+v_r k$ in the marked Néron normalization. These statements concern the input at the original study prime; they give no cross-prime nonvanishing assertion.

## An orbit-invariant quotient of genuine interpolations

For a primitive native finite character $\chi$ of conductor $r^b$, the product $\vartheta(\chi)\vartheta(\chi^{-1})$ interpolates $L(E/K,\chi,1)$ times the split factor $r^b\alpha_r^{-2b}$ and fixed nonzero period factors. At the old places the character is trivial on the torus: the old primes $2,3,5$ are inert or ramified, and the unramified local anticyclotomic character there has order at most two. Thus every remaining factor is independent of the choice of primitive character. This follows directly from the unaveraged integral and ordinary stabilization in the wild order theorem. The ordinary unramified eigenvalue $\alpha_r$ is fixed throughout at each $r$.

For $K_0(\chi)K_0(\chi^{-1})$ the product of the two interpolated complex Hecke values is the same $L(E/K,\chi,1)$. In the arithmetic convention one writes the two factors using $\phi$ and opposite angular characters; conjugation of ideals replaces one by the factor for $\bar\phi$. At the two places above $r$ the characters are ramified, so the unramified interpolation Euler corrections are absent. The two Katz interpolation formulas have the same infinity type and use the same CM periods. Their varying local factors at the ordinary CM place are Tate epsilon factors for a fixed unramified character times respectively $\xi$ and $\xi^{-1}$, where $\xi$ is the local angular character. For identical conductor $b$ their product is independent of the angular character: the unramified uniformizer powers depend only on $b$, the character factors at a fixed choice of additive parameter cancel, and the two primitive Gauss sums multiply to $\xi(-1)r^b=r^b$. This argument also applies in the reciprocal convention for both local factors. See [Katz interpolation with its local epsilon factor, formula (16)](https://doi.org/10.1093/imrn/rnab322) and [ordinary quaternionic interpolation, §4.1](https://arxiv.org/html/2408.13932v3#S4). All assertions can first be made for algebraic special values divided by the fixed complex periods, and then in the chosen ordinary embedding.

Consequently, at fixed $b$ the ratio of the two products is constant wherever defined, and their zero sets coincide there. The fixed-split-prime $\mu=0$ theorem for the CM quaternionic Rankin measure [Burungale–He–Kobayashi–Ota, Theorem 5.15](https://arxiv.org/html/2408.13932v3#S5.SS4.SSS1) applies: the CM sign is positive, the prime splits, and it is away from the old conductor. Their measure is the square of the ordinary theta element. Changing a fixed old test vector having nonzero toric functional changes the normalized primitive products by a fixed algebraic factor, because the local characters at these places are trivial; the scalar is a unit at sufficiently large $r$. The ordinary primitive normalization at $r$ changes the integral fixed vector by a unit for sufficiently large $r$. Hence $\mu(\vartheta)=0$. The unary divisor theorem gives $\mu(K_0)=0$. In particular both products are nonzero at all sufficiently deep primitive characters by Weierstrass preparation.

Let $A=\vartheta\vartheta^*$, $B=K_0K_0^*$ and $[d](T)=(1+T)^d-1$. For every $d\in\mathbf Z_r^\times$ the integral series $A([d](T))B(T)-A(T)B([d](T))$ vanishes at infinitely many primitive characters by constancy on each conductor orbit. A nonzero integral series over the complete unramified DVR has only finitely many zeros in the open disk by Weierstrass preparation. Thus $A/B$ is invariant under all these power substitutions. In the formal Laurent variable $z=\log(1+T)$, taking $d=1+r$ multiplies the coefficient of $z^h$ by $(1+r)^h$. Its fixed Laurent series are constants. The equality of contents makes the constant an $r$-unit, proving (1). Cyclotomic inversion is Galois over the unramified coefficient field and preserves the valuation of each series value. Taking valuations in (1) and the unary square identity proves (2).

## Fixed positive weight with its finite correction

The unary divisor theorem gives $K_0(T)=u_r(1+T)^{z_r} M_0([\alpha](T))^2$ with $u_r$ a unit. Furthermore $K_0(0)=0$ by the original complex central vanishing and unramified interpolation at the weight-one CM type; hence $M_0(0)=0$. The normalization of the generator $\gamma$ gives $v_r(\rho(\gamma)-1)=1$ and $[\alpha](\rho(\gamma)^k-1)=(1+r)^k-1$, of valuation $1+v_r k$ at odd $r$. For an integral constant-free series $M_0(S)=S(m_1+m_2 S+\cdots)$, at any $S$ of positive integral valuation the quotient $M_0(S)/S$ is a unit exactly when $m_1$ is a unit. Otherwise its valuation is at least one. Apply (2) to get (3) and the gap. This applies at $k=1$ even though its finite correction generally has growing order. It does not replace that correction by the trivial character.

Finally for $r-1\mid k$ the ordinary physical interpolation reads $M_0((1+r)^k-1)=\Omega_1^k C^{(k)}(0)+O(r^k)$ with $\Omega_1$ an ordinary unit. Since $k\ge r-1$ is greater than $1+v_r k$, the error does not affect the exact first possible valuation. This proves the uncorrected positive-weight assertion.