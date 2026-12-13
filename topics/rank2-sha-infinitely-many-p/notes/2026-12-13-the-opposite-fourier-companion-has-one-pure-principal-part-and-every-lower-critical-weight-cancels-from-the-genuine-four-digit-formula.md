# The opposite Fourier companion has one pure principal part and every lower critical weight cancels from the genuine four-digit formula

For the original $E:y^2=x^3+225$, let $G,D=\partial G,B$ have the [differentiated symplectic Fourier normalization](2026-12-13-the-exact-opposite-tame-first-derivative-and-a-two-dimensional-fourier-reciprocity-law-for-the-original-ordinary-source.md), $f=90$ and $A_\Lambda=\mathrm{area}(\mathbf C/\Lambda)/\pi_{\rm real}$. At every old $P\in E[f]$, write $g_P$ for the residue of $G\,dz$, zero at regular points. The entire principal part of $B(P+z)$ in the variables $z,v=\bar z/A_\Lambda$ is
$$
                              -f g_P v/z .                             \tag{1}
$$
In particular its holomorphic residue vanishes even at primitive old poles. For every old-good integral CM endomorphism,
$$
               I_\delta B=\delta\bar\delta^{-1}t(\delta)^{-1}B,
                  \qquad I_\delta F(W)=\sum_{[\delta]X=W}F(X).        \tag{2}
$$

Keep $a_p$, $e=p-1$, $d_{\ell,4}$, $\mathscr L_4$ and $Z^e=a_p$ with $Z\equiv W(T)$ on the $\pi$-étale line at $\lambda^c$ over $\bar\pi$, as in the [bounded four-digit test](2026-12-13-seven-highest-antiholomorphic-levels-at-the-fixed-nonzero-old-poles-read-the-marked-ordinary-moment-to-four-digits-wholly-over-the-old-field.md). Let $\eta$ be the differential unit there in $\partial=\eta(1+s)d/ds$ and $\nu_G$ the formal measure of $G$. Put
$$
 m_G=\int_{\mathbf Z_p^\times}\langle x\rangle\,d\nu_G(x),\qquad
                   \beta=\left[\widetilde{\eta/(fZ)}\right],
$$
where brackets denote the Teichmüller lift from $\mathbf F_p^\times$. Then
$$
             \mathscr L_4\equiv
               -t(\bar\pi)\pi Z^{4e-1}\eta\beta^{-1}m_G
                                      \pmod{\bar\pi^4}.               \tag{3}
$$
Each lower offset $1\le k\le6$ contributes zero modulo $\bar\pi^4$ after summing the four positive weights. The surviving offset zero is exactly the original trivial-tame CM moment. Applying its fourth-power augmentation divisibility in the infinite-primary case therefore cancels the entire surviving row.

## The old finite Fourier residue

Write $u_s=E_1^*(T_s)$ for $s\ne0$ on $\mathcal O_K/f$ and $u_0=0$, the holomorphic constant coefficient at zero. With $G_s^0$ the same constant coefficient at $T_s$ one has $G_s^0=f^{-1}\sum_d t(d)u_{s+d}$. Recall
$$
 B=f^{-1}D+E_1^*(fX)G-H_E,\qquad
 H_E=f^{-1}\sum_d t(d)u_d K_1(fX,T_d,1).
$$
The double pole of $f^{-1}D$ cancels that of the product at every old point, since $E_1^*(fz)$ starts with $1/(fz)$. The only remaining principal coefficients at $T_s$ are $-fg_{T_s}$ at $v/z$ and $G_s^0/f-\operatorname{res}_{T_s}H_E$ at $1/z$, including at imprimitive old points.

Use the finite Fourier transform in $s$ with kernel $e_f(-T_s,T_a)$. By the [original Gauss sign](2026-12-13-the-exact-symplectic-fourier-self-duality-of-the-original-elliptic-function-and-its-unit-at-every-nonzero-additive-frequency.md),
$$
    \sum_d t(d)e_f(T_d,T_a)=-f t(a),
       \qquad \sum_s u_s e_f(-T_s,T_a)=-f u_a .                       \tag{4}
$$
The first extends $t$ by zero at the nonunits. For the second, distribute $E_1^*(z+T_s)$ at nontrivial frequency $-T_a$ to obtain $f K_1(fz,-T_a,1)$. Its constant term is $f E_1^*(-T_a)$ by the Kronecker theta expansion. At frequency zero both sides vanish by oddness. Thus the transform of $G_s^0/f$ is $t(a)u_a$. In contrast, directly from the old kernel,
$$
     \operatorname{res}_{T_s}H_E=f^{-2}
                          \sum_d t(d)u_d e_f(-T_s,T_d).
