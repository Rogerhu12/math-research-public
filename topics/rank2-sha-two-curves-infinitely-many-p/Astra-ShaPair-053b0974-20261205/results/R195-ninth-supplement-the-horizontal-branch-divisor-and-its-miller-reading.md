# The horizontal branch divisor of the sum of the two modular parametrizations

Let $X=X_0(M)$, $M=32\cdot137^2$, and let $\varphi:X\to E$ be the fixed rational modular parametrization onto $E:y^2=x^3-137x$, normalized at infinity. Put $d=\deg\varphi$, choose an invariant differential $\omega$ of $E$, and let $f$ be the rational normalized weight-two newform so that $\eta_0=\varphi^*\omega$ has Fourier differential $c_\varphi f(q)\,dq/q$ for $c_\varphi\in\mathbf Q^\times$. We omit the fixed primes of bad reduction and denominators and take $\ell$ sufficiently large compared with the fixed data, including $d$. At the allowed inert auxiliary primes let $F$ be the $\ell$-power Frobenius endomorphism on $E_{\mathbf F_\ell}$, $F^2=[-\ell]$, $n=\ell+1$, and $k=\mathbf F_{\ell^2}$. The original split study prime $p>3$, $p\parallel n$, the $+1$ Frobenius generator $e_+$, $e_-=ie_+$ and $u_s=([n/p]\varphi(s))_+$ have the conventions of the preceding square-sum result.

Use $\pi_1,\pi_2:X_0(M\ell)\to X$ for the source and target maps of the cyclic $\ell$-isogeny. Define in characteristic zero
$$
 H=\varphi\pi_1+\varphi\pi_2,\quad
 D_0=\varphi_*\operatorname{div}(\eta_0),\quad
 B_\ell=H_*\operatorname{div}\big(H^*\omega\big).
$$
The last expression is the complete branch-value zero-cycle of $H$, with its ramification multiplicities. Its defining differential is exactly $\pi_1^*\eta_0+\pi_2^*\eta_0$, with Fourier expression $c_\varphi(f(q)+\ell f(q^\ell))dq/q$ at infinity. Write $\Sigma_\ell$ for the full supersingular set on $X$ and $P_s=\varphi(s)$. The identity is one of actual zero-cycles on the special fibre:
$$
 \boxed{\ \operatorname{sp}_\ell B_\ell-2(1+F)_*\operatorname{sp}_\ell D_0
                     =2\sum_{s\in\Sigma_\ell}[(1+F)P_s].\ }            \tag{1}
$$
In particular the difference on the left is effective and is supported on $E(\mathbf F_\ell)$. It retains every node, including those defined over $k$ only.

