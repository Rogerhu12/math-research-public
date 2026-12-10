# R57.431. A fixed pair of elliptic variables for the nonparallel diagonal and its first half-period

Use R425–429. Set $h=40,\ s=ht,\ j=2s=80t,\ t\ge0$. For $e\in G=\{1,73,137,10001\}$ put
$$
 C_e(s)=\frac{2\pi^j j!}{\sqrt{30003}\,\Omega^{2j+2}}L_M(0,\chi_{e,j}),
 \qquad
 \chi_{e,j}=\frac{((\psi(\psi/\bar\psi)^s)\circ N_{M/K})
                  ((b_F^t\tau_e)\circ N_{M/F})}{N_M}.
$$
Here $M=KF,\ K=\mathbf Q(i),\ F=\mathbf Q(\sqrt{-30003}),\
 R=M^+,\ \tau_e=\chi_e^{\rm quad}|_F$, and $b_F(\mathfrak b)=z/\bar z$ for $\mathfrak b^{40}=(z)$. We use the R389 real period for $dx/(2y)$ on $E_1$. The central value is that of R426 with the indicated genus label, including the original pair for $e=137$.

There is a **fixed finite sum** $G_e(X,Y)$ of algebraic multiples of products of two Kronecker theta functions of $E_1$, each translated in **both** slots by nonzero torsion points and evaluated at fixed algebraic multiples of $X,Y$, with
$$
              [X^jY^j]G_e(X,Y)=\frac{C_e(s)}{(j!)^2}.                 \tag{1}
$$
For some fixed number field $D$, at all sufficiently large rational primes splitting completely in $D$,
$G_e(\log_{E_1}T,\log_{E_1}U)$ is integral. At each such prime
$$
 v_p([X^{p-1}Y^{p-1}]G_{137})\ \ge\
 4+\sum_{d=137,219}\dim_{\mathbf F_p}\mathrm{Sha}(E_d/\mathbf Q)[p]. \tag{2}
