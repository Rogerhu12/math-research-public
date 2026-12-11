# A product bound for the depth of all true poles on a common standard line

Use the hypotheses and notation of [simultaneous reconstruction at the true poles](R2119-simultaneous-reconstruction-and-the-total-exceptional-depth-at-every-true-pole-from-one-standard-binary-line.md). In particular $P\in A(F)$ is the fixed nontorsion trace-zero comparison point, $M=K_f$, $g=[M:\mathbf Q]$ and $S$ is the set of true poles of an original invariant $J$. Write $S_-$ for those $q\in S$ with the two nonmultiplicative binary labels exchanged over the unramified quadratic extension. All terms on the right of the following estimate are independent of the exponents $m_q=-v_q J$ once the comparison data and the support with its splitting types are given.

Choose a symmetric relatively very ample line bundle $\mathscr L$ on the good abelian scheme of $A$ over $\mathbf Z[1/(2p)]$ and a corresponding projective embedding with zero section $[1:0:\cdots:0]$. Such a bundle is obtained from a relatively ample bundle by symmetrizing and taking a sufficiently high power. The base ring is a PID, so a basis can be chosen compatible with the zero section. Let $H=\widehat h_{\mathscr L}(P)$ and take $C_A\ge0$ so that the absolute logarithmic projective height satisfies
$$
                     h(Z)\le\widehat h_{\mathscr L}(Z)+C_A
$$
on all algebraic points. One can use one third of a uniform bound for $|h(2Z)-4h(Z)|$.

Fix a basis of the invariant differentials of this abelian scheme. Form a $g$ by $g$ matrix $\mathcal L$ whose rows give a full set of conjugate eigen-differentials of $M$ in this basis, clearing denominators by one integer. They can be chosen over $M$ and conjugated in its normal closure since the rational differential space is a free $M$-module of rank one and $M$ is separable. The square of the determinant is a nonzero rational integer by permutation of the rows.

**Proposition.** For every such $J$ one has
$$
\begin{split}
  \frac{1}{2p}\sum_{q\in S}m_q\log q
       \ \le{}& 3\sum_{q\in S}\big((\sqrt q+1)^4H+C_A\big)
          +2g\sum_{q\in S_-}\log(\sqrt q+1)\\
        &+\log|\det\mathcal L|+\tfrac12\log\mathcal N_p .
\end{split}                                                       \tag{1}
$$
Here $\mathcal N_p$ is the explicit finite character norm in the reconstruction theorem. The product formula will be applied to algebraic multiples of $P_i$. It need not apply to the ratios of local logarithms.

## The algebraic point near the origin

At $q\in S$, write $X=P_i$ for the reference point on the multiplicative label and $W=P_j-P_k$. The decomposition group fixes $X$, which is defined over the degree-one completion of its cubic field. The point $W$ is defined over an extension of degree at most two. Put
$$
             \alpha_q=q+1-T_q,\qquad \beta_q=q+1+T_q
$$
as endomorphisms of $A$. The quotient kernel is connected and stable under $T_q$, and Eichler–Shimura on the good reduction gives $T_q=\operatorname{Fr}_q+\operatorname{Ver}_q$. Thus $\alpha_q X$ reduces to the origin. In the split case so does $\alpha_q W$. In the ramified quadratic case inertia exchanges $j,k$ and their reductions agree, so already $W$ reduces to zero. In the remaining case $\operatorname{Fr}_q$ acts on the reduction of $W$ by $-1$, whence $\beta_q W$ reduces to zero.

For $q\in S_-$ put
$$
                 E_q=v_q\left(\operatorname{Norm}_{M/\mathbf Q}
                                  (q+1+a_q(f))\right)
$$
and otherwise put $E_q=0$. Deligne's estimate gives nonvanishing and $E_q\log q\le2g\log(\sqrt q+1)$ in the former case. In every row $\omega_\eta$ of $\mathcal L$ we have
$$
              v_q(\omega_\eta(\log\alpha_q W))\ge\tfrac12-E_q .     \tag{2}
$$
Indeed on the formal kernel over extensions of degree at most two all Néron logarithm coordinates have valuation at least $1/2$. For the unramified nonsplit case divide the corresponding value on $\beta_q W$ by $\eta(q+1+a_q(f))$ and multiply by the integral eigenvalue of $\alpha_q$. The formal logarithm in an integral differential basis preserves the minimum coordinate valuation there. Its linear term is invertible and its homogeneous piece of degree $d\ge2$ has denominators dividing $d$, by integration on the radial line. Since $q\ge2p-1$ all these higher terms have strictly larger valuation than the minimum input valuation.

Let $b=m_q/(2p)$, $\delta_q=\max_\eta\delta_{q,\eta}$ and $\Delta_q=v_q(\det\mathcal L)$. If $2b>\delta_q$, simultaneous reconstruction gives $v_q D_{\eta,i,j,k}\ge b-\delta_q$ for every $\eta$. By definition of $D_{\eta,i,j,k}$ the same ratio holds on multiplying both points by $\alpha_q$. Combining with (2), and inverting $\mathcal L$ by the adjugate, shows that the minimum formal parameter valuation $d_q$ of $\alpha_q X$ satisfies
$$
                     d_q\ge b-\delta_q+\tfrac12-E_q-\Delta_q .
$$
In particular in all cases $b\le d_q+\delta_q+E_q+\Delta_q$, since the complementary range already gives $b\le\delta_q/2$.

## Passing to heights

The endomorphism $\alpha_q$ is an isogeny by Deligne's bound, so $\alpha_q X\ne0$. Its projective coordinates in the affine chart at zero include a nonzero coordinate with valuation at least $d_q$ at the selected degree-one place, as every such coordinate vanishes along the zero section. The product formula applied to this coordinate yields
$$
                    d_q\log q\le 3h(\alpha_q X).
$$
One may take $\mathscr L$ above with Rosati fixing $M$ by using the polarization on the orbit quotient induced up to isogeny by the Jacobian, then symmetrizing and taking powers. More generally here $\operatorname{End}_{\mathbf Q}^0(A)=M$ is totally real and its positive involution is the identity. Thus $T_q$ is self-adjoint for the canonical height pairing. The square of the operator norm of $\alpha_q$ is at most $(\sqrt q+1)^4$ by the same bound on all eigenvalues. All conjugates $P_i$ have height $H$. This proves
$$
          d_q\log q\le3((\sqrt q+1)^4H+C_A).
$$
Sum the local inequality for $b$ over $S$, using $\sum_q\Delta_q\log q\le\log|\det\mathcal L|$ and the maximum-over-embeddings estimate (7) of the reconstruction theorem. This gives (1).

This argument charges for killing the reduction of the comparison point by a Hecke endomorphism depending on $q$. In particular (1) still depends on the size of the support primes. It gives no bound on their sizes by itself.
