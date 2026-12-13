# The native moving inverse angle is a forward angle of the actual moving derivative with an exact phase and a characteristic-zero trace correction

Keep the original $G=f^{-1}\sum_d t(d)E_1^*(X+T_d)$, $f=90$, at a sufficiently large ordinary $\pi$ and take a generator $T$ of $E[\bar\pi]$ in the marked residue field of $\pi$. Let $c$ be the true translation constant for $\partial\log(\Psi_\pi/\Psi_{\bar\pi})$, so $c=\widetilde{\pi E_1^*([\pi]T)}$ and $c^{p-1}=a_p\bmod\pi$. For every fixed $k\ge5$, $k\equiv5\bmod6$, and also for the moving index $k=p-2$, the following interchange of the two genuine étale sums holds in that residue field:
$$
        \sum_{j\ne0}j^k\partial G([j]T)
             =(fc)^{1-k}\sum_{j\ne0}j\,\partial^kG([j]T).             \tag{1}
$$
In particular
$$
        \sum_{j\ne0}j^{-1}\partial G([j]T)
            =\frac{f^2c^2}{a_p}\sum_{j\ne0}j\,\partial^{p-2}G([j]T).  \tag{2}
$$
This removes the inverse character at the explicit cost of a moving invariant derivative on the same physical table. The fixed-order cases are units; a uniform unit assertion at the moving index would be a further result.

## The two normalizations

Use the fixed old $C=\sum_P r_PE_1^*(P)E_1^*(X+P)$ and set $\beta_k=[z^k](C+\zeta G)$. In fact the rational part $R$ of the [original Fourier companion](2026-12-13-a-single-low-weight-old-companion-gives-both-hypergeometric-coefficient-truncations-of-the-rational-adjacent-critical-ratio-at-the-moving-prime.md) $B_{\rm old}=fE_1^*G+R$ is exactly $fC$. At each old pole the holomorphic simple residue of $fE_1^*G$ is $-fr_PE_1^*(P)$. The pure antiholomorphic principal-part formula for $B_{\rm old}$ therefore gives the other residue $fr_PE_1^*(P)$, with no other poles of $R$. Both $R$ and $fC$ have weight $-1$, so their difference is the zero constant. The cited Taylor formula for the old spectral coefficient becomes
$$
                            b_k=f^{1-k}k!\beta_k .                      \tag{3}
$$
In particular the old Gauss sign is already incorporated in (3).

The forward first additive moment identity in the [opposite derivative formula](2026-12-13-a-unit-for-every-fixed-opposite-tautological-derivative-in-its-first-visible-class-and-the-exact-sixth-digit-of-the-true-diagonal-logarithm.md) is
$$
          \frac c{k!}\sum_j j\,\partial^kG([j]T)
                         =\bar\pi^{k+2}t(\bar\pi)^{-1}\beta_k.          \tag{4}
$$
It remains valid for $k=p-2$. In fact the starting identity is an exact identity of rational functions over the residue field. To take the $z^{p-2}$ coefficient in its simple-pole product, $G$ is needed through degree $p-1$ and vanishes to order six. Hence reversion of its formal parameter needs only the logarithm coefficients through degree $p-6$. For $\zeta$ the highest required degree is $p-8$; all integrations after removing its simple pole use denominators strictly below $p$. The regular pullbacks of $C$ and the translates at the étale labels only require the additive formal parameter through degree $p-2$. All the relevant substitutions and $(p-2)!$ are integral at the study prime. Thus the same coefficient calculation proves (4) uniformly at that moving index.

For the other angular sum put $c'=\widetilde{-\pi E_1^*(T)}$. The [fixed-index old projector](2026-12-13-the-entire-old-principal-part-spectrum-and-a-unit-on-every-fixed-positive-etale-moment-of-the-original-first-derivative-in-its-unit-class.md) and its [two-operator moving-index version](2026-12-13-two-integral-auxiliary-isogeny-projectors-reach-the-moving-inverse-character-and-identify-its-precise-first-digit-with-the-adjacent-old-hecke-value.md), with the marking interchanged, give
$$
          (-c')^k\sum_j j^k\partial G([j]T)
                                    =\bar\pi^2 t(\bar\pi)^{-1}b_k .
$$
The additive étale zeta coordinate and $[\pi]$ acting on $E[\bar\pi]$ give $c=-\widetilde{\bar\pi}\,c'$: the scalar $\pi\bmod\bar\pi$ on that group equals $\bar\pi\bmod\pi$ in the rational residue field. Substitution of (3) and (4) proves (1), including its phase. At $k=p-2$ use $f^{p-1}=1$, $c^{p-1}=a_p$ to get (2).

## What changes beyond the first residue digit

On the old-trivial ray $\pi\equiv1\bmod2f^2$ let $A=\partial\log(\Psi_\pi/\Psi_{\bar\pi})$ in characteristic zero and $I_{\bar\pi}$ be the sum over complete isogeny fibers. There is the exact rational-function identity
$$
 I_{\bar\pi}(AG)(Y)=\bar\pi(\bar\pi-\pi)C(Y)
                   +\bar\pi\sum_{S\in E[\pi]}G(S)E_1^*(Y-[\bar\pi]S). \tag{5}
$$
The sum of the coefficients in the second term is zero by the original connected distribution. To prove (5), inspect its poles. At the old labels $A(-P)=(\bar\pi-\pi)E_1^*(P)$ and the trace scales the residues by $\bar\pi$. At connected nonzero $S$ the logarithmic residue of $A$ is one, giving the second term. At opposite nonzero points the logarithmic residue is minus one and their total contribution above $Y=O$ is zero by the opposite distribution and $G(O)=0$. The origin itself is regular for $A$ in characteristic zero. All remaining terms are regular. The six-unit weight is $-1$ on both sides and eliminates the constant. In characteristic $p$ the new connected poles coalesce at $O$; (5) explains which physical connected row is present before reduction. Thus lifting the interchange to the four digits of the original ordinary test requires control of an actual new-layer Cauchy sum.
