# R2028. A reach-constrained boundary flux test for the complete balanced outer annulus

Assume a genuine fixed-metric immersion fills the R2020 outer annulus with both specified material second-form traces. Let $S$ be its shape operator and suppose $|\kappa_i|\le c$. The following tests depend only on its metric and the two boundary traces; the actual tensor in the interior is eliminated. For a proposed reach lower bound $r$ one can take $c=1/r$.

Put $P=(\operatorname{tr} S)I-S$, and write $\varepsilon(W)=(\nabla W+\nabla W^*)/2$ for a smooth tangent field on the fixed annulus. Along either circular rim let $D$ denote the conormal pointing toward larger $x$, let $T$ be the positive angular tangent and use the R2020 coefficients $k_n,\tau_g$. Then
$$
{\cal B}(W)=\int_{\rm outer}[k_n\langle W,D\rangle-\tau_g\langle W,T\rangle]\,ds
-\int_{\rm inner}[k_n\langle W,D\rangle-\tau_g\langle W,T\rangle]\,ds
=\int \langle P,\varepsilon(W)\rangle\,dA .
$$
Indeed contraction of Codazzi gives $\operatorname{div}S=d\operatorname{tr} S$. Thus $\operatorname{div}P=0$, and $P D=k_nD-\tau_gT$ is determined by the two prescribed boundary traces. The identity follows from the divergence theorem with the actual inner conormal sign. In particular an intrinsic Killing field has zero flux across the two data together.

On the balanced input, at each material point with $K>0$ both eigenvalues of the positive-time smooth branch of $S$ are negative for the chosen orientation. In fact R1972 gives $n<0$ at the initial endpoint, and opposite elliptic signs cannot interchange at a fixed point in a continuous fixed-metric movie. The same holds for $P$, whose eigenvalues are those of $S$ interchanged. Put $p=-\sqrt K$ where $K>0$ and $p=0$ elsewhere. Necessarily $|K|\le c^2$, and define
$$
 R^2=\begin{cases}
 (c-\sqrt K)^2+(K/c-\sqrt K)^2,&K>0,\\
 c^2+(K/c)^2,&K\le0 .
 \end{cases}
$$
Then $|P-pI|_F\le R$ pointwise. For $K>0$ the two negative eigenvalues have magnitudes $a,K/a$ with $\sqrt K\le a\le c$; both deviations from $\sqrt K$ grow with $a$. For $K<0$, the largest possible sum of squares of the two principal curvatures is $c^2+(K/c)^2$. The stated formula also covers $K=0$.

One thus has, for **every** smooth material field,
$$
\left|{\cal B}(W)-\int p\operatorname{div}W\,dA\right|
\le \int R|\varepsilon(W)|_F\,dA
\le \left(\int R\,dA\right)^{1/2}
      \left(\int R|\varepsilon(W)|_F^2\,dA\right)^{1/2}.
$$
The pointwise center need not be differentiated. This remains valid at all changes of curvature sign, and does not assume that the longitude or its variation is a Killing field. For any finite collection $W_i$, write $\ell_i$ for the centered left functional, $A_{ij}=\int R\langle\varepsilon(W_i),\varepsilon(W_j)\rangle\,dA$ and $M=\int R\,dA$. A sufficient test for impossibility is a nonzero linear combination with $(v^T\ell)^2>M v^TAv$. Conversely, absence of a violation imposes no sufficiency claim. This tests all possible interior interpolants of these same incoming and outgoing curvature rows, unlike a residual of one discretized shoulder fit. A numerical application using R2016 and finite cap data would still require error control on the boundary coefficients and integrals before asserting an obstruction.
