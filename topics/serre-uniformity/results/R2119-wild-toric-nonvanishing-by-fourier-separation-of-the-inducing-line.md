# Wild toric nonvanishing by Fourier separation of the inducing line

**Theorem (proved).** Keep the notation of [the direction and norm count](R2119-direction-and-norm-counting-for-all-pairs-of-moving-quadratic-ideal-classes.md), with $p>37$, $L=m^2$ and $m\mid r\mid L/p$. Choose a primitive character $\lambda_0$ of $T_L$ (nontrivial on the last principal unit step) and a ring class character $\theta_0$ with restriction $\lambda_0$ to units at $p$ and prime-to-$2p$ conductor $c$. Assume one of the following.

* Two is inert and $\theta_0$ is unramified at two. Use level $2L^2$ and Steinberg type.
* Two is inert and the unit restriction there is nontrivial of conductor two. Use level $4L^2$ and binary sign.
* Two ramifies and $\theta_0$ is unramified there. Use level $4L^2$ and binary sign.

Suppose there is a finite ring class homomorphism $\Xi$ to $T_r/B_0$, with $|B_0|=s$, unramified away from $p$ and equal on $p$-units to the natural projection. For each complex character $\eta$ of $T_r/B_0$ put
$$
      \lambda_\eta=\lambda_0\eta,\qquad
      \theta_\eta=\theta_0\cdot(\eta\circ\Xi),
$$
using natural inflation. If for every $\eta$ and **every** normalized weight-two newform $f$ of trivial nebentype at the indicated exact level with the indicated dyadic type and $p$-type $V_{\lambda_\eta}$ we have $L(f/K,\theta_\eta,1)=0$, then
$$
             1\ll_\varepsilon s(Dc)^\varepsilon h_K\sqrt D
                  \left(\frac1m+\frac{c}{r m^2}\right).             \tag{1}
$$
In particular the opposite strict inequality with sufficiently small right hand side gives a nonzero value at a matched pair. The character family need not fill the whole dual of the ring class group.

## 1. A single column of the toric divisor

Use the Hurwitz order and the embedding from the counting theorem. At $p$ put $G=\mathrm{GL}_2(\mathbf Z/L)$ modulo scalars and $H$ equal to the image of $O^\times(1+m M_2(\mathbf Z_p))$. All $\lambda_\eta$ are primitive since $r\mid L/p$. In the finite induced type $V_\eta=V_{\lambda_\eta}$ denote by $v_\eta$ the unit coordinate at $H$ on which $H$ acts by $\widetilde\lambda_\eta(x+y\sigma)=\lambda_\eta(x)$. The translates of $v_\eta$ at different cosets of $H$ are orthogonal. Write $\pi_\eta$ for the action.

Use maximal order units away from $2p$ and the kernel of the map to $G$ at $p$. At two in the sign cases retain $C=\mathbf F_4^\times$ by taking the kernel of residue on units. In the Steinberg case take all units, so $C=1$. By class number one the class set with trivial central character is
$$
                    \Gamma\backslash(C\times G),\qquad
                    \Gamma=R^\times/\{\pm1\}.
$$
In the sign cases use a nontrivial character $\nu$ of $C$, chosen to agree on quadratic units with $\theta_{0,2}$ in the inert case. In the ramified case all quadratic units have residue one. Use $\nu=1$ in the Steinberg case. Put
$$
            P_{\Gamma,\nu}=\frac1{12}\sum_{u\in\Gamma}
                                        \nu(u_2)\pi_\eta(u_p).
$$
For each $\alpha\in\operatorname{Pic}(\mathcal O_c)$ take the representatives of the counting theorem, so the point for $t_\alpha b$ has coordinates $(s_\alpha,g_\alpha)$ given by the images of $\gamma_\alpha^{-1}$ at two and $p$.

