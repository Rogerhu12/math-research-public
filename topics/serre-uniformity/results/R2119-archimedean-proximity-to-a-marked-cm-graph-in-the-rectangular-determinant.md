# Archimedean proximity to a marked CM graph in the rectangular determinant

**Proved.** Keep the setting of [the rectangular determinant](R2119-a-rectangular-torsion-determinant-for-every-marked-small-quadratic-direction.md), with $\gamma$ a trace-zero Cartan element of square $-m$, $m\le p^2/2^{16}$, at the original rational point. Write $E(\mathbf C)=E_\tau$ in the usual elliptic fundamental domain, and trivialize torsion with the ordered periods $(1,\tau)$. Suppose $\operatorname{Im}\tau_0\ge1/2$, $|\tau-\tau_0|\le1/16$, and that $E_{\tau_0}$ has a degree-$m$ endomorphism inducing $\gamma$ on $p$-torsion in the transported marking. Then
$$
      \log\frac1{|\tau-\tau_0|}
         +\sum_q\frac{a_q}{e_q}\log q
                    \ll \frac{\sqrt m}{p}(h(J)+\log p).              \tag{1}
$$
Here the finite contacts can be any collection allowed in (1) of the cited proof. In particular one may take the collection empty. This concerns the actual Cartan marking, which has only the two signs in its orbit on the specified element.

## Proof

Use exactly the nonzero minor in §4 of the rectangular determinant proof, with $N=d_1d_2$ and $b\ge p/(256\sqrt m)$ there. At any infinite embedding, identify the underlying elliptic curve with the given complex model of the rational curve, keeping the same period coordinates. The conjugated graph is that of $\gamma$ or $-\gamma$. Both have the indicated endomorphism at $\tau_0$ by negation. The division points specifying the rows and the auxiliary translates specifying the columns are continued on the complex disk $|w-\tau_0|\le1/8$ by their rational period coordinates. The differential normalizing the columns continues by a holomorphic twelfth root of the nowhere-zero discriminant, choosing the correct phase at the given embedding.

The line of the determinant has a holomorphic frame of pointwise norm one on this disk. Indeed for every torsion section its line $L_U$ has a fixed positive tensor power canonically trivialized isometrically by multiplication as in §3 of that proof. Take a holomorphic root on the simply connected disk. The same construction works for their tensor products. In this frame let the determinant be $f(w)$. At the center it vanishes to order at least $b\lceil N/2\rceil$: apply the truncated-graph proof over the discrete valuation ring of germs at $\tau_0$, with uniformizer $w-\tau_0$ and $a=1$. Equivalently one may complete, as the elliptic family and its sections over the disk are given by the Weierstrass equations with analytic coefficients, and completion preserves the vanishing order. All evaluation sections are on the required graph on the central fibre.

The norm calculation for the two translated factors of each entry in §3 there gives on the entire disk
$$
           \log |f(w)|\le \log(N!)+ N\left(\frac{2\pi\operatorname{Im}\tau}{12}+O(1)\right).
$$
In fact the multiplicative theta products are bounded uniformly after removing the Gaussian metric factor for $\operatorname{Im} w\ge3/8$, with a uniformized point chosen in the annulus $|Q|<|x|\le1$. The change in imaginary part is bounded. Since $\tau$ lies in the fundamental domain, $2\pi\operatorname{Im}\tau\le\log^+|J|+O(1)$. The maximum principle applied to $f(w)/(w-\tau_0)^{b\lceil N/2\rceil}$ therefore saves
$$
                  b\lceil N/2\rceil\log\frac1{8|\tau-\tau_0|}
$$
at **every** infinite embedding. The finite estimates in the original proof are unchanged. The product formula gives (1) since $|\tau-\tau_0|\le1/16$ makes the last logarithm at least one fourth of $\log(1/|\tau-\tau_0|)$. Non-CM of the original curve ensures the two periods are distinct.
