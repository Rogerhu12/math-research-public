# R1143. The fixed original elliptic unit generates the complete first-layer Robert eigensubgroup

Session Astra-rank2-Sha-e3e96b8a-20261205.

Keep the curve $E:y^2=x^3+17$, the invariant form $\varpi$, the period lattice $L=\Omega\mathcal O$ for $\mathcal O=\mathbf Z[\omega]$, the conductor generator $f$ and the fixed rational unit $U$ of R1139. Put $\rho=\Omega/f$. The Hecke character is $\psi((b))=b\chi(b)$ for $b$ prime to $f$, with $\chi(\epsilon)=\epsilon^{-1}$ on $\mu _6$. Write $\lambda$ for the R1139 scalar in the original zeta expansion and $M$ for its logarithmic-derivative constant. With $P=(1/6)\sum_{\epsilon\in\mu_6}\epsilon^{-1}[\epsilon]^*$, the two R1139 identities are
$$
g(z)=-\frac{\lambda}{6}\sum_{b\in(\mathcal O/f)^\times}\chi(b)^{-1}E_1^*(z+b\rho),\qquad
P\,d\log U=M g\varpi .
$$
We prove the original projected unit spans the full Robert lattice in the character of the actual connected torsion. All but finitely many good split primes qualify. At every such prime, the original fourth-digit success of R1142 is equivalent to the corresponding full index having length at most three.

## Comparison of global differentials

