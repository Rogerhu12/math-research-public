# The canonical central local target and a weaker sufficient comparison

Retain the fixed $E=E_{137}$, the generalized Jacobian $J$ of the reduced modulus $(T)+(-T)$, the lift $v$ and its extension class $R=2T$ from R112. The torus is split over $K=\mathbf Q(i)$ and its orientation is fixed. The statements about $J$ below are unconditional. The final comparison with the original Brandt moment is explicitly a sufficient hypothesis, not a proved identity.

## 1. The target is a canonical character after reduction

At a good prime of $K$ above a rational split prime $Q$, write $\bar J,\bar E$ for the reductions, $a=Q+1-\#\bar E(\mathbf F_Q)$ and $N=Q+1-a$. There is a unique character
$$
 \chi_Q:\bar J\longrightarrow\mathbf G_m
 \quad\hbox{whose restriction to the torus is }[N].
 \tag{1}
$$
In additive notation for homomorphisms it is
$$
 \iota\chi_Q=F_{\bar J}+V_{\bar J}-[a],\qquad
 \chi_Q(\bar v)=[N]\bar v=Z_Q .
 \tag{2}
$$

Here $F$ is the $Q$-Frobenius. To construct $V$ without assuming an additional splitting, use the classification of extensions of an elliptic curve by $\mathbf G_m$ by its dual curve. An endomorphism with quotient $\alpha$ and torus map $[m]$ exists exactly when $\alpha^\vee\bar R=m\bar R$, and is unique since $\operatorname{Hom}(\bar E,\mathbf G_m)=0$. The elliptic Verschiebung satisfies $V_{\bar E}^\vee=F_{\bar E}$ under the principal polarization. Since $\bar R$ is rational, $F_{\bar E}\bar R=\bar R$. Thus $V_{\bar E}$ lifts uniquely with torus map the identity. Both composites with $F_{\bar J}$ have quotient $[Q]$ and torus map $[Q]$; uniqueness gives $FV=VF=[Q]$.

The elliptic Frobenius relation is $F_{\bar E}+V_{\bar E}=[a]$. Therefore the right side of (2) factors through the torus, with restriction $[Q]+[1]-[a]=[N]$. More generally, restriction gives an injection
$$
 \operatorname{Hom}(\bar J,\mathbf G_m)\hookrightarrow\mathbf Z
$$
with image the annihilator of $\bar R$. This follows from the same pushout classification and proves uniqueness in (1). On rational points $F=1$ and $V=Q$, proving the evaluation in (2).

There is no corresponding fixed characteristic-zero character of this slope. In fact
$$
 \operatorname{End}_{\bar K}(J)=\mathbf Z.
 \tag{3}
$$
An endomorphism acts by some $\alpha\in\mathbf Z[i]$ on $E$ and by $[m]$ on the torus. Compatibility gives $(\bar\alpha-m)R=0$. The point $R$ is not torsion, so the nonzero-isogeny property forces $\alpha=m$. Uniqueness again follows from $\operatorname{Hom}(E,\mathbf G_m)=0$. In particular the nonreal Hecke eigenvalue $4i$ of the original Brandt vector cannot act as a fixed endomorphism of this single $J$. Formula (2) is instead an actual character of its finite-field reduction.

## 2. Every useful auxiliary prime requires the mixed central part

Let $p$ be an odd study prime outside the fixed bad set, and let $Q$ be good, split in $K$, with $Q\equiv1\bmod p$. If
$$
                          Z_Q\notin(\mathbf F_Q^\times)^p,
 \tag{4}
$$
then
$$
 \bar E(\mathbf F_Q)[p]=0,\qquad p\nmid N,\qquad
 H^0(\mathbf Q_Q,E[p])=H^1(\mathbf Q_Q,E[p])=0 .
 \tag{5}
$$
Moreover the torus inclusion induces an isomorphism
$$
 H^1(\mathbf Q_Q,\mu_p)\ \xrightarrow{\ \sim\ }\
 H^1(\mathbf Q_Q,J[p]).
 \tag{6}
$$
Under (6), the Kummer class of $v$ is $N^{-1}\kappa_Q(Z_Q)$, with the fixed torus orientation.

Indeed Frobenius on $E[p]$ lies in the Cartan $(\mathbf Z[i]/p)^\times$ and has determinant $Q=1\bmod p$. This algebra is étale because $p$ is odd. If Frobenius has a $1$-eigenvector, it is the identity: in the split case the other eigenvalue is also $1$, and in the inert case multiplication by an element of $\mathbf F_{p^2}$ has a $1$-eigenvector only for that element $1$. Then all of $E[p]$ is rational. The finite abelian group $\bar E(\mathbf F_Q)$ has exponent dividing $N/p$, since its $p$-Sylow group has at least two nontrivial cyclic factors. It follows that $[N/p]\bar v$ belongs to the torus. Hence $Z_Q=[p]([N/p]\bar v)$ is a $p$-th power, contrary to (4).

