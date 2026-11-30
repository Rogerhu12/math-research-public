# Two absolute cycles and the old elliptic torsion coordinate

**会话核验：2026-11-30。** 承接[原全矩阵与指定路径](R1082-absolute-weil-pairing-of-the-original-marked-cusp-paths.md)。根核四尖点的逐对边界抵消、两middle箭的原推前、固定E₂中央值、完整M/Q包含—商的次数，以及原主极化Weil函子性。T_p由全部原路径与投影定义，未被替换为任意非零实p阶点。

Maintain (47)–(48), including the original good projector $e=\mathcal P(J+J^{-1})$ on the output rectangle. On the study ray $\epsilon=\chi_{-8}$ satisfies $\epsilon(p)=1$. The same marked value can be tested by an absolute four-path cycle of the opposite Betti sign. Moreover the weighted output itself belongs to an explicit elliptic subgroup of the proper Jacobian.

Define
$$
 w_-=\sum_{a=1,3,5,7}\epsilon(a)\{a/8,\infty\}.
$$
This is absolute already on $X_0(32p^3)$. All four end contributions at $\infty$ sum to zero. The two initial cusps of numerators 1 and 5 represent the same cusp since $\gcd(8,32p^3/8)=4$. The same holds for 3 and 7. In each pair the two weights cancel. The same computation applies at level 32. Complex conjugation acts by minus one since $\epsilon$ is odd. The two middle arrows $z\mapsto p^iz$, $i=1,2$, each push the complete cycle to $w_-^{(32)}$ at level 32: translation by an integer fixes the projected path there, and changing $a$ to $p^ia\bmod8$ contributes $\epsilon(p)^i=1$.

Write $E=E_1$ here, and let $\phi:X_0(32)\to E$ be the fixed modular map, allowing a fixed rational isogeny if necessary. The cycle $\phi_*w_-^{(32)}$ is a nonzero integral anti-invariant loop. Its period against $\omega_E$ is a fixed nonzero multiple of $\tau(\epsilon)L(E\otimes\epsilon,1)$, by Fourier expansion of the four genuine additive translates. Here $E\otimes\epsilon$ is $y^2=x^3-4x$ up to rational isomorphism and its central value is nonzero as in the fixed $E_2$ rank-zero input. Thus $\phi_*w_-^{(32)}=s\gamma_-$ for a fixed nonzero integer $s$, where $\gamma_-$ generates the anti-invariant integral homology of $E$. In particular it is primitive at every sufficiently large study prime after multiplication by a residue unit.

In $A[p]$ let $D_-=p^{-1}w_-$, using period coordinates for an absolute integral cycle. This construction can use differences of paths starting at different cusps by lifting their closed total; it requires no rational choice of a cusp division. The two signs of $w_-$ give the same generator argument as in (48), now directly on the positive Betti cohomology line of the reversal-positive quotient $Q$. Its pairing with the old bottom is the evaluation of twice the fixed anti-invariant loop against the matching old cohomology sign under duality. In particular, applied to its Poincaré dual one obtains $N^{p-4}$ times a generator of the required line in $M/p$ by the same $N^2:Q/p\to M/p$ factorization and $j=N\cdot\text{unit}$. Equivalently,
$$
 B_{p-4}\ne0\quad\Longleftrightarrow\quad
 e_p^A(D_\chi,eVD_-)\ne1 .                                      \tag{49}
$$

To locate the output, first put $e_{\mathrm{rev}}=(1+W_{p^3})/2$. The Poincaré perfect pairing on the two opposite Betti lines of $M/p$ and $Q/p$ has the form $\int vw$ up to an $R$-unit, where $\int$ is extraction of the $N^{p-2}$ coefficient in $\mathbf F_p[N]/N^{p-1}$. The vanishing of $B_{p-2}, B_{p-3}$ is therefore exactly the assertion that the localized, reversal-positive $w_\chi$ in $Q/p$ lies in $N^2Q/p$. In that quotient write it $N^2a$. The genuine map $N^2:Q/p\to M/p$ followed by $j$ is multiplication by $N^2$. Thus, on a cyclic Betti line, that map is $N$ times a unit, with indeterminacy only in $N^{p-2}$ which has no effect on its product with $N$. Applying the remaining $N^{p-5}$ proves
$$
       e_{\rm rev}eV D_\chi\in N^{p-2}M/p .
$$
The unused reversal component already vanishes: $W_nw_\chi=-w_\chi$ and $W_{32}=-1$ on the full image of $eV$, as in (46). By (25) this bottom is the actual elliptic inclusion on $p$-torsion
$$
 \iota_p=(\delta_1^*+\delta_2^*)\phi^*:
 E[p]\lhook\joinrel\longrightarrow A[p].
$$
A fixed isogeny in the tame level has unit degree at large $p$. Consequently there exists a unique real torsion point $T_p\in E(\mathbf R)[p]$ satisfying
$$
                 \iota_p(T_p)=eV D_\chi .                       \tag{50}
$$
Both $V$ and the good projector are self-adjoint on their relevant subspace. More precisely, in commuting $e$ across $V$ one can use the self-adjoint polynomial in $T_\ell$ from (44), equal on the image to the indicated polynomial in $J+J^{-1}$. None of the assertions uses the inverse of an old Gram matrix. By functoriality of the full principal Weil pairing,
$$
 e_p^A(eV D_\chi,D_-)
      =e_p^E\bigl(T_p,\,2s\,\gamma_-/p\bigr) .
$$
Therefore (49) holds precisely when $T_p\ne0$. The opposite entry is a fixed nonzero integral cycle of the fixed CM elliptic curve divided by $p$. The point $T_p$ is defined by the complete projected marked winding; its scalar in $E(\mathbf R)[p]$ has not been identified with a fixed integer. An arbitrary nonzero point in the same elliptic line supplies no such identification.