$$
In particular failure of G1 forces divisibility by $p^8$. We construct the series explicitly. The path argument is inspired by the elliptic symbols of Bergeron, Charollois and García [§§2–4](https://arxiv.org/abs/2107.01992). The holomorphic degrees here are $(j,0)$ in the eigenbasis. We give the nonparallel calculation, including regularization, directly.

## 1. A translate avoiding both axes

Suppress $e$. Use the two complex embeddings over the conjugate Gaussian embedding, in the order conjugate to that in R426 §1. In these coordinates $z=\sigma x=(z_1,z_2)^t$, on $x\equiv1\bmod\mathfrak f$,
$$
                   \chi_j((x))=\frac{\bar z_1^j}{z_1^{j+1}z_2}.       \tag{3}
$$
Indeed the Gaussian norm gives $1/(z_1z_2)$ after division by the absolute norm and the two varying phases multiply to $(\bar z_1/z_1)^j$. Here $\mathfrak f$ is any sufficiently high fixed dyadic modulus. The finite factors outside 2 are unramified by the unramified genus characters. At 2 the base Gaussian character remains ramified since the local extension over $K$ is unramified and the norm surjects on units. The varying factors are unramified. Thus this modulus removes precisely the correct Euler support.

Choose integral ray representatives $\mathfrak a$ prime to 2. The ideals in the class are $(x)\mathfrak a$, for
$x\in\mathcal X_{\mathfrak a}=1+\mathfrak f\mathfrak a^{-1}$ modulo $U_{\mathfrak f}=\mathcal O_M^\times(\mathfrak f)$. Choose a totally positive real unit $\epsilon$ in this group of norm one from $R$, with $\epsilon_1>1$. Put $d_0=[U_{\mathfrak f}:\langle\epsilon\rangle]<\infty$ by Dirichlet's unit theorem.

Since $-30003\equiv5\bmod8$, the unique dyadic prime has residue field $\mathbf F_4$ over the Gaussian $\mathbf F_2$. Take $q\in\mathcal O_M$ whose residue is outside $\mathbf F_2$. Neither $Kq$ nor $K\epsilon q$ meets any of the translates. Indeed a possible scalar would be a dyadic unit of $K$ and have residue 1. Form
$$
       A=(\sigma q,\sigma(\epsilon q)),\qquad z=Ay .
$$
The distinct real conjugates of $\epsilon$ imply invertibility. By commensurability in the Gaussian coordinates $y$, decompose each translate into finitely many disjoint cosets
$y^0+I_1\oplus I_2$ of a fixed product of Gaussian fractional ideals. Both $y_i^0\notin I_i$ by the two exclusions.

Choose an odd rational prime $l$ inert in both imaginary fields and split in $R$, avoiding the fixed indices, denominators, norms of representatives and column generators and of the Gaussian ideals. Such primes have Frobenius complex conjugation. A prime $\mathfrak L\mid l$ of $M$ has norm $l^2$, residue degree one over $K$, and both relative norms equal $(l)$. Thus $\chi_j(\mathfrak L)=-1/l$ since $\psi((l))=-l$. Put
$$
   W(x)=l^2\,1_{x\equiv0\bmod\mathfrak L}-1
       =\sum_{\rho\ne1}\rho(x\bmod\mathfrak L),
$$
summing the nontrivial additive characters. This function is unit invariant. On each coset each summand factors as
$\rho(x^0)\lambda_1(y_1-y_1^0)\lambda_2(y_2-y_2^0)$
with both $\lambda_i$ nontrivial. Each coordinate lattice maps onto the whole residue field because its nonzero column multiplier acts on the full Gaussian residue field.

## 2. One period, two paths

Work on positive Hermitian two-by-two matrices up to scale, using determinant-one representatives. For a fixed column $z$ set
$$
 r=z^\dagger H z,\qquad \ell=z^\dagger H/r,\qquad
 \omega_j=\bar z_1^j\ell_1^j(\ell_1\,d\ell_2-\ell_2\,d\ell_1).
$$
This form is closed since $\ell z=1$ implies $d\ell_1\wedge d\ell_2=0$. For each translate sum
$$
             \Phi_{\mathfrak a}(H,w)=\sum_{x\in\mathcal X_{\mathfrak a}}
                        W(x)r^{-w}\omega_j .
$$
The sum converges absolutely on compacta for $\Re w>1$ by homogeneity of degree $-2-2\Re w$ in real size. It continues to an entire family of smooth forms. Indeed on each character and coset use a lattice shift with nontrivial character. Multiplication by $1-\lambda_i(-h_i)\ne0$ replaces the summand apart from the character by the difference of its values at $y$ and $y+h_i$. Repeat $L$ times. Each real derivative in $y$ saves a power of size, including after any fixed number of $H$-derivatives on compacta. Thus arbitrary compact subsets of the $w$-plane are covered by absolute convergence after enough differences, treating bounded lattice points separately. The same continuation at zero is closed. Indeed $d(r^{-w}\omega_j)=-w r^{-w}d\log r\wedge\omega_j$, whose sum after removing the factor $w$ is still entire.

Let $U=\operatorname{diag}(\epsilon_1,\epsilon_2)$, $P(H)=U^{-\dagger}HU^{-1}$. Under $(z,H)\mapsto(Uz,P(H))$ the row becomes $\ell U^{-1}$, so the form is unchanged by reality of $\epsilon_1$ and determinant one. Reindexing gives invariance of $\Phi_{\mathfrak a}$. At $w=0$ its integral from $H$ to $P(H)$ is independent of path and base point by closedness, contractibility and invariance.

First integrate along $\operatorname{diag}(e^t,e^{-t})$ from $0$ to $-2\log\epsilon_1$. For $\Re w>1$ unfold the orbits under $\epsilon$ to decreasing $t$ from $+\infty$ to $-\infty$. With $u=e^t|z_1|^2/r$,
$$
 \ell=(u/z_1,(1-u)/z_2),\qquad r=|z_1z_2|/\sqrt{u(1-u)} .
$$
The orbit integral without $W$ is
$B(j+1+w/2,1+w/2)\chi_j((x))|N_{M/\mathbf Q}x|^{-w/2}$.
Multiply the periods by $\chi_j(\mathfrak a)(N\mathfrak a)^{-w/2}$ and sum over representatives. Every ideal occurs $d_0$ times. The factor $W$ multiplies the Hecke series by $l^2\chi_j(\mathfrak L)l^{-w}-1$. Thus at zero the weighted period is
$$
                      -\frac{d_0(l+1)}{j+1} L_M(0,\chi_j).            \tag{4}
$$

Now take
$$
             H(t)=|\det A| A^{-\dagger}\operatorname{diag}(e^t,e^{-t})A^{-1}
$$
with $t$ increasing from $-\infty$ to $+\infty$. Its endpoints are the lines of the first and second columns respectively, related by $P$.

Here are the details justifying this replacement. Connect $H(T)$ to $P(H(-T))$ by convex interpolation followed by determinant normalization. In $A$-coordinates both leading forms are positive multiples of $e^T|y_1|^2$, as $U A e_1=A e_2$ for the standard basis. Each remaining term is $e^{-T}$ times a fixed semidefinite form positive on the second axis. With $v=(y_1,e^{-T}y_2)$, the resulting forms divided by $e^T$ in $v$-coordinates stay in a compact positive family with bounded path derivatives, even after normalization. This holds on the outgoing ray as well, with $T=t$ and derivatives taken at fixed $y$.

The row $\ell$ and its path derivative are $O(|v|^{-1})$, since converting back from $v$ uses the bounded matrix $\operatorname{diag}(1,e^{-T})A^{-1}$. Also $|z_1|\ll e^T |v|$. Thus the path integrand is bounded on compact $w$-sets by
$$
            O(e^{(j+|\Re w|)T}|v|^{-2-2\Re w}).
$$
Each real derivative in $y_2$ gains $e^{-T}|v|^{-1}$ by homogeneity in the rescaled variables with uniformly bounded angular derivatives. Difference $L$ times in that variable. The first coordinate is bounded away from zero, so the shifted norms remain uniformly comparable for fixed $L$. For $a>4$, the sum of $|v|^{-a}$ is $O_a(e^{2T})$, by counting in dyadic shells. Arbitrary $L$ therefore gives exponential decay of any prescribed order. At the incoming end interchange the axes. This proves convergence locally uniformly in $w$, and the connector integral vanishes in the limit. At zero the second integral agrees with the first, by applying path independence to the truncated second path followed by the connector.

## 3. Separation and normalization

For one character on one coset write
$$
  S^{(i)}_{a,b}(w)=
      \sum_{y\in y_i^0+I_i}\lambda_i(y-y_i^0)\frac{\bar y^b}{y^{a+1}}|y|^{-w}.
$$
These functions continue from large real part to entire functions by the same differences. Put $b_i'=(A^{-1})_{i1},\ a_i'=\overline{A_{1i}}$. On the second path the row is
$(u/y_1,(1-u)/y_2) A^{-1}$ where $u$ increases from 0 to 1. The alternating factor is $-du/(\det A\, y_1 y_2)$. Expanding both powers and integrating for $\Re w$ sufficiently large gives
$$
 -\frac{\rho(x^0)|\det A|^{-w}}{\det A}
 \sum_{a,b=0}^j
 \binom ja\binom jb (b_1')^a(b_2')^{j-a}(a_1')^b(a_2')^{j-b}
 B(a+1+w/2,j-a+1+w/2)\,
 S^{(1)}_{a,b}(w) S^{(2)}_{j-a,j-b}(w).
$$
Indeed the absolute separated sums converge for $\Re w>j+2$, which justifies integration term by term there. Continue to zero. The first binomial times the beta factor becomes $1/(j+1)$, cancelling the identical denominator in (4).

For $\Gamma_i=\Omega I_i$ put $P_i=\Omega y_i^0$ and take the torsion mark $Q_i$ corresponding to the character
$\langle\Omega v,Q_i\rangle=\lambda_i(v)$ under the standard alternating area pairing. Such a mark exists by unimodularity of the pairing on an oriented lattice basis. Write $\Theta_i$ for the translated Kronecker theta function of these marks. Both marks are nonzero. By Bannai–Kobayashi, [*Algebraic theta functions and the p-adic interpolation of Eisenstein–Kronecker numbers*, Theorem 1.17 and Corollary 2.17](https://arxiv.org/abs/math/0610163),
$$
 S^{(i)}_{a,b}(0)=(-1)^{a+b} b!\,\Omega^{a+b+1}\pi^{-b}
                     N(I_i)^b[X^aY^b]\Theta_i(X,Y).
$$
In fact their Eisenstein–Kronecker number is $\Omega^{b-a-1} S^{(i)}_{a,b}(0)$ and the area divided by $\pi$ is $\Omega^2 N(I_i)/\pi$. This also identifies the continuation since the norm exponent shifts their complex parameter by $w/2$.

Choose $\delta_{\mathfrak a}^{80}=\chi_{80}(\mathfrak a)/\chi_0(\mathfrak a)$, so $\chi_j(\mathfrak a)=\chi_0(\mathfrak a)\delta_{\mathfrak a}^j$. Define
$$
 G_e(X,Y)=
 \frac{2}{\sqrt{30003}\,d_0(l+1)\det A}
 \sum_{\mathfrak a,\,y^0,\,\rho\ne1}
   \chi_0(\mathfrak a)\rho(x^0)
 \prod_{i=1}^2 \Theta_i\big(\delta_{\mathfrak a} b_i' X,
                                    a_i' N(I_i)Y\big).                \tag{5}
$$
The signs from the two theta expansions multiply to 1. The remaining binomial times $b!(j-b)!$ gives $j!$. Comparing with (4) gives exactly (1). Each $I_i=\gamma_i\mathbf Z[i]$, so scaling the lattice back divides both arguments and marks by $\gamma_i$ with prefactor $\gamma_i^{-1}$, directly by the same expansion.

## 4. Ordinary specialization

Take $D$ a finite normal extension containing all algebraic scalars of (5) after scaling, the coordinates of the fixed torsion of orders $4n^2$ for all mark orders $n$, and the normal closure of the field $L$ of R429 §2. At sufficiently large split primes the two marks on each copy have prime-to-$p$ order and the elliptic curve is ordinary. Corollary 2.17 just cited gives integrality after the elliptic logarithms, with no polar terms. A scalar in either slot lies in $\mathbf Z_p$ and acts integrally on the formal group by continuity from the integers (each coefficient is a continuous polynomial in the multiplier). All prefactors are integral after excluding finitely many primes. This proves the asserted integrality.

For these primes $80\mid p-1$, and R429 (3) holds with trivial Kummer action. For a **single** prime the proof of R429 §§3–4 needs no exact valuation of $p-1$ at 2, since the relative multiplier for the first half-period is one. Hence at $s=(p-1)/2$ the $p$-torsion of the original receiver is the sum of the two usual Selmer groups, and the entire length equals $v_p C_{137}(s)$ by R424–426 and R429 §4. The centers are nonzero in this range by R429 §1. Since $(p-1)!$ is a unit, Kummer gives (2). Both original coranks in the case of infinite primaries are at least two at the large ordinary primes under consideration, by the parity input used in R424. This gives the threshold eight. Splitting in the fixed field leaves positive density by Chebotarev. We have no upper bound below eight along an unbounded set.
