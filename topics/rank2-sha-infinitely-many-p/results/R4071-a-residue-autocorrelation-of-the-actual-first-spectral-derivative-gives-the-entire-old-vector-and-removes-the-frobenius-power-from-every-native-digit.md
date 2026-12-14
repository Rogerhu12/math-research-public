# R4071 — A residue autocorrelation of the actual first spectral derivative gives the entire old vector and removes the Frobenius power from every native digit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-residue-autocorrelation-of-the-actual-first-spectral-derivative-gives-the-entire-old-vector-and-removes-the-frobenius-power-from-every-native-digit.md)。以下保留全部证明正文。

# A residue autocorrelation of the actual first spectral derivative gives the entire old vector and removes the Frobenius power from every native digit

On the original ordinary curve use the integral unit spectral summand, $Z=\pi^{-1}D\log\Psi_\pi$, and the [full second derivative vector](../notes/2026-12-14-the-entire-original-ordinary-second-derivative-is-one-fixed-old-functional-of-a-global-integral-vector-with-a-finite-algebraic-approximation-at-every-precision.md). Write
$$
   C=(\log L)/p,\quad V=CZ,\quad W_p=C^2Z/2,\quad
   \tau_U f(P)=f(P+U).
$$
At each nonzero prime-to-$p$ old point $U$, the full branch satisfies the characteristic-zero identity
$$
           \operatorname{Res}_{]O[}\,V(P)V(P+U)\omega=-2hW_p(U).          \tag{1}
$$
The residue is around the entire origin residue disc. Both factors are the same actual integral first derivative, in their specified translates.

For the topology let $t$ be an integral local parameter at $O$ and put $\mathcal B_O=\varprojlim_n((\mathcal O/p^n)[[t]][1/t])$. Rational integral functions regular off the two old sections $O,-U$ have expansions in $\mathcal O[[t]][1/t]$ at $O$, hence the $p$-adic completion $R_{O,-U}$ maps continuously to $\mathcal B_O$. The residue in (1) means the $t^{-1}dt$ coefficient there. Multiplication, integral differentiation and this coefficient functional are continuous for the $p$-adic topology; a total derivative has zero residue. In particular the residue of a product of integral inputs times $\omega$ is integral. The maps from each of the single-puncture completions $R_O,R_{-U}$ to $R_{O,-U}$ are continuous.

Now use the finite polynomials $C_N=p^{-1}\sum_{i=1}^N(-1)^{i-1}(L-1)^i/i$. The even order $e=p-1$ gives self-adjointness of each $C_N$ for the bilinear residue by finite integration by parts. By integral unit-summand convergence, $C_NZ\to V$ in $R_O$. In the other single-puncture completion $C_N(\tau_U V)\to\tau_U C^2Z$ by the same convergence and translation compatibility. Take the limit of the two products in $R_{O,-U}$ and then their $t^{-1}dt$ coefficients. This proves the interchange without requiring a common overconvergent annulus for the spectral logarithms.

For an integral function $f$ analytic on the origin disc the actual rational poles of $Z$ there give
$$
  \operatorname{Res}_{]O[} Z f\omega
      =\pi^{-1}\sum_{T\in E[\pi]}f(T)-h f(O).
$$
For rational tests integral away from $-U$, take a circle $|\pi|^{1/(p-1)}<|t|<1$ sufficiently near its outer boundary. The partial sums of the geometric expansion of $(1+\pi B)^{-1}$ converge there, giving the same Laurent residue of $Zf$ as in $\mathcal B_O$. The circle encloses all connected kernel points; their actual simple residues from $Z=\zeta(\pi P)-h\zeta(P)$ give the displayed sum. Rational integral approximants to a general $f\in R_{-U}$ converge in the $p$-adic coefficient topology, also after evaluation at all the indicated points since they belong to the origin disc. Both sides thus pass to the limit. The average over $E[\pi]$ is the complement of the unit projector on the origin disc. Apply this to $f=\tau_U C^2Z$, which belongs to that unit summand on the disc; (1) follows.

There is a lower-order rational formula for every reduced entry. Put
$$
  v=\overline V,\qquad J_1(x)=\overline{(DF_p-hx)/p},\qquad
  w=y^2/225 .
$$
Here $J_1$ denotes a polynomial in $x$, and is distinct from the fixed torsion zeta coordinates in the preceding calculations. There is a polynomial $P_p(w)$ over $\mathbf F_p$, unique up to its constant, of exact degree $(p-1)/3$, such that
$$
  dP_p(w)=v\omega,\qquad
               2h\overline W_p(U)=\operatorname{Res}_O
                                      P_p(w)(\tau_U J_1)\omega.         \tag{2}
$$
Scalars on the right of a reduced identity are understood at the study mark. To prove this, (3) of the [twice-divided calculation](../notes/2026-12-14-the-twice-divided-genuine-ordinary-vector-is-integral-on-the-whole-affine-curve-and-has-a-pole-of-exact-order-three-p-minus-two.md) gives $v=\overline{(F_p-Z)/p}$. Hence
$$
        v=\overline{(F_p-DB)/p}+\bar h^{-1}\overline B\,D\overline B ,
$$
with the first term of order at most $p$ at $O$ and the second of exact order $2p-1$. There are no other poles. The function $v$ has rotation character $-1$ in exponent notation, so $v\omega$ descends to a differential on the quotient $w$-line with only the infinity pole. At the index-six point $O$ its pole order is $2p-1$; the descended polynomial times $dw$ accordingly has a polynomial primitive of degree $(p-1)/3<p$, over $\mathbf F_p$. The leading coefficient remains nonzero under this integration.

By the [first divided Frobenius comparison](../notes/2026-12-14-the-first-global-division-of-the-actual-old-eisenstein-vector-and-a-nonzero-fixed-cartier-image-on-the-original-cm-curve.md), in characteristic $p$ one has
$$
             Dv=J_1+\bar h^{-1}x^p,\qquad
                        \mathcal C(J_1\omega)=-x\omega.
$$
The Cartier image of $P_p(w)\omega$ is holomorphic: it has no pole except possibly $O$ and order at most two there, since the input has order at most $2p-2$. Its rotation character is that of $\omega$; the other line in the space of differentials of order at most two at $O$ is generated by $x\omega$ and has a different character. Therefore $\mathcal C(P_p(w)\omega)$ is proportional to $\omega$. Since $x(P+U)$ is regular at $O$, the Cartier residue rule now gives
$$
       \operatorname{Res}_O P_p(w)\,x(P+U)^p\omega=0
$$
at every nonzero old mark, without taking its weighted sum. Reduce (1) and integrate $dP_p(w)$ once by parts. The displayed vanishing removes the whole translated Frobenius power from $D v$, proving (2). The constant choice in $P_p$ does not affect a residue at a regular translated mark.

Consequently the exact native first allowed digit can be extracted from the polynomial $J_1$ of degree at most $(p+1)/2$:
$$
        h^2e^2 M_2/p^2
             \equiv\sum_U r_U\operatorname{Res}_O
                          P_p(w)(\tau_U J_1)\omega\pmod p .
$$
Formula (1) retains the entire native moment in characteristic zero by the old functional identity. Formula (2) isolates the first divided class with its fixed nonzero Cartier image at every individual old evaluation. Its weighted residue on the original character is still to be controlled.