$$
Orthogonality gives its transform as $t(-a)u_{-a}=t(a)u_a$, also at nonunits. The two holomorphic residues agree at every point, proving (1). The transfer of that single principal coefficient and permutation of the old residues give (2), since the possible constant difference vanishes by oddness.

## The retained principal coefficients are ordinary derivatives

For $0\le k\le6$ make the fixed array $c_{k,P}=g_P u_P^k$, using $u_P^0=1$. Write $c_{k,P}^{(\pi)}=c_{k,[\pi]^{-1}P}$ on old torsion. For an array $c$ put
$$
    \widehat c(a)=\sum_{s\bmod f}c_{T_s}e_f(-T_s,T_a),\qquad
    G_c(X)=\sum_{a\bmod f}\widehat c(a)E_1^*(X+T_a).
$$
All these sources are fixed up to finitely many old permutations, elliptic rational and regular at $O$. Indeed $\sum_a\widehat c(a)=f^2c_O=0$ and $\widehat c(0)=\sum_P c_P=0$. The latter sum vanishes by six-unit symmetry except at $k=1$, where it equals $-G(O)=0$ by the original old trace. All the formal sources are integral for sufficiently large $p$.

Write $q=\ell e$, $j=q-k$. By (1) the principal coefficient of $(E_1^*)^{q-1}B$ at $(a,j)=(1,q-k)$ is $(-1)^j f\binom{q-1}{k}c_{k,P}$. No higher-order pole occurs at any retained level; the origin contributes none by the seven-level bound. For a simple principal part $c_Pv^j/z$, the value at zero of its pure spectral component is $-f^{-j-1}\partial^jG_c(O)$. Its nonzero Fourier coefficients are $(-1)^{j+1}j!\widehat c(w)w^{-j-1}$ by the delta-derivative calculation, while the lattice derivative of $G_c$ is $(-1)^j j! f^{j+1}$ times the same sum without that prefactor. All these high weights converge absolutely. Thus the $\ell$th new-fiber sum satisfies
$$
 S_\ell\equiv \pi\sum_{k=0}^3
    (-\bar\pi)^k f^{-(q-k)}\binom{q-1}{k}
                     \partial^{q-k}G_{c_k^{(\pi)}}(O)
                                        \pmod{\bar\pi^4}.             \tag{5}
$$
The integral invariant derivation preserves integral formal expansions, so offsets $4,5,6$ are individually negligible. Equation (4) gives $G_{c_0^{(\pi)}}=-f t(\bar\pi)G$.

## The cancellation on the ordinary disc

For any of these integral sources $H$, its derivative of order $q-k$ equals $\eta^{q-k}\int x^{q-k}\,d\nu_H(x)$. The nonunits do not contribute at the required precision for large $p$. On the units put
$$
             Y=(\eta/f)^e a_p^{-1}\langle x\rangle^e.
$$
Then $Y\in1+p\widehat{\mathcal O}^{\rm nr}$. Indeed $\eta^{p-1}\equiv a_p$: the restricted invariant derivation on the ordinary special fiber has $\partial^p=a_p\partial$, and the multiplicative derivation has $((1+s)d/ds)^p=(1+s)d/ds$ there. This also shows $\widetilde{\eta/(fZ)}\in\mathbf F_p^\times$.

Set $P(Y)=\sum_{\ell=1}^4 d_{\ell,4}Y^\ell$. Its difference from $Y^{1/e}$ at $Y=1$ has order at least four with integral coefficients. Applying the operator $\binom{eY\,d/dY-1}{k}$ therefore preserves the congruence modulo $p^{4-k}$ on this disc for $0\le k\le3$. On the $\ell$th monomial it gives the factor $\binom{\ell e-1}{k}$, whereas on $Y^{1/e}$ it gives $\binom{0}{k}$. For each fixed offset in (5) all other factors in the unit integral are independent of $\ell$ after substitution: they are $a_p^4(\eta x/f)^{-k}$, the fixed source measure and $\pi(-\bar\pi)^k$. Thus the three lower contributions vanish to the full depth. At $k=0$ the surviving branch is $Y^{1/e}=\eta\langle x\rangle/(fZ\beta)$. Substituting $G_{c_0^{(\pi)}}=-ft(\bar\pi)G$ gives (3). This computation returns the original marked moment with a specified unit and leaves the cross-prime bound on its valuation open.