Consider the toric sum on this class set for $tb$, weighted by $\theta_\eta(t)^{-1}$ on the finite idèle classes of $K$ modulo central idèles and stabilizing local units. The stabilizing quadratic units away from $2p$ are precisely those of $\mathcal O_c$ there. At $p$ the quotient on units is $T_L$, and at two it is $C$ in the inert sign case and trivial otherwise. Over each $\alpha$ these unit factors are divided by the image of the same global unit group $\mathcal O_c^\times$. They may be summed over in full and divided by the common multiplicity. Apply the class Fourier map
$$
                [(s',g)]\longmapsto
                      P_{\Gamma,\nu}\nu(s')\pi_\eta(g)
$$
and evaluate the resulting operator on $v_\eta$. The local unit weights cancel the unit action on this vector at both marked primes. Up to a nonzero scalar the result is
$$
        W_\eta=\sum_\alpha\theta_\eta(t_\alpha)^{-1}
                 \nu(s_\alpha)P_{\Gamma,\nu}\pi_\eta(g_\alpha)v_\eta.
                                                                    \tag{2}
$$
This calculation uses a column, so no assumption on the dimensions of other torus eigenspaces is needed.

If $W_\eta\ne0$ the toric divisor has nonzero projection to a cuspidal system of the indicated type. Here are the spectral details. A representation containing the $H$-character of the inducing coordinate contains the compact inducing character with the center acting trivially. By compact Frobenius reciprocity and irreducibility in [the doubled-depth theorem, §4](R2119-the-matched-character-at-twice-the-cartan-depth-and-every-primitive-cusp-digit.md) it is the specified supercuspidal locally at $p$. This excludes one-dimensional automorphic representations. At two maximal units select unramified characters of the division algebra, transferring to unramified twists of Steinberg. The nontrivial residue projection selects the level-zero sign transfer as detailed in [the two residue characters, §1](R2119-the-two-residue-characters-and-ramified-cm-embeddings-on-the-hurwitz-order.md). The other primes are spherical, and the trivial infinite type transfers to weight two. Dualizing the Fourier convention changes neither the $p$-type nor the indicated dyadic type. The finite sum is the toric period up to volume and possible inversion of the character. Jacquet–Langlands and Waldspurger, [*Sur les valeurs de certaines fonctions L automorphes en leur centre de symétrie* (1985)](https://www.numdam.org/item/CM_1985__54_2_173_0/), give a nonzero central value. Inversion does not change this value by conjugation of $K$. Thus the hypothesis implies $W_\eta=0$ for all $\eta$.

## 2. Fourier separation with the maximal ideal classes retained

For each fixed $\alpha$ pair (2) with $\pi_\eta(g_\alpha)v_\eta$, using the coefficient along that unit vector. Divide by the nonzero leading weight $\theta_\eta(t_\alpha)^{-1}\nu(s_\alpha)/12$. A term $(\beta,u)$ contributes only when
$$
                k=g_\alpha^{-1}u_p g_\beta\in H.
$$
The integral lift here is the $p$-component of $\gamma_\alpha u\gamma_\beta^{-1}$, so up to the rational $p$-unit $A_j c$ it is the quaternion $w$ of the counting theorem. Consequently the support condition is $Y_p\in mR_p$ and the angular scalar is $\lambda_\eta(X_p)$. The other factors are $\nu(s_\beta u_2/s_\alpha)$ and $\theta_\eta(t_\alpha/t_\beta)$. In particular the only variable factor is
$$
                     \eta\big([X_p]\,\Xi(t_i/t_j)\big),
$$
since $\Xi$ is unramified on the units in $u_\alpha,u_\beta$ away from $p$. Average the zero scalar identity over all $\eta$. Exactly the directions $[X_p]\bmod r$ in the fibre above $\Xi(t_j/t_i)$ remain. This gives a set $S_{ij}$ of size $s$ independent of the choices over these two maximal classes.

Every term with $w\in K$ has $\alpha=\beta$: the rational element $\gamma_\alpha u\gamma_\beta^{-1}\in K^\times$ takes the right ideal for $\beta$ to that for $\alpha$, hence identifies the two classes of the order by the local stabilizers. For $\alpha=\beta$ it is a unit of $\mathcal O_c$. Its original normalized coefficient is exactly one for **every** $\eta$. Indeed the two factors on this unit are its $p$-character and its dyadic character, the conjugation by $\gamma_\alpha$ at two preserving residue on units. Their product is one by global triviality on $K^\times$ and the conductor-unit conditions elsewhere. The identity term is always among these terms. Thus each $\alpha$ needs at least one surviving term with $Y\ne0$.

There are $\gg_\varepsilon h_K c^{1-\varepsilon}$ such $\alpha$ by the ring class number formula, including the bounded unit index. The direction and norm count, which permits the full unit group instead of its quotient, bounds the required number from above. Dividing the two estimates and rescaling epsilon proves (1).
