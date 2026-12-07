# An absolute Bianchi homology cycle for the full Gaussian second coefficient

Let $K=\mathbf Q(i)$, $C:y^2=x^3-x$, $A=C_5$ and $E=C_{34}$. Use the actual two elliptic units and their CM twisting vectors in the [Gaussian transfer](2026-12-07-the-full-gaussian-second-coefficient-as-a-transferred-symbol-on-one-weil-fibre.md). We construct an absolute cycle on the **open** Bianchi space at every integral precision, including all the connecting arrows. Its smoothed Eisenstein image followed by the original symbol and transfer is $3/4$ times the original second cup coefficient with both units smoothed at $7$.

## Level and rotation

Write $h\le n<m$, $N=p^m$, $l=340N$, $M=K(l)$, $H=H_A\times H_E$, $G_N=(\mathcal O/N)^\times$. Take $p$ good inert prime to $2\cdot7\cdot11\cdot340|H|$. All of $C[l]$ is rational over $M$: the CM character selects the generator primary at $(1+i)^3$, which divides $l$. The two quadratic characters $\eta_A,\eta_E$ of the primary old groups are nontrivial at $5$ and $17$ respectively, as the residual split norm is onto.

Put $c=7$, $d=c^2$ and $\theta=\theta_c$ with divisor $d[O]-C[c]$. It is even by its trace normalization. The original smoothings $(7,11)$ are recovered by multiplying the $(7,7)$ cup by $132/56$, since [Kato, (15.4.4)](https://www.numdam.org/item/AST_2004__295__117_0.pdf) gives the constant anticyclotomic smoothing factors $r^2+r$ at $7,11$ with the original twists. This equality holds in the entire group ring.

Use column coordinates for the point action, transposing the matrices of [Lecouturier–Sharifi–Shih–Wang, §§3.2–3.4, 5.1](https://www.math.ucla.edu/~sharifi/publ/imagquad.pdf). Their unsheared Gersten chain is
$$
                  \vartheta=\theta\boxtimes C[c]+d[O]\boxtimes\theta.
$$
For $g\in\mathrm{SL}_2(\mathcal O)$ take the unique trace-fixed lift $\Theta(g)$ of $(g^*-1)\vartheta$ to the function-field $K_2$, by their Prop. 3.2.3 after inverting $30$. This is (3.4) before moving the support away from the reference point. The two arrows $W\to gW\to bgW$ have evaluation $\Theta(g)(W)+\Theta(b)(gW)$. For $J(P,Q)=(-Q,P)$ one has
$$
                     \Theta(J)=\{\theta(P),\theta(Q)\}.                \tag{1}
$$
Indeed $(J^*-1)\vartheta=\theta\boxtimes\operatorname{div}\theta-\operatorname{div}\theta\boxtimes\theta$, the residue of the displayed symbol under the convention $f^{v(g)}/g^{v(f)}$ with the usual sign. The external product of the units is trace-fixed since its pushforward under $[a]\times[a]$ is the external product of their pushforwards, each equal to $\theta$ for $a$ prime to $c$.

## The actual lower shear

Use the old marks $T_j$ including $p^{-m}$ and conjugation on the first leg as in the transfer note. Put $e_j=\sum_{a\in H_j}\eta_j(a)t_{aT_j}^*$ and set
$$
            D_j=e_j[O],\qquad D'_j=e_j C[c],\qquad U_j=e_j\theta.
$$
Functions are written additively when tensoring their multiplicative groups. The degree-zero divisor $D_j$ is supported on points of order dividing $340$. Thus $340D_j$ is principal by the Picard description on an elliptic curve and has a generating function over $M$ by rational Riemann–Roch. Invert $340$ and choose $\operatorname{div}F_j=D_j$. Set $G_j=[-c]^*F_j$. As $-c$ belongs to both primary groups with $\eta_j(-c)=1$, its full inverse image of each corresponding old point is its translate of $C[c]$. Hence
$$
            \operatorname{div}G_j=D'_j,\qquad U_j=dF_j-G_j+\text{constant}.  \tag{2}
$$

For $b\in340c\mathcal O$ put $L_b(P,Q)=(P,Q+bP)$. In the étale symbol modulo $p^h$ the two old projections yield
$$
 (e_Ae_E\Theta(L_b))(P,Q)=\{U_A(P),\,G_E(Q+bP)/G_E(Q)\}.             \tag{3}
$$
Apply $e_E$ first. The horizontal graphs in $(L_b^*-1)e_E\vartheta$ are the signed graphs of $D'_E$ with coefficient $\theta(P)$. The vertical term over $P=O$ is fixed. This is precisely the residue of $\{\theta(P),G_E(Q+bP)/G_E(Q)\}$. Possible additional vertical residues over $P\in C[c]$ are one since $bP=O$. The computation is at the generic point of each divisor, combining coincident graphs.

The étale difference can be any unramified class on the abelian surface. Trivialize a twist using $\mu_{p^h}\subset M$. Brauer purity on the smooth surface and the Kummer sequence lift the class to $H^2_{\rm et}(C_M^2,\mu_{p^h}^{\otimes2})$. The pullback by $[340]$ is an automorphism there: on geometric degree $i$ it is multiplication by $340^i$, hence is invertible on the Hochschild–Serre spectral sequence and all successive quotients of its finite filtration. Invertibility on the total group follows without splitting that filtration. For each old translation $T$, $[340]\circ t_T=[340]$ gives $t_T^*=1$ on the entire group. Consequently $e_A$ kills the difference since its weights sum to zero. Applying $e_A$ to the symbol commutes with $L_b$ because $b$ kills the old marks. This proves (3), also with swapped roles and the transported old markers.

## A closed chain on actual torsion vectors

Use $Y_A=[\bar f_A^{-1}]Y_m$, $Y_E=[f_E^{-1}]Y_m$ from the transfer note. For $\tau\in G_N$, $a\in H_A$, $b_0\in H_E$, and $u,v\in\mu_4$ put
$$
               P_u=aT_A+[u]Y_A,\qquad Q_v=b_0T_E+[v\tau]Y_E .
$$
These are primitive $l$-vectors in pairs: both $p$ coordinates are units and the combined old annihilator is $340$. Identify $C[l]$ with $\mathcal O/l$ using a generator. The action groupoid of $\mathrm{SL}_2(\mathcal O)$ on primitive vectors is transitive: a primitive row over the finite principal ring extends to a determinant-one matrix, and reduction of $\mathrm{SL}_2(\mathcal O)$ is onto by elementary reduction on local factors and CRT.

Use the three arrows
$$
 (P_u,Q_1)\xrightarrow{L_B}(P_u,Q_v)
      \xrightarrow{J}(-Q_v,P_u)\xrightarrow{L_{B'}}(-Q_v,P_1).          \tag{4}
$$
Choose $B,B'\equiv0\bmod340c$. At $N$ one divides the required increment by the unchanged first coordinate, so CRT gives both matrices independently of $a,b_0$. The last arrow uses actual old marks $-b_0T_E,aT_A$. Give (4) coefficient $u/v\in\mathcal O/p^h$. Its initial vertex is independent of $v$ and its final one independent of $u$. Summing gives boundary zero on the actual torsion vectors before any cusp quotient.

Sum these cycles over $a,b_0,\tau$ with coefficients $\eta_A(a)\eta_E(b_0)\tau^{-1}\binom{i_n(\tau)}2$, where $i_n$ is the Artin exponent in the original anticyclotomic layer, and denote the result by $Z$. The equivalence of the transitive action groupoid with a stabilizer gives an absolute class in $H_1(\Gamma_1^{\rm SL}(l),\mathcal O/p^h)$ and hence in open Bianchi homology by the map to the determinant-unit stabilizer. Paths chosen from a reference vector to each vertex convert the chain into based loops; these access paths cancel in the sum.

For specialization take the standard vector $(0,V_l)$ and the auxiliary shear $\mu$ of LSSW (3.4), transposed to column convention, with parameter divisible by $c$ and prime to $l$. At $W_*=\mu(0,V_l)$ both coordinates have order $l$. At $W_*$ and all vertices of (4) the first coordinate is nonzero and the second lies outside $C[c]$. For any arrow between these vertices the support in its unsheared Gersten formula is disjoint from its initial point, as in their Lemma 3.4.1; the same applies to arrows from $W_*$. The stabilizer of $W_*$ is $\mu\Gamma_1^{\rm SL}(l)\mu^{-1}$. Conjugating the defining residue and its unique trace-fixed lift identifies this based-loop evaluation with the specialization of $\mu^*\vartheta$ at $(0,V_l)$. This is the smoothed map on the open space in §5.1, here written $\Pi_{c,l}$. Its coefficients on the stabilizer are constant. The universal coefficient theorem permits reduction of the integral map since $H_0$ is torsion-free.

## Evaluation of the complete cycle

Take the étale realization over $M$ of $\Pi_{c,l}(Z)$, tensor with the original product $v_h$ of twisting vectors, corestrict to $K$ and divide by $16|H|$. Denote this functional by $\mathcal T$. In the original two-field Mackey identity the Galois average over $H$ acts on $v_h$ by $\eta_A\eta_E$. For the $16$ average, simultaneous Galois rotation of the two $p$-points by $u$ preserves $v_h$ by norm one, and reindexing the relative rotation by $v/u$ contributes $u/v$ while preserving the binomial factor. The middle arrow alone therefore gives precisely $[t^2]\mathcal C^{7,7}$, with the two separate original CRT frames. The same exterior normalization applies to all three arrows.

For the first shear the initial baseline in (3) disappears upon summing in $v$. For the last shear the fixed argument is $-Q_v$ with its old generator negated as well. Evenness of $\theta$ recovers the given $U_E$ value. The baseline $P_1$ vanishes on summing in $u$. Reversing the symbol order cancels the minus sign of the denominator. After both old sums, the three surviving symbols in the common transfer are
$$
                      \{U_A,U_E\}+\{U_A,G_E\}+\{G_A,U_E\}.             \tag{5}
$$
All constants in one leg vanish under that leg's independent unit average. Replacing $F_E$ by $G_E=[-c]^*F_E$ multiplies the transferred pairing by $-c$: dilating the second $p$ coordinate by $s=-c$ reindexes $\tau$ by $s\tau$, and $i_n(s)=0$. For multiplication by $s$ on the first coordinate use simultaneous Galois transfer of the two points, with $v_h$ acted upon by $N(s)^{-1}$. Reindexing the relative rotation multiplies the total by $N(s)/s=\bar s=-c$. Formula (2) therefore makes each extra term in (5) equal to $-c/(d+c)$ times the middle contribution. No division by $|G_N|$ occurs. We obtain
$$
      \boxed{\displaystyle\mathcal T(\Pi_{7,l}(Z))
         =\frac{c-1}{c+1}[t^2]\mathcal C^{7,7}
         =\frac34[t^2]\mathcal C^{7,7}\pmod{p^h}.}                     \tag{6}
$$

The Eisenstein property used here is the one away from $l$ for the open absolute map in LSSW §5.1. The single-power condition on $p$ in their Theorem 5.2.9 concerns a compactification; (6) uses neither that theorem nor a relative Manin-symbol evaluation principle. Nonvanishing of this specified specialized and transferred value at infinitely many $p$ is still to be proved.

## Rational modular curves carrying the actual cycles

The entire comparison also works with the two signs $u,v\in\{1,-1\}$ in place of the fourth roots of unity. Their independent averages suffice: $\sum u=\sum v^{-1}=0$, the original $p$-variable weights still transform by $u/v$, and the old translations used in (3) remain the primary sums. Divide by $4|H|$ instead of $16|H|$ in this version. Equations (5) and (6) hold with this change on both sides.

There is now one actual closed loop for each fixed $\tau,a,b_0$. Take $r\in\mathcal O$ with $rY_A=\tau Y_E$ modulo $N$ and $r\equiv1\bmod340c$. Take integers $t,t'\equiv1\bmod N$ with $340c\mid t$ and $340c\,N(r)\mid t'$. Then the shears in (4) can be chosen as
$$
             B=r t(v-1)/u,\qquad B'=t'(u-1)/(v r).
$$
These are integral Gaussian multiples of $340c$, even when $r$ is not a unit, since $N(r)/r=\bar r$. At $p$ the first shear adds $(v-1)\tau Y_E$ and the last adds $(1-u)Y_A$. Put $D_r=\operatorname{diag}(1,r)$, $L_z=\begin{pmatrix}1&0\\z&1\end{pmatrix}$ and $U_z=\begin{pmatrix}1&z\\0&1\end{pmatrix}$. The matrix of each path is
$$
       g_{uv}=L_{B'}JL_B=J D_r G_{uv}D_r^{-1},\qquad
        G_{uv}=U_{-t'(u-1)/v} L_{t(v-1)/u}\in\mathrm{SL}_2(\mathbf Z).
$$
Start at $(P_1,Q_1)$, follow $g_{++}$, the reverse of $g_{-+}$, then $g_{--}$ and the reverse of $g_{+-}$. This closed path has exactly the weighted sum of the four arrows in groupoid homology. Its holonomy is
$$
    g_{+-}^{-1}g_{--}g_{-+}^{-1}g_{++}
              =D_r\bigl(L_{2t}U_{-2t'}\bigr)^2D_r^{-1}.                \tag{7}
$$
Indeed $G_{++}=1$, $G_{-+}=U_{2t'}$, $G_{--}=U_{-2t'}L_{2t}$ and $G_{+-}=L_{-2t}$. The square fixes the actual based torsion vector at the full level, by (4); its unsquared middle factor acts as minus one on the based $p$-vector. The conjugate of the rational group in (7) preserves a hyperbolic plane. In the preimage of the stabilizer the element $(L_{2t}U_{-2t'})^2$ defines an actual class on a rational modular curve: the subgroup $\mathrm{SL}_2(\mathbf Z)\cap D_r^{-1}\operatorname{Stab}_{\mathrm{SL}_2(\mathcal O)}(P_1,Q_1)D_r$ has finite index, since it contains the principal rational congruence subgroup of level $lN(r)$. Its map to the Bianchi space takes the loop to (7), using the chosen oriented based vector.

For all finitely many $\tau$ at a given depth, one can use the same integers $t=t'$ by CRT, divisible by $340c$ times all the chosen $N(r)$ and congruent to one modulo $N$. Thus (6) is the sum of the images of a single rational matrix at that depth over the indicated congruence covers, embeddings and base vectors. The coefficient and cyclotomic corestriction are unchanged. The matrix and the embeddings depend on the depth. A comparison of these particular Eisenstein values with the cyclotomic modular-symbol map would be a further arithmetic assertion; a rational hyperbolic plane alone does not give it.
