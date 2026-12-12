# Double Fourier rank at one physical cusp with missing principal series

**Theorem (proved).** Let $p>37$, $d>2$ divide $p+1$, and $\kappa$ be a character of order $d$ on $T=\mathbf F_{p^2}^\times/\mathbf F_p^\times$. Fix a nonsquare $u$, a root $\tau^2=u$ and a primitive $p$th root of unity $\zeta$. Over $\mathbf C$, or over an algebraically closed residue field of characteristic $\ell>p+1$, form the matrix
$$
         S_{\alpha,a}=\sum_{r\in\mathbf F_p}
                      \alpha(r^2-u)\kappa^a(r+\tau)\zeta^r ,
                \qquad a\in(\mathbf Z/d)^\times,                     \tag{1}
$$
initially with every multiplicative character $\alpha$ of $\mathbf F_p^\times$. Then
$$
                           \operatorname{rank}S\ge\varphi(d)/2-1 .    \tag{2}
$$
If fewer than $\varphi(d)/2-1$ rows are removed, some surviving entry is nonzero, and over $\mathbf C$ some surviving entry has magnitude $\gg1/p$. The result is uniform in the physical additive frequency and needs no change of the given cusp.

## 1. The symmetric space of primitive characters

Take column coefficients $v_a=v_{-a}$ and write
$$
                    f(t)=\sum_a v_a\kappa^a(t).
$$
These span a space of dimension $\varphi(d)/2$ by character orthogonality, and $f(t^{-1})=f(t)$. The $p$ points $[r+\tau]$ exhaust $T$ except the scalar direction $[1]$. Opposite indices $r,-r$ give inverse classes since conjugation induces inversion projectively. First impose $f([1])=0$, losing at most one dimension.

For $s\in\mathbf F_p^\times$ put
$$
              b(s)=\sum_{r^2-u=s}\zeta^r f([r+\tau]).
$$
When $r\ne0$ this is $(\zeta^r+\zeta^{-r})f([r+\tau])$. At $r=0$ it is $f([\tau])$. The factors are all nonzero, including in the stated residue characteristics, since a root of odd order cannot have square $-1$ there. Hence $b$ determines all $p$ values and also the omitted value fixed to zero. Its ordinary multiplicative transform is $Sv$. This proves (2) and the nonzero assertion.

For the complex estimate choose a symmetric vector $v$ of norm one with $f([1])=0$ and $(Sv)_\alpha=0$ on the removed rows. The dimension count guarantees its existence. The full norm of $f$ is $\sqrt{p+1}$. All factors $|\zeta^r+\zeta^{-r}|$ are $\gg1/p$, by the distance of $2\pi r/p$ from an odd multiple of $\pi/2$ (allowing any primitive root). Combining each pair into one entry costs at most another factor $\sqrt2$. Thus $\|b\|_2\gg1/\sqrt p$ and $\|Sv\|_2=\sqrt{p-1}\|b\|_2\gg1$. Cauchy gives a surviving entry of magnitude $\gg1/\sqrt{(p-1)\varphi(d)}\gg1/p$.

## 2. Removing the small orders

For example write
$$
               L_0=\left\lceil
                         16(p-1)\tau_0(p-1)/\varphi(d)
                        \right\rceil
$$
where $\tau_0$ is the divisor function. The rows with $(p-1)/\operatorname{ord}\alpha>L_0$ number at most $(p-1)\tau_0(p-1)/L_0\le\varphi(d)/16$, by grouping the orders dividing $p-1$. If $d\gg p$, then $L_0=p^{o(1)}$ by the elementary divisor and totient bounds. For large $p$ the remaining rows are all regular.

## 3. Transfer to the actual comparison

In [the shift-operator theorem](R2119-rational-shift-operators-for-coupled-hecke-and-high-order-rotation-characters.md), it suffices that the good count $t$ hold at every primitive angle and only for a union of regular type orbits, provided the missing characters (including the nonregular ones) number less than $\varphi(d)/2-1$. The even-$d$ extension is justified in [the two dyadic exclusions, §3](R2119-two-dyadic-power-exclusions-without-a-common-quadratic-field.md). Indeed all short operators are constructed orbit by orbit, with a surviving pair at every retained type and every primitive angle. At a fixed pole, the weighted logarithms therefore force precisely the corresponding entries of (1) to vanish, by the ordered-pair projector and the primitive unipotent functional in the shift proof. Changes of labels or of the affine coordinate multiply entries by units of absolute value one, and simultaneous inversion of the angle only permutes the primitive columns. In particular the affine coordinate and the additive frequency can be fixed once before varying either index. This contradicts (2). In the complex proof the lower bound $\gg1/p$ in place of $1/3$ still gives a first coefficient bounded below by a fixed negative power of $p$ after the unitary normalizations and orbit projection. It changes only the absolute constant multiplying $\log p$ at the logarithm threshold. This proves the same integrality, height and multiplicity conclusions on that smaller list of types.
