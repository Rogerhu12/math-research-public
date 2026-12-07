# Opposite signed CM elliptic units and the six local invariants of their global cup

Put $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$, $E_*:y^2=x^3+1$, $E_j:y^2=x^3+37^j$ for $j=1,3$, and $E_a:y^2=x^3+17^2$. Take sufficiently large primes $p\equiv-1\bmod 3774$; this is a subray of the original $37$ ray. Put $\Phi=K_p$, $\mathcal O=\mathcal O_\Phi$, and write $K_n/K$ and $\Psi_n/\Phi$ for the global and local anticyclotomic layers of degree $p^n$. Write $\Gamma=\langle\gamma\rangle$, $t=\gamma-1$ and $\Lambda=\mathcal O[[t]]$. The $E_j$ have sign $+$ and rank two. The auxiliary curve has sign $-$ and analytic rank one (curve $10404.g2$, with rational point $(-4,15)$). See the [original $37$ interpolation](2026-12-07-all-wild-interpolation-layers-of-both-rank-two-curves-from-one-flex-function.md) and the [auxiliary curve data](https://www.lmfdb.org/EllipticCurve/Q/10404/g/2).

## The same local pairing at all conductors

Choose $r=37^{1/6}$ and $s=17^{1/3}$ positive over the reals, and their images in $\mathbf Q_p$. These roots exist by quadratic reciprocity for $37$ and the bijectivity of cubing on $\mathbf F_p^\times$. Scaling the coordinates by $(r^{2j},r^{3j})$ and $(s^2,s^3)$ identifies the two curves integrally with $E_*$ at $p$. The scalings commute with complex conjugation for the embeddings used in the two real curve isomorphisms. Transport the two local signed generators for $E_*$ and normalize their ordered pairing to one. Let $\mathscr L_j$ and $\mathscr L_a$ be the positive and negative signed Rubin functions respectively, with these generators and compatible Betti periods. The underlying local objects have the following precise global realizations. For $i=j,a$, let $T_i$ be the $\mathcal O$-line of character $\psi_i$ afforded by the CM Tate module. BKO Proposition 3.1 constructs $z_i$ in $H^1_{\rm Iw}(K_\infty,T_i^\vee(1))$. Their (3.1) identifies this with the $\iota$-twist of $H^1_{\rm Iw}(K_\infty,T_i)$, with $\iota(\gamma)=\gamma^{-1}$. Use the primal presentation for the first factor and the dual one for the second.

By [Burungale–Kobayashi–Ota, (2.11), (3.14), (3.15) and Lemma 3.15](https://doi.org/10.1017/S147474802300021X), the opposite signed group-ring cup is $\mathscr L_j\mathscr L_a$ in their bilinear convention. Taking both factors in the dual presentation initially and transporting the first to the primal gives the simultaneous $\iota$ of this formula in the raw sesquilinear convention. Either convention gives
$$
 [t^2]\mathcal P_{j,a}=\mathscr L_a(0)[t^2]\mathscr L_j. \tag{1}
$$
Indeed $\mathscr L_j\in t^2\Lambda$ and $\iota(t)^2\equiv t^2\bmod t^3$. An independent integral rescaling of either signed basis introduces its augmentation unit. BKO Theorem 1.1 gives $\mathscr L_a(0)\ne0$ from the analytic rank one of $E_a$. Thus nonzero at **some integral depth** in (1) suffices for finiteness of the full usual $\Sha(E_j/\mathbf Q)[p^\infty]$, by [the integral-depth criterion](2026-12-07-the-full-second-anticyclotomic-elliptic-unit-at-every-integral-depth.md). No uniform unit assertion for $\mathscr L_a(0)$ is needed.

For every finite $\chi$ in the positive interpolation range, there is also an exact formula in the bilinear convention. In the lemma just cited, $\delta_{\chi^{-1},j}(v_{+,j})=r^j\delta_{\chi^{-1},*}(v_+)$, $\delta_{\chi^{-1},a}(v_{+,a})=s\delta_{\chi^{-1},*}(v_+)$ and $\Omega_j=r^{-j}\Omega_*$. Consequently BKO Lemma 3.14 and Theorem 3.16(a) give
$$
 \mathcal P_{j,a}(\chi)=
 {s\over\Omega_*} L_{p\mathfrak f_j}(\overline{\varphi_j\chi},1)
 \lambda_{E_a}\bigl(\mathrm{loc}_p z_{a,\chi^{-1}}\bigr). \tag{2}
$$
Here $z_{a,\chi^{-1}}$ has BKO's character-sum normalization. The assertion uses the finite tame factor of $E_j$ as written, and the auxiliary global class in its own conductor. Formula (2) cancels the local dual-exponential factor even when the two tame conductors differ.

## The global coefficient and its six local components

Use the primal $j$ and dual $a$ presentations in the indicated order. Their coefficient pairing globally takes values in $\mathcal O(1)\tau$, where
$$
 \tau=\psi_j/\psi_a,\qquad
 \tau(\sigma)={\sigma\alpha\over\alpha},\quad
 \alpha={s\over r^j},\quad
 F=K(\alpha),\quad \alpha^6={17^2\over37^j}. \tag{3}
$$
In fact, if $u^6=B$ and $\iota_u:E_B\to E_*$ divides the coordinates by $u^2,u^3$, then $\sigma\iota_u=[\sigma u/u]\iota_u\sigma$. Dividing the two resulting Tate characters proves (3). The valuations of $17^2/37^j$ at $17$ and at either prime over $37$ generate $\mathbf Z/6$ for both $j=1$ and $3$. As $K$ contains $\mu_6$, $F/K$ is cyclic of order six. The chosen local roots split $p$ completely over $K$ in $F$. The fields $F$ and $K_n$ are disjoint.

Modulo $p^n$, take the global cup of the primal $j$ class at $K_n$ with $\gamma^i$ times the dual $a$ class there. Restrict to $F K_n$, use the trivialization in (3), and corestrict to $F$. This gives
$$
 B_i\in\bigl(\operatorname{Br}(F)[p^n]\otimes_{\mathbf Z/p^n}
                \mathcal O/p^n\bigr)^{\tau^{-1}}.                 \tag{4}
$$
The Kummer exact sequence identifies $H^2(F,\mu_{p^n})$ with the indicated Brauer torsion. At a fixed place $w$ above $p$, the local invariant of $B_i$ is the $i$th coefficient in BKO (2.11), since the local invariant of a corestriction equals the invariant before corestriction. For $\sigma\in\operatorname{Gal}(F/K)$ the invariant at $\sigma w$ is $\tau(\sigma)\operatorname{inv}_w B_i$.

For all sufficiently large $p$, (4) is supported on the six places over $p$. Outside a fixed finite bad set and $p$ both Kummer classes are unramified, hence their cup vanishes (the unramified quotient has $p$-cohomological dimension one). At each fixed bad place take a fixed finite extension of good reduction for both curves, and exclude primes dividing its degree. Over this extension and its unramified $p$-power layers the first local $H^1$ with $T_j/p^n$ is zero: the Frobenius invariants and the tame-inertia contribution are controlled by the eigenvalues on $T_j/p$ and $T_j(-1)/p$. The complex absolute values at this fixed good-reduction place exclude eigenvalue one in characteristic zero for either twist. Excluding finitely many residual primes excludes it modulo $p$. Taking a $p$-power residue degree cannot make a nontrivial residual eigenvalue one. Inflation-restriction and prime-to-$p$ descent then give the claim at every $n$.

In particular the global sum of the six invariants is zero for **every** value at $w$, since $\sum_\sigma\tau(\sigma)=0$. Conversely the Brauer–Hasse–Noether exact sequence realizes every such tuple by a unique $p$-primary Brauer class over $F$; projecting by the $\tau^{-1}$ idempotent, integral since $p>3$, gives precisely (4)'s coefficient space. This last assertion concerns the space of possible Brauer classes, not the value produced by these particular elliptic units. Computing the latter requires one of the six local invariants.

## A finite Hilbert symbol with all the wild weights

Here is a finite formula for that invariant and its second augmentation coefficient. It applies linearly to BKO's normalized elliptic-unit class and directly to a fixed smoothed Kato elliptic-unit input. In the latter case the [global integral-depth criterion, section 2](2026-12-07-the-full-second-anticyclotomic-elliptic-unit-at-every-integral-depth.md) shows that a nonzero coefficient suffices even without identifying the exact smoothing scalar.

Take the two native tame ray conductors $\mathfrak f_j=(2\delta\,37)$ and $\mathfrak f_a=(2\delta\,17)$. For the second this follows also from the conductor $10404$, the norm-conductor formula for a CM induction and the base conductor $(2\delta)$: the cubic twist is locally trivial at $2$ (cubing on $\mathbf Q_2^\times$ units) and $3$ ($-17\equiv1\bmod9$), and tamely ramified at $17$. For $i=j,a$ let $F_{i,n}=K(\mathfrak f_i p^{n+1})$. Their completions at the chosen primes are the same field $L_n/\Phi$, with local norm subgroup $(-p)^{\mathbf Z}(1+p^{n+1}\mathcal O)$. Indeed $-p\equiv1\bmod\mathfrak f_i$, so the diagonal principal idele of $-p$ accounts for the uniformizer. The only global unit congruent to one modulo $\mathfrak f_i$ is one, so the indicated principal units give the full kernel on local units. In particular $G_n=\operatorname{Gal}(L_n/\Phi)\simeq(\mathcal O/p^{n+1})^\times$, $L_n$ contains the needed torsion of the common Lubin–Tate group for $-p$ and $\mu_{p^n}$, and it contains $\Psi_n$.

The two localized classes modulo $p^n$ can be written
$$
 Z=\operatorname{cor}_{L_n/\Psi_n}(\operatorname{Kum}(U)\otimes v),
 \qquad Z'=\operatorname{cor}_{L_n/\Psi_n}(\operatorname{Kum}(V)\otimes v').
$$
Here $v$ is a basis of $T_j(-1)/p^n$ and $v'$ of $T_a^\vee/p^n$, both trivial over $L_n$. The elements $U,V$ belong to $(L_n^\times/L_n^{\times p^n})\otimes_{\mathbf Z/p^n}\mathcal O/p^n$. In using [Kato's elliptic units, sections 15.4–15.5](https://www.numdam.org/item/AST_2004__295__117_0/), take **all** the primes above the chosen $p$ in the global corestriction. Explicitly, for the first class from a unit $u$, sum $d u\otimes \rho_j(d)$ over representatives of the global transfer group modulo its local decomposition subgroup, using the chosen embedding into $L_n$; $\rho_j=\psi_j/\chi_{\rm cyc}$ is the action on $v$. For the dual class do the same with its actual dual-presentation unit and $\psi_a^{-1}$. This is the semilocal restriction-corestriction formula. Changing representatives changes the pre-transfer tensors by local conjugates and does not change $Z,Z'$.

Fix $\zeta\in\mu_{p^n}$ primitive. Write $[U,V]_\zeta$ for the additive Hilbert symbol obtained by the Kummer cup, using $\zeta\otimes\zeta\mapsto\zeta$ then taking the local invariant, with $\frac1{p^n}\mathbf Z/\mathbf Z$ identified with $\mathbf Z/p^n$. Extend it $\mathcal O/p^n$-bilinearly. For $h\in G_n$ put
$$
 \langle\zeta\otimes v,\,\zeta\otimes h v'\rangle
       =\zeta\otimes\lambda_h .
$$
This is the indicated local CM contraction, after the two fixed local curve isomorphisms. The action on the Kummer class of $V$ is already contained in $hV$. Let $i(h)\in\{0,\ldots,p^n-1\}$ be the exponent of $h|_{\Psi_n}$ in the generator $\gamma$. The projection formula for cup products and the Mackey formula give exactly
$$
 [t^2]\mathcal P_{Z,Z'}\equiv
 \sum_{h\in G_n}\binom{i(h)}2\,\lambda_h[U,hV]_\zeta
 \pmod {p^n}.                                                    \tag{5}
$$
For each $i$, expand $\operatorname{res}\operatorname{cor}$ in the second slot over the coset of $h$ above $\gamma^i$. In the first slot apply the projection formula to $\operatorname{cor}$ and then the invariant-of-corestriction identity. This proves the unweighted coefficient formula with no division by the wild degree. Finally $(1+t)^{p^n}-1$ belongs to $(p^n,t^3)$ for odd $p$, so its second coefficient is well-defined modulo $p^n$ and gives exactly the binomial in (5).

The value still needed is that the actual sum (5) is nonzero for at least one depth at infinitely many of the specified primes, for one of $j=1,3$. Nonvanishing of the auxiliary point logarithm and perfectness of the local pairing establish (1); neither gives the value of this weighted sum of symbols.