For an ideal $\mathfrak a$ prime to $6f$ put $\alpha=\psi(\mathfrak a)$, $N=N\mathfrak a=\alpha\bar\alpha$ and $B=\ker\chi\subset(\mathcal O/f)^\times$. The residues $\psi(\mathfrak b)\bmod f$ for ray classes $\mathfrak b$ are exactly $B$. Indeed, the map from generators $b$ sends $b$ to $b\chi(b)$, is unchanged by $\mu_6$, and is the identity on $B$. In particular $\alpha$ permutes $B$. In Coates–Wiles's normalization, put
$$
\theta(z,L)=\Delta(L)e^{-6s_2(L)z^2}\sigma(z,L)^{12},\quad
\Theta(z,\mathfrak a)=\frac{\theta(z,L)^N}{\theta(z,\mathfrak a^{-1}L)},\quad
R_{\mathfrak a}(z)=\prod_{b\in B}\Theta(z+b\rho,\mathfrak a).
$$
The product is independent of lifts since $\Theta$ is elliptic. The identities $\theta(z,\alpha^{-1}L)=\theta(\alpha z,L)$ and $(d/dz)\log\theta(z,L)=12(\zeta_L(z)-s_2(L)z)$ follow from the scaling laws for $\sigma,\Delta,s_2$. In the difference for $D\log\Theta$, the two corrections $\bar z/A$ in $E_1^*(z)=\zeta_L(z)-s_2(L)z-\bar z/A$ cancel exactly since $N=\alpha\bar\alpha$. Thus, for $S_B(z)=\sum_{b\in B}E_1^*(z+b\rho)$,
$$
d\log R_{\mathfrak a}(z)=12\{N S_B(z)-\alpha S_B(\alpha z)\}\,dz .
$$
The periodicity of $E_1^*$ justifies the permutation at this step. Since $E_1^*(\epsilon z)=\epsilon^{-1}E_1^*(z)$, reindexing $b'=\epsilon^{-1}b$ gives
$$
P(S_B(z)\,dz)=\tfrac16\sum_{b'}\chi(b')^{-1}E_1^*(z+b'\rho)\,dz=-g(z)\,dz/\lambda .
$$
For each admissible smoothing $s=(\mathfrak a_j,n_j)$ with $\sum n_j(N_j-1)=0$ and $R_s=\prod R_{\mathfrak a_j}^{n_j}$ it follows that, with $c=-M\lambda/12=\epsilon_0/2$, where the last equality follows from the R1139 residue framing $-\lambda/6=M^{-1}\epsilon_0$,
$$
c\,P\,d\log R_s=P\,d\log W_s,\qquad
W_s=\prod_j\left(\frac{U^{N_j}}{U\circ[\alpha_j]}\right)^{n_j}.
\tag{1}
$$
This is an identity of algebraic differentials after embedding the fixed coefficient field. It supplies the unit multiple in both directions.

## Specialization to the actual connected first layer

Choose an ordinary prime $\pi\mid p$, sufficiently large to make $c$ a local unit, and let $T$ generate $E[\pi]$. Write $F=K(E[\pi])$, $\Delta=\mathrm{Gal}(F/K)\simeq\mathbf F_p^\times$ and $\omega_p$ for the Teichmüller lift of its action on $T$. Put $e_\omega=|\Delta|^{-1}\sum_{\delta\in\Delta}\omega_p(\delta)^{-1}\delta$. Coates–Wiles, §3, define the Robert group $C_0$ by the values $R_s(T)$, with all $\mathfrak a_j$ prime to $6f\pi$. Their (15)–(16), or the following good-reduction argument, give normalized formal units. The divisors of $\Theta(z,\mathfrak a)$ in §3 are supported on $\mathfrak a$-torsion, and its translate at a nonzero primitive $f$-point has support disjoint from the reduction of $O$ for $\mathfrak a$ prime to $f\pi$. Thus $R_s/R_s(O)$ is a unit on the formal residue disk with integral expansion, as are $U$, its pullbacks here, and their inverses. Division by $R_s(O)$ affects only the trivial $\Delta$ character. The CW values are principal units in the stated normalization, and one may equivalently first remove any residue-field Teichmüller factor.

Take formal logarithms of these normalized functions. Their constant coefficients are zero. Equation (1) integrates first in the original formal parameter, over $K_\pi$. All $\epsilon$ occurring in $P$ are $\mathbf Z_p$-units at this split prime, so the scalar actions also make sense on normalized integral formal units by $p$-adic binomial powers. Integrating (1) and then interpreting both sides as formal units avoids evaluating an additive-coordinate exponential at a torsion logarithm. The integral functions and their binomial powers converge at $T$. The action of the $\mu_6$-subgroup in $\Delta$ on every value at $T$ is multiplication by the corresponding endomorphism on its argument. Consequently $e_\omega P=e_\omega$ on these evaluated units, and $[\alpha_j]T$ is the $\Delta$-translate with $\omega_p$-value $\omega_p(\alpha_j\bmod\pi)$. In additive notation for the pro-$p$ group one obtains
$$
 c\,e_\omega R_s(T)=
 \left(\sum_j n_j\{N_j-\omega_p(\alpha_j\bmod\pi)\}\right)e_\omega U(T).
\tag{2}
$$
The equality holds for the units themselves including possible local $p$-power torsion. This argument does not require the nonanomalous hypothesis from Coates–Wiles's local Iwasawa module theorem.

Here is one admissible smoothing, fixed independently of $p$, for which the bracket in (2) is a $p$-unit for all sufficiently large split $p$. Choose distinct positive integers $A,B>1$ congruent to $1$ modulo $6N\mathfrak f$, and take the principal ideals $(A),(B)$ with multiplicities $B^2-1$, $-(A^2-1)$. The smoothing condition is satisfied, and their Hecke generators are $A,B$. Modulo $\pi$ the bracket becomes
$$
(B^2-1)(A^2-A)-(A^2-1)(B^2-B)
=(A-1)(B-1)(A-B)\ne0
$$
as a fixed integer. Exclude its prime divisors and those of $AB$. Equation (2) for all $s$, and for this particular $s$, gives
$$
e_\omega\overline C_0=\mathbf Z_p\,e_\omega U(T)
$$
inside the completed principal unit group of $F$ at $\pi$. This is an equality of local closed subgroups. No discrete global identification of $U(T)$ as a product of Robert units is needed.

## The original threshold

Write $L_p=F_\pi$, $\mathfrak m$ for its maximal ideal, $e=p-1$, $v(p)=1$. For $V^j=1+\mathfrak m^j$, the exponential is inverse to the logarithm on $V^2$. There is a generator $\xi$ of the $\omega_p$ eigenspace of $\mathfrak m$ with $v(\xi)=1/e$. For example project a formal parameter of $T$ by $e_\omega$ and use the tangent character on $\mathfrak m/\mathfrak m^2$. Since $L_p/\mathbf Q_p$ is totally tamely ramified of degree $e$, its $\omega_p$ eigenspace is a line over $\mathbf Q_p$. Hence
$$
\log(e_\omega V^2)=p\xi\,\mathbf Z_p .
$$
By R1139, $U(T)\in V^5$, so $e_\omega\overline C_0\subset e_\omega V^2$. The quotient $e_\omega V^1/e_\omega V^2$ has order $p$ by the tangent action, irrespective of any local root of unity. R1142 proved the projected logarithm of the original unit is nonzero and that its valuation must be $<4+1/e$ for its sufficient fourth-digit test to succeed. The logarithm on $V^2$ identifies this test with length at most two in $e_\omega V^2$. Adding the fixed length one of the quotient of $V^1$ by $V^2$ on that character shows that the same test is precisely
$$
\operatorname{length}_{\mathbf Z_p}(e_\omega V^1/e_\omega\overline C_0)\le3 .
$$
This proof of the index criterion applies also to anomalous primes. On the nonanomalous ones the logarithm is additionally injective on $V^1$, with $\log(e_\omega V^1)=\xi\mathbf Z_p$. No varying-prime bound on either index is asserted.

**Source.** J. Coates and A. Wiles, *On $p$-adic $L$-functions and elliptic units*, J. Austral. Math. Soc. Ser. A 26 (1978), 1–25, §3 (7)–(10), (15)–(17), and §5 (42) for the actual Robert group. Their Theorems 1, 18 and 22 independently identify the nonanomalous full index with the valuation of the interpolating series at its augmentation. The calculation above identifies the generator from the particular rational function of R1139. [Coates–Wiles](https://doi.org/10.1017/S1446788700011459).
