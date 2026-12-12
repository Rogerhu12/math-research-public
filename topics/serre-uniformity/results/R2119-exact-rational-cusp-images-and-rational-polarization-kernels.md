# Rational cusp images and polarization kernels at every auxiliary prime

Keep the notation $X,Y_r,J_X,J,A,A^\vee,\pi,\lambda,D,Z,D_+,e',n',m,m_+,b_+$ of [the one-line cusp theorem](R2119-both-rational-cusp-signs-and-the-old-new-intersection-at-every-prime.md), for distinct primes $p>37$ and $r\ge5$. Throughout take prime-to-six parts, including on the generators. Set $h=\gcd(m,r+1)$.

**Theorem (proved).** With signs for $w_r$, the images of the rational cuspidal subgroups of $J$ in $A$ are
$$
 \begin{aligned}
   \pi(\mathcal C(Y_r)^{G_{\mathbf Q},-})_{(6)'}
                    &=\langle\pi D\rangle\oplus\langle\pi Z\rangle
                          \simeq\mathbf Z/(e'/m)\oplus\mathbf Z/n',\\
   \pi(\mathcal C(Y_r)^{G_{\mathbf Q},+})_{(6)'}
                    &=\langle\pi D_+\rangle\simeq\mathbf Z/(m_+/m).
 \end{aligned}
$$
Moreover the rational kernel of $\lambda:A^\vee\to A$ away from six is cyclic of order $m$ on the negative sign and cyclic of order $h$ on the positive sign. It consists of cusp classes on both signs. In particular $\pi((m_+/b_+)D_+)$ has order $b_+/h$.

**Proof.** The [original rational torsion calculation](R2119-all-rational-torsion-on-the-original-normalizer-away-from-six-p-is-cuspidal.md) together with [the characteristic-$p$ exclusion](R2119-no-residual-eisenstein-system-in-characteristic-p-at-level-p-squared.md) gives $J_X(\mathbf Q)_{\rm tors,(6)'}=\langle Q_X\rangle$ of order $m$. The [integral degeneracy injection](R2119-trivial-integral-degeneracy-kernel-for-the-nonsplit-normalizer.md) identifies $\ker\pi$ over $\mathbf Q$ with $J_X^2$. The involution exchanges the factors. In particular any rational torsion class of sign $\epsilon$ in this kernel lifts uniquely to $(W,\epsilon W)$ with $W$ rational of the same order. This assertion uses the actual isomorphism onto the old subvariety and has no rational lifting obstruction. Its prime-to-six part therefore lies in $\langle(\alpha^*+\epsilon\beta^*)Q_X\rangle$.

By (4) of the one-line theorem the entire latter group occurs in the given rational cusp subgroup, as the unique order-$m$ subgroup of $\langle D\rangle$ or $\langle D_+\rangle$, respectively. Quotienting (1) there by these subgroups proves both formulas, in particular ruling out any mixed negative relation between the two projected generators.

For $\ker\lambda$ intersect this same group with $\ker(\alpha_*,\beta_*)$. The two coordinates after pushforward are $((r+1)+\epsilon T_r)W$ and $\epsilon$ times that expression by the usual degree and correspondence identities. Here $T_r W=(r+1)W$ by the rational cusp action, also at the $r$-primary part. The negative sign gives no condition and the positive sign gives $(r+1)W=0$ since $2$ is invertible. This proves the polarization assertions, the last one by applying the result to the order-$b_+$ subgroup in $A^\vee$ from the one-line theorem. No assertion of surjectivity onto the rational torsion of the quotient $A$ is needed.
