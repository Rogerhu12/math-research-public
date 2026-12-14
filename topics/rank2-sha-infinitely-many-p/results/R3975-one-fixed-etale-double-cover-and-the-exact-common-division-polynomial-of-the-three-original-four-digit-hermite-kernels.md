# R3975 — One fixed étale double cover and the exact common division polynomial of the three original four-digit Hermite kernels

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-fixed-etale-double-cover-and-the-exact-common-division-polynomial-of-the-three-original-four-digit-hermite-kernels.md)。以下保留全部证明正文。

# One fixed étale double cover and the exact common division polynomial of the three original four-digit Hermite kernels

Put $E:y^2=x^3+225$, $\omega=dx/(2y)$, $D=d/dz$ for $dz=\omega$, and keep the original unshifted source $G$. Work at large ordinary primes $p=6n+1$ splitting the fixed old two-torsion field. Use the geometric connected generator $\pi$ and put $e=p-1$, $m=e/2$. The [three first-layer jets](../notes/2026-12-13-the-entire-original-ordinary-four-digit-test-from-three-fixed-order-jets-on-the-first-layer-with-exponential-house-and-a-fixed-global-denominator.md) and [cubic Hermite calculation](../notes/2026-12-13-one-logarithmic-height-integer-over-a-fixed-old-field-tests-the-original-four-digits-by-first-layer-tame-jets-and-a-single-trace.md) already recover the original value to four digits. Here we give a fixed algebraic double cover for those weights, their marked leading residues, and an exact comparison of all three covers at once.

## The choice of square root

Let $B\in E[2]$ be nonzero, write $d_B=x(B)$, and let $C_B$ be the smooth projective curve obtained by adjoining $Y$ with $Y^2=x-d_B$. The divisor of $x-d_B$ is $2[B]-2[O]$, and $[B]-[O]$ is not principal. This gives a connected étale double cover, hence a genus-one curve. Choose as origin its point above $O$ with $Y=z^{-1}+O(z)$ and use the pulled-back differential. The projection is now an isogeny. The function $w=Y^{-1}$ has leading coefficient one at the chosen origin and is odd. Indeed inversion preserves its square and acts by minus one on the leading term. All these choices are over a fixed old field.

For any CM integer $a\equiv1\pmod {90}$ the isogeny $[a]$ lifts to an origin-preserving endomorphism of $C_B$. For example the dual of the double cover presents $C_B$ as a quotient of $E$ by an order-two subgroup preserved by $a$, and hence gives the lift. Equivalently the divisor of $a^2[a]^*(x-d_B)/(x-d_B)$ is twice a principal divisor by its class $([\bar a]-1)B=0$. Taking the ratio of the two chosen square roots gives an actual rational function on $E$,
$$
      S_a(O)=1,\qquad a^2[a]^*(x-d_B)=(x-d_B) S_a^2 .
$$
Descent follows either by the divisor argument and the leading value, or because the lifted $[a]$ acts trivially on the order-two deck kernel. In particular every summand in the [short CM interpolation](../notes/2026-12-14-an-integral-short-cm-interpolation-removes-every-old-pole-in-characteristic-zero-and-preserves-the-exact-original-central-moment.md) may use $x-d_B$ in place of $x$. Its lower negative Laurent powers have even offsets $2,4,\ldots,e-2$, all killed by the same weights. Its derivative at an old pole is $a^{p}D((x-d_B)^m)$ there, so the old-pole cancellation remains exact.

## The common algebraic kernel

The connected $\pi$-torsion group on $C_B$ maps isomorphically to that of $E$; use the same label $T$ for corresponding points when the functions specify the curve. Let
$$
 P_B(V)=\prod_{T\in C_B[\pi]}(V-w(T)),\qquad
 \psi_\pi(X)=\prod_{T\in(E[\pi]\setminus O)/\{\pm1\}}(X-x(T)).
$$
The $w$ labels are distinct. In fact they have distinct leading terms on the connected kernel after division by $w(T_0)$ for any generator $T_0$: the reduction of $w([u]T_0)/w(T_0)$ is $u$ for $u\in\mathbf F_p^\times$. Pairing $T$ and $-T$ gives the following exact identity on $C_B$, whose right side descends to $E$:
$$
                \frac{P_B(w)}{w^p}
                 =\frac{\psi_\pi(x)}{q_B},\qquad
                    q_B=\psi_\pi(d_B).                                \tag{1}
$$
Each paired factor is $(x(T)-x)/(x(T)-d_B)$. The monic polynomial $\psi_\pi$ is a polynomial in $X^3$: its root set is stable under the cube-root rotation, and its degree is $3n$. Since $d_B^3=-225$, all three constants $q_B$ are literally the same $q$.

