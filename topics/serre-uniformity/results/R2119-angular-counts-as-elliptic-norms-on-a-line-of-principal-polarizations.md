# The angular counts are elliptic norms on a single line of principal polarizations

Use the scalar-Frobenius models, frames with $\partial H=1$, full automorphism numbers $w_Z$ and set $\Omega$ of [the three-harmonic theorem](R2119-three-angular-harmonics-on-every-pair-of-supersingular-curves.md). All group schemes and subgroups at $p$ below are scheme-theoretic. Fix an ordered pair $E,F$ and $z\in\Omega$. In $A=E\times F$ with its product principal polarization take the subgroup
$$
           L\subset A[\mathrm{Fr}]\simeq\alpha_p^2
            \quad\text{with tangent spanned by }(1,-1/z)
$$
in the dual frames. Write $\mathrm{Fr}$ for relative $p$-Frobenius.

**Theorem (proved).** The quotient $\pi:A\to B=A/L$ carries the polarization $\lambda_B$ pulling back to $p$ times the product polarization. Its kernel $W$ is $\alpha_p^2$ over $\mathbf F_{p^2}$. For every line $l\in\mathbf P(W)(\mathbf F_{p^2})$ let $\pi_l:B\to A_l$ be the quotient with its descended principal polarization. One distinguished line $l_0$ gives $A_{l_0}=A^{(p)}$, and the other $p^2$ lines give the following exact expression for (2) of the three-harmonic theorem:
$$
 \mathcal N_{E,F}(z)=
   \frac1{w_F}\sum_{l\ne l_0}\sum_Z\frac1{w_Z}\sum_{m=1}^t u_m
         \sum_{\substack{g:A_l\to Z,\ gg^\dagger=[m]\\
                      d(g\pi_l\pi|_E)\ne0}}
          \operatorname{Norm}_{\mathbf F_{p^2}/\mathbf F_p}
                          (d(g\pi_l\pi|_E))^{-2}.                 \tag{1}
$$
Here $g$ ranges over homomorphisms and $\dagger$ takes adjoints for the principal polarizations. The curves $Z$ and the index bound $t$ are as in that theorem. The sum uses marked quotients. Isomorphic targets from different lines are counted separately.

This converts a degree sum $pm$ into a polarized norm $m$ with a dependence on one tangent direction. The line of quotients is the Moret–Bailly construction, see V. Karemaker, [*Geometry and arithmetic of moduli spaces of abelian varieties in positive characteristic* (Arizona Winter School 2024 notes), Example 3.3](https://staff.fnwi.uva.nl/v.z.karemaker/AWS2024Karemaker.pdf#page=22). We give details of the indexing and the weights here.

## 1. Exactly the required lines

The reduction of $\operatorname{Hom}(E,F)$ modulo $p$ injects into maps $E[p]\to F[p]$ by the quotient property of multiplication by $p$. This space of reductions has dimension four over $\mathbf F_p$ and the differential maps it onto $\mathbf F_{p^2}$. Indeed use the classical Deuring theorem (M. Deuring, *Die Typen der Multiplikatorenringe elliptischer Funktionenkörper*, 1941) giving a maximal order for each supersingular endomorphism ring, and the prime-to-$p$ isogeny between any two supersingular curves. Precomposition or postcomposition by such an isogeny is invertible on the indicated reductions by using the dual. The differential on the endomorphism ring is a unital ring map to $\mathbf F_{p^2}$. The local maximal order modulo $p$ has a square-zero radical and quotient $\mathbf F_{p^2}$ by the unramified quadratic presentation $\mathcal O_{p^2}+\mathcal O_{p^2}\Pi$, $\Pi^2=p$, $\Pi a=\bar a\Pi$. Thus the differential induces an isomorphism on that quotient. All homomorphisms descend to $\mathbf F_{p^2}$ by equality of scalar Frobenius.

In particular there are $p^2$ distinct restrictions $\phi$ with $d\phi=-1/z$. Each comes from a separable prime-to-$p$ isogeny since there is no geometric étale $p$-torsion. Its degree reduces to $(-1/z)^{p+1}=-1$ by the normalized differential rule. Its graph in $A[p]$ is therefore maximal isotropic for the product pairing by functoriality of the Weil pairing. All these graphs contain $L$, since maps of $\alpha_p$ are determined by the tangent. A further maximal isotropic subgroup containing $L$ is $A[\mathrm{Fr}]$, by the Frobenius pullback of the principal polarization.

By polarization descent $W=L^\perp/L$ has order $p^2$. Each of these $p^2+1$ subgroups modulo $L$ is a copy of $\alpha_p$ in $W$ defined over $\mathbf F_{p^2}$. For a graph this follows from $E[p]/E[\mathrm{Fr}]=\ker V$ on the twist, with Verschiebung kernel $\alpha_p$ by supersingularity. Any two distinct such subgroups have zero intersection and their product maps isomorphically onto $W$. This gives the claimed structure and exhausts its rational lines, with $l_0=A[\mathrm{Fr}]/L$. Descent to the quotient by any of the lines gives a principal polarization. Each $A_l$ has the same scalar $p^2$-Frobenius since the quotient is defined there. Thus the homomorphisms in (1) also descend there, or one can pull them back to $A$ to see this.

## 2. Factorization of pairs

Let $\alpha:E\to Z,\ \beta:F\to Z$ be a contributing pair in the original count, and put $i=\deg\alpha$, $j=\deg\beta$. Then $i+j=pm$, with both degrees prime to $p$. The kernel of $f=(\alpha,\beta):A\to Z$ on $A[p]$ is the graph of
$$
               \phi=-\beta^{-1}\alpha=-j^{-1}\beta^\dagger\alpha
                                    \quad\text{on }E[p].
$$
It is a restriction from the preceding list since the reciprocal of $j$ can be lifted to an integer and $d\phi=-1/z$. Thus $f=g\pi_l\pi$ for one such $l\ne l_0$ and unique $g$. The map $Q_l=\pi_l\pi$ satisfies $Q_l^\dagger Q_l=[p]$ and $Q_l Q_l^\dagger=[p]$. Hence
$$
                     [pm]=ff^\dagger=[p]gg^\dagger
$$
and $gg^\dagger=[m]$.

Conversely let $g$ occur in (1) and put $f=gQ_l$. Its first component has nonzero differential, thus has positive degree prime to $p$. The degree sum is $pm$ by the same adjoint identity, so its second component also has degree prime to $p$ and is nonzero. Its restriction to the graph is zero, giving $d\beta/d\alpha=z$. This is an inverse bijection on actual maps. Finally the norm of $d\alpha$ is the reduction of its degree, so the weights are exactly those of the original count. In particular the three-harmonic constraint applies to (1) for every functional annihilating the ramified Shimura image.