Indeed the Deligne–Rapoport special fibre has the two degeneracy maps $(1,F_X)$ on one normalized component and $(F_X,1)$ on the other, glued at $s$ and $F_Xs$ respectively. Here $F_X$ is the Frobenius on $X$ and commutes with the rational $\varphi$. The fine-level description descends without elliptic branch multipliers in the present $\Gamma_0(M)$ model: the cyclic 32 subgroup excludes noncentral elliptic stabilizers. See [Ribet, *On modular representations of $\operatorname{Gal}(\overline{\mathbf Q}/\mathbf Q)$ arising from modular forms*, §3](https://math.berkeley.edu/~ribet/Articles/invent_100.pdf) and Deligne–Rapoport, Chap. VI, Th. 6.9. The fixed $\varphi$ and the degeneracy maps extend to the proper semistable model. The restriction of $H$ to each branch is $(1+F)\varphi$, a finite separable morphism of degree $dn$, since $1+F$ has degree $1+\ell$ and differential 1. In particular $H$ is proper and quasi-finite on all fibres, hence finite. Its pullback of the invariant differential is a section of the relative dualizing line, regular at each node by the differential map into that line. On each smooth branch its restriction as an ordinary differential is $\bar\eta_0$, since Frobenius pulls an ordinary differential to zero. This section has no vertical components. Its Cartier zero scheme is finite and flat over the trait: the restriction to the reduced nodal special fibre is regular on every associated component, so the local quotient by the section is torsion-free over the trait, and the proper zero scheme has finite fibres.

On either normalized branch the dualizing line is the canonical line twisted by the nodes. At the node with coordinates $xy=\ell$, use $dx/x=-dy/y$. On the special fibre the section has coefficients $x a(x)$ and $-y b(y)$; $a,b$ are the two local coefficients of $\bar\eta_0$ at $s,F_Xs$. In $\bar k[[x,y]]/(xy)$ a nonzerodivisor with branch orders $r,t\ge1$ has quotient length $r+t$ (use the normalization sequence, whose two length-one correction terms cancel). This length is $\operatorname{ord}_s\bar\eta_0+\operatorname{ord}_{F_Xs}\bar\eta_0+2$. Smooth cusp zeros are already included in $\operatorname{div}\eta_0$. Proper pushforward commutes with specialization of these finite flat cycles. Finally $F^2P_s=P_s$ because $s$ admits its scalar Frobenius-squared model over $k$. Both branch labels therefore give $(1+F)P_s$. This proves (1). If one fixes a normal field containing all marks of $D_0$, a Frobenius $\sigma$ there gives an explicit characteristic-zero lift of the correction: sum $m_P[P+\sigma P]$ over $\sum m_P[P]=D_0$.

## A function-field norm and its leading unit

Define
$$
 r=\frac{\pi_1^*\eta_0}{\pi_2^*\eta_0},\qquad
 G_\ell=\operatorname{Nm}_{H}(1+r)\in\mathbf Q(E)^\times.
$$
In characteristic zero,
$$
 \operatorname{div}G_\ell=B_\ell-
 H_*\pi_2^*\operatorname{div}(\eta_0)-H_*\operatorname{Ram}(\pi_2).
                                                                        \tag{2}
$$
It is the identity for the actual ratio of two differentials, followed by the divisor formula for the norm. Write $C_0=\varphi_*(\sum_{c\ {\rm cusp}}[c])$. The specialization of the middle cycle on the right is $n(1+F)_*\operatorname{sp}D_0$: above an old mark $x$, the two component contributions at $E$ are $[\varphi(x)+F\varphi(x)]$ and $\ell[\varphi(x)+F^{-1}\varphi(x)]$, in some order of the two multiplicities. Summing over all old marks gives the same cycle for either expression, because $\operatorname{div}\bar\eta_0$ is Frobenius-stable and addition is symmetric. This fibre-cycle calculation also holds when $x$ is supersingular: in a finite flat pullback the two component multiplicities add at the common node. In characteristic zero $\pi_2$ ramifies only at cusps. Above each geometric old cusp the two cusp widths relative to it are $1,\ell$, as the primitive old parabolic modulo $\ell$ acts by translation on $\mathbf P^1(\mathbf F_\ell)$ with these two orbit sizes. The width-$\ell$ cusps lie on the branch on which $\pi_2$ reduces to Frobenius, with one above each old geometric cusp. Thus the last cycle in (2) specializes to $(\ell-1)(1+F)_*\overline C_0$. Equations (1) and (2) retain the complete cusp correction.

The normalized reduction of the norm itself is
$$
 \boxed{\quad
 \overline{\ell^{dn}G_\ell}
   =\operatorname{Nm}_{(1+F)\varphi}
       \left(\frac{\mathrm{Ha}_\ell^{\,2}}{\bar f^{\,\ell-1}}\right)
                  \quad\text{in }\mathbf F_\ell(E)^\times .
                  \quad}                                               \tag{3}
$$
Here the Hasse invariant has Tate expansion 1, and $\bar f$ as a form has Fourier expansion starting with $q$. To prove (3), compute on the branch with $\pi_1=1$ at its Tate cusp. The ratio there has expansion $f(q)/(\ell f(q^\ell))$, so $1+r$ has vertical order $-1$, and $\ell(1+r)$ has leading reduction $f(q)/f(q^\ell)=\bar f(q)^{1-\ell}$. The meromorphic function $\mathrm{Ha}_\ell^2/\bar f^{\ell-1}$ of weight zero has exactly that expansion; equality in the function field follows from the Laurent expansion at the cusp. Interchanging the branches by $w_\ell$ inverts $r$; on the other branch $1+r$ reduces to 1. Over the generic point of the special target $E$ the two branch valuations have ramification indices 1 and residue degrees $dn$. On henselizing at this point the norm is the product of the two norms; removing $\ell^{-1}$ in the first factor contributes exactly $\ell^{dn}$, and the residual norm of a unit is its function-field norm (separable here). This proves the displayed scalar normalization. For the normalized modular discriminant $\Delta$ it follows identically that
$$
 \left(\mathrm{Ha}_\ell^2/\bar f^{\ell-1}\right)^6
   =\left(\mathrm{Ha}_\ell^{12}/\bar\Delta^{\ell-1}\right)
      \left(\bar\Delta/\bar f^6\right)^{\ell-1}.
$$
The second factor comes from a single fixed weight-zero function. The first factor is precisely the function on the first Frobenius component of the Flach construction.

## Finite Miller evaluation of the horizontal divisor

Fix $b=e_-\in E[p](k)$, $\zeta=e_p(b,e_+)$, and a Miller function $f_{p,b}$ over $k$ with divisor $p[b]-p[O]$. Choose $R\in E(k)$ such that
$m_R(Z)=f_{p,b}(Z+R)/f_{p,b}(R)$ is defined and nonzero at all geometric points occurring in (1). This is possible for large $\ell$: the forbidden set has size $O_M(\ell)$ by the degrees of the two components and their nodes, and $\#E(k)=n^2$. For a Frobenius-stable effective cycle $D=\sum m_Z[Z]$, set
$$
 {\cal N}_{D}(W)=\prod_Z
 \left(W-m_R(Z)^{(\ell^2-1)/p}\right)^{m_Z}\in k[W] .
$$
This is also the norm of $W-m_R^{(\ell^2-1)/p}$ on the divisor with its geometric multiplicities. The ratio
$$
 {\cal P}(W)=
 \frac{{\cal N}_{\operatorname{sp}B_\ell}(W)}
 {{\cal N}_{(1+F)_*\operatorname{sp}D_0}(W)^2}
$$
is a polynomial by (1), even if some individual old correction points are not $k$-rational. Its roots lie in $\mu_p(k)$. In fact for $Z=(1+F)P_s\in E(\mathbf F_\ell)$ its root is the reduced Tate pairing of $b$ and $Z$, computed with the degree-zero divisor $[Z+R]-[R]$. Under the Kummer/Weil description this is $e_p(b,F^2\tilde Z-\tilde Z)$ or its inverse according to the pairing order, with $[p]\tilde Z=Z$. As $F^2=[-\ell]$ and $[n/p]Z=2u_s e_+$, the root is $\zeta^{\pm2u_s}$ with the same sign convention for every node. Thus the integer multiplicities in a single horizontal-divisor evaluation read
$$
 \boxed{\quad
 \sum_{j=0}^{p-1}j^2\operatorname{ord}_{W=\zeta^j}{\cal P}(W)
       \equiv 8\sum_{s\in\Sigma_\ell}u_s^2 \pmod p .\quad}             \tag{4}
$$
This calculation only uses the group structure on actual rational points after subtracting the full old cycle. Neither degree nor Abel–Jacobi class determines the left side. The criterion previously proved for $b_\ell$ applies to (4); an arithmetic nonvanishing estimate for these branch values as $\ell,p$ vary is still required to deduce nonvanishing.


## Registered inputs and review

The actual square-sum convention and its adjoint criterion are the [fifth R195 supplement](R195-fifth-supplement-the-supersingular-square-sum-for-the-quartic-flach-class.md); the exact two-component model and the two degeneracy maps are the [eighth supplement](R195-eighth-supplement-the-two-division-coordinates-on-the-semistable-hecke-correspondence.md), published in commit `64c06cef6d63b5f82e2ac1a59546eef0c8d2ea67`. The source model is Deligne–Rapoport, Chap. VI, Theorem 6.9 and its proof ([primary text](https://www.math.uni-bonn.de/people/rapoport/myalggeom/preprints/Lesschemas.pdf)); root previously read that complete theorem and proof. The local differential length, the norm normalization and the Miller evaluation used here are proved above, rather than inferred from cycle degree or an Abel–Jacobi class. Author canonical blob `47c7b20059e7bcf7fe8cfc78c4113a13c4ec3dd1` was independently read in full by root and global review. This is a new exact reading of the actual auxiliary adjoint coordinate; neither the required horizontal nonvanishing nor its identification with the original usual Kummer mother has been proved.

## A fixed Miller coordinate on the norm-one torus

Fix the nonzero anti-Frobenius direction $b=e_-$ and a characteristic-zero lift in $E[p]$ over $L=\mathbf Q(E[p])$. Work at good primes and a Frobenius class sending $b$ to $-b$. Define the fixed functions
$$
 m(Z)=\frac{f_{p,b}(Z+2b)}{f_{p,b}(2b)},\qquad
 g_b(Z)=\frac{m(-Z)}{m(Z)}.
$$
Their divisors are
$$
 \operatorname{div}m=p[-b]-p[-2b],\qquad
 \operatorname{div}g_b=p([b]+[-2b]-[2b]-[-b]).
$$
All four marked points are distinct for $p>3$. Thus $g_b:E\longrightarrow\mathbf P^1$ is a fixed degree-$2p$ morphism, and $m(O)=1$. At good primes away from $p$ the marked sections remain disjoint. A possible vertical scalar in the rational function is removed by its value at $O$, so the reductions have exactly these divisors; the zero and pole sections are disjoint, and the maps extend to the smooth model.

Let $c$ denote coefficient Frobenius. The two functions $c(m)$ and $m\circ[-1]$ have the same divisor and the same value $1$ at $O$. Their quotient is therefore the constant $1$:
$$
                         c(m)=m\circ[-1].
$$
Every actual $Z_s=(1+F)P_s$ belongs to $E(\mathbf F_\ell)$ and is distinct from the four nonzero anti-rational marks. Consequently all the following values are defined and nonzero:
$$
 g_b(Z_s)=m(Z_s)^{\ell-1},\qquad
 g_b(Z_s)^\ell=g_b(Z_s)^{-1}.
$$
For $h=(\ell+1)/p$ this gives the actual reduced Tate reading
$$
              g_b(Z_s)^h=m(Z_s)^{(\ell^2-1)/p}
                         =\zeta^{\pm2u_s}.
$$
The sign is the same global pairing convention as before.

Old correction points must be handled before evaluating at this fixed shift. One may first form the effective cycle
$$
 D_{\mathrm{red}}=\operatorname{sp}B_\ell-
                  2(1+F)_*\operatorname{sp}D_0
                =2\sum_s[Z_s],
$$
and then apply $g_b$. Alternatively, on a normal characteristic-zero field containing all marks of $D_0$, choose the actual Frobenius $\sigma$ and put
$$
 D_{0,\sigma}=\sum_Pm_P[P+\sigma P],
 \qquad D_0=\sum_Pm_P[P].
$$
Push the signed cycle $B_\ell-2D_{0,\sigma}$ through the proper morphism $g_b:E\to\mathbf P^1$. Its specialization is exactly $2\sum_s[g_b(Z_s)]$, supported on $\mu_{\ell+1}$. Possible zeros or poles of individual old marks are legitimate points $0,\infty$ of $\mathbf P^1$ and cancel in the signed cycle. The two separate effective-cycle norms from the earlier formula need not individually admit the fixed shift $2b$.

After applying the proper power map $[h]:w\mapsto w^h$, the resulting cycle is supported on $\mu_p$ and satisfies
$$
 \sum_{j=0}^{p-1}j^2\,\operatorname{mult}_{\zeta^j}
       [h]_*g_{b,*}D_{\mathrm{red}}
       \equiv8\sum_su_s^2\pmod p.
$$
On the R57 large-factor packet, $h\ll X^{.333}$. This is a fixed-$p$ multiplicative coordinate with a short cofactor exponent. The input branch divisor still varies with $\ell$. In particular it does not yet give a fixed Galois representation or a nonvanishing estimate.

There is also a simple limitation on a single scalar evaluation of the previous norm function. At a rational point $T\in E(\mathbf F_\ell)$ where the normalized $\ell^{d(\ell+1)}G_\ell$ is defined and nonzero, its value lies in $\mathbf F_\ell^\times$. Since $p\mid\ell+1$ and $p>2$, this group has order prime to $p$, and that scalar is a $p$th power. Such an evaluation alone cannot replace the actual branch-cycle reading.

Root and global review independently checked the complete fixed-shift argument, including specialization of the signed cycle before any finite Miller evaluation. No original-mother identification is added.