There is an explicit calibration in the original invariant uniformization. With $f_\alpha(z)=\sigma(\alpha z)/\sigma(z)^{N\alpha}$ one has $f_\pi=\pi\psi_\pi(x)$ and, for $\beta=1-\omega_3$ with $\omega_3$ a primitive cube root of unity, $f_\beta=\beta x$. For these odd-norm endomorphisms the sigma quotients are elliptic: their quasiperiod exponentials cancel by complex multiplication on the hexagonal lattice, and the parity signs cancel since each preserves nonzero classes modulo two. Their divisors and leading coefficients give the displayed identities. Commuting the two endomorphisms in $f_{\pi\beta}$ and evaluating at $B$ gives
$$
              (\pi q)^2=(\beta d_B)^{p-1}\frac{d_B}{x([\pi]B)} .        \tag{2}
$$
Here $[\beta]B$ is again nonzero two-torsion, so $f_\pi([\beta]B)=f_\pi(B)$. The final factor is one on the stated split progression. The sign for $q$ itself is fixed by the monic definition in (1). In particular the three original covers provide a single scalar calibration, without an invertible three-row Vandermonde.

## Actual residues and their leading phases

For a fixed positive precision $r<p$, define
$$
 A_B(V)=\big(P_B(V)-V^p\big)/p,\qquad
 K_r(V)=\sum_{k=0}^{r-1}\frac{p^k A_B(V)^k}{P_B(V)^{k+1}} .
$$
The coefficients of $A_B$ are integral. The polynomial of the nonzero $w$-values is Eisenstein since the connected kernel is tamely ramified of degree $p-1$, its points have $w$-valuation $1/e$, and its coefficients are in the unramified base. On the integral outer boundary of the origin disc the Laurent expansions satisfy
$$
                K_r(V)\equiv V^{-p}\pmod{p^r},\qquad
  K_r(w)\,dw=w^{-p}dw\big(1-(1-q/\psi_\pi(x))^r\big).                \tag{3}
$$
This is a finite geometric sum. In the last expression $w^{-p}dw=-(x-d_B)^{m-1}dx/2$ also descends to $E$.

For $0\le j<r$ and $T\in C_B[\pi]$ put
$$
 c_{j,T}=\frac1{j!}\operatorname{res}_{V=w(T)}
                (z(Q(V)-T))^j K_r(V)\,dV ,
 \qquad b_j=\sum_{v\in\mathbf F_p^\times}\widehat v^{-j}c_{j,[v]T_0}.
$$
Here $Q(V)$ is the local inverse of $w$ taking $w(T)$ to $T$. Only $r-1$ derivatives of its local logarithm can enter, so these are algebraic weights. The hats denote Teichmüller representatives at the marked place. For $r=4$ there is the actual central congruence
$$
 [z^e]G\equiv\sum_{j=1}^3 b_j M_j\pmod{p^4},\qquad
 M_j=\frac1e\sum_{u\in\mathbf F_p^\times}
                     \widehat u^{j}(D^jG)([u]T_0).                     \tag{4}
$$
Indeed average the formal translates $G([\widehat u]Q(V))$ on the connected formal group. The resulting integral series has zero constant term and no positive $z$-weight below $e$. Its $V^e$ coefficient is $[z^e]G$ since $w=z+O(z^2)$. For an integral series its coefficient at $V^{p-1}$ is given modulo $p^r$ by pairing with $K_r(V)dV$ on the whole origin disc. One may verify the boundary-residue rule first on polynomials by ordinary residues at infinity, then pass to formal series: for each fixed $p$-adic precision the negative tail of $K_r$ tends to zero, and evaluation of each bounded-order jet at $w(T)$ converges. At each kernel point the chain rule introduces $\widehat u^j D^jG([u]T)$, and changing $u$ to $uv$ gives the indicated $b_j$. The point $T=O$ contributes zero when $r=4$ because $G$ vanishes through order three there. The $j=0$ angular sum vanishes in characteristic zero by the complete connected isogeny distribution and $G(O)=0$.

In the uniformization already specified, for all $j<r<p$ one has
$$
 v_\pi(b_j)=j/e-1,\qquad
 \frac{b_j}{w(T_0)^{j-e}}\equiv\frac1{j!}\binom r{j+1}
                                 \pmod {\mathfrak m}.                 \tag{5}
$$
To check the signs, set $V=w(T_0)W$. The scaled polynomial $P_B(w(T_0)W)/w(T_0)^p$ reduces to $W^p-W$, with separate simple roots $v\in\mathbf F_p$. At $W=v+s$, the normalized rational kernel modulo the maximal ideal through its principal part is
$$
                       -\sum_{k<r}(v+s)^k/s^{k+1}.
$$
The scaled centered local logarithm reduces in its required Taylor range to $s$: its first derivative is one modulo the maximal ideal, and every higher coefficient through order $r-1<p$ has an extra power of $w(T_0)$. The good integral parameter changes at $T$ and their invariant differential give the asserted integrality through this range. The residue for the $j$th coefficient is therefore $-v^j\binom r{j+1}/j!$. Summing against $\widehat v^{-j}$ gives (5), since $-e\equiv1\pmod p$. At $r=4$ the respective residues for $j=0,1,2,3$ are $4,6,2,1/6$.

These are exact weights for the unshifted source, on the full original origin disc. The nonzero weights in (5) do not establish noncancellation of the three true terms in (4).