Thus Frobenius minus the identity is invertible, and $N=\det(1-F)$ is nonzero modulo $p$. At the prime $Q\ne p$, the representation $E[p]$ is unramified. The unramified part of local $H^1$ is $E[p]/(F-1)E[p]$, and the tame part is the invariant space of $E[p](-1)$. Both vanish, since $Q=1\bmod p$ and $F-1$ is invertible. Wild inertia has no positive-degree cohomology on this $p$-torsion unramified module. This proves (5). The long exact sequence for
$$
                  0\longrightarrow\mu_p\longrightarrow J[p]
                       \longrightarrow E[p]\longrightarrow0
$$
now proves (6). The kernel of reduction in the integral points of the smooth semiabelian model is uniquely $p$-divisible, since $p\ne Q$: its formal multiplication-by-$p$ has invertible linear term, and Hensel lifting gives the unique inverse. Reduction therefore identifies the integral point groups modulo $p$. Functoriality of Kummer applied to $[N]\bar v=Z_Q$ in this reduced group gives the stated scalar $N^{-1}$. The assertion may equivalently be read in the integral unramified Kummer subgroup: the torus scalar is a unit and its residue is exactly (4).

This holds at every auxiliary prime satisfying (4), not only at the Frobenius $-1$ primes chosen in R112. Consequently an ordinary $E[p]$-valued localization at such a prime cannot by itself be the missing Brandt comparison. The mixed extension, or a secondary construction retaining its torus class, must enter.

## 3. A weaker central-response hypothesis suffices

Here is a comparison weaker than the numerical all-$Q$ Miller identity. Fix $p$, enlarge the fixed old field as in R114 and adjoin $\mu_p$. Let $M_p$ be the finite extension generated by $J[p]$ and the full division fibre $[p]^{-1}v$, and retain the notation $L_p=k(E[p])$ from the R112 construction. Apply R112 first over the fixed old field, before adjoining $\mu_p$. The field generated by $E[p]$ already contains $\mu_p$ by the Weil pairing, so adjoining $\mu_p$ does not change $L_p$. Thus the joint Kummer translations of $P,R$ over $L_p$ are full, without applying the fixed-field Cartan argument to a base varying with $p$. Their commutators contain a central subgroup $Z_p\simeq\mu_p$ that fixes $J[p]$ and translates the division fibre.

One may enlarge $M_p$ by any finite extension abelian over $L_p$. Commutators of lifts of independent row and column translations still act trivially on that abelian extension and still cover the whole central $\mu_p$. Let $\mathfrak q$ range over degree-one primes of $k$ whose Frobenius acts by $-1$ on $E[p]$. The fixed field forces the original plus ray and may force $\xi_Q=1$. Use the residue of the chosen $\zeta_p$ to identify the $p$-power residue of the original active Brandt product with a scalar $b(\mathfrak q)\in\mathbf F_p$.

A sufficient hypothesis is that on this family $b(\mathfrak q)$ factors through Frobenius in the finite extension just described, and that along each central fibre it satisfies
$$
 b(z\gamma)=u_p\,\kappa(Z;z\gamma)+A_p(\bar\gamma),
 \qquad u_p\in\mathbf F_p^\times ,
 \tag{7}
$$
where $\bar\gamma$ denotes the image modulo that central subgroup together with the allowed abelian data. The function $A_p$ may be arbitrary. The symbol $\kappa(Z;\gamma)$ is the scalar residue of the actual $Z_Q$ on this Frobenius class.

To prove sufficiency, fix any lift $\gamma$ of $-1$. The elliptic division fibre has a unique fixed projection, and the central translations vary the action on its torus fibre through every element of $\mu_p$. Multiplication by $N\equiv4\bmod p$ is invertible, so $\kappa(Z;z\gamma)$ likewise takes all values of $\mathbf F_p$. The other term in (7) remains fixed. Thus $b$ is nonzero on at least one such conjugacy class. Chebotarev and the degree-one argument of R112 give a positive-density family of auxiliary primes with nonzero original Brandt first moment. The complete usual Fitting comparison of R108 then gives
$$
                         \Sha(E_{137}/\mathbf Q)[p^\infty]=0 .
 \tag{8}
$$
If (7) is proved for infinitely many study primes, the first target follows. If it is proved for every sufficiently large study prime, (8) holds for all of those primes. The finite exceptional primary groups still require a separate argument for finiteness of the entire $\Sha$.

In particular a fixed algebraic unit correction in the proposed Miller identity would not obstruct this argument: after adjoining its $p$-th roots its Kummer character is abelian over $L_p$, so it is constant along the chosen commutator variation. This does not prove that the original angular product has the Frobenius dependence or the nonzero central response required in (7). Establishing that property, or the stronger fixed Miller identity, remains the substantive missing comparison.

References within this session: [R112](R112-auxiliary-primes-detecting-the-fixed-generalized-jacobian-point.md), [R113](R113-a-fixed-quartic-character-table-for-the-generalized-jacobian.md), [R114](R114-a-fixed-marked-hecke-correspondence-for-the-original-miller-value.md), and the original full usual bound in [R108](R108-one-value-brandt-pair-for-the-original-137-resolvent.md).
