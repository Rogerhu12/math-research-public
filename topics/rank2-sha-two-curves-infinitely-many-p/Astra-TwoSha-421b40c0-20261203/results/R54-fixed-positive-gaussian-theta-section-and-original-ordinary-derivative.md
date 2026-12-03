# R54. A fixed positive-degree Gaussian elliptic theta section for the original ordinary signed derivative

**已证明（中间结论）。** Fix either R23 pair and its original square CM point $E_0$ in the primitive differential $\omega=dx/(2y)$, period lattice $\Omega\mathbf Z[i]$. We construct a nonzero fixed entire reduced theta function on a fixed CM elliptic curve. Its normalized elliptic-logarithm expansion belongs to a number field. At ordinary Gaussian full-ray primes it gives a bounded measure whose *unit logarithmic moment*, with the explicit single Euler multiplier below, is the exact original signed derivative in R49. The geometric point derivative of the theta function and the weight derivative of its Mellin transform are different operations.

Use [R52](R52-original-ordinary-logarithmic-slope-as-one-holomorphic-cm-tangent.md), its notation $\mathcal G_-$ for the holomorphic branch containing the varying factor $L_d(s)$, and $P$ for its finite integral-unit torus projector. There is a simplification solely for the derivative at the specified CM point. For **each** tame translate $R_g$ separately,
$$
                         (P R_g f^{[p]})(x)=0.                    \tag{1}
$$
At weight one the projected undepleted vector has inverse unit character for the original $\xi_0$ and remains spherical at $p$. Class number one makes its entire toric period a nonzero volume times its CM value. Its primitive Rankin value contains $L(E_d,1)=0$. Thus it evaluates to zero at every Gaussian torus translate of the CM point. Each of the three canonical-quotient terms making up $p$-depletion evaluates at such a translate, as in R52. This proves (1) even when a chosen finite vector itself vanishes. Consequently if $\mathcal G_-^{\rm flat}$ uses the weight-independent geometric operator $P\sum b_gR_g$ on the very same primitive branch (5) of R52, then
$$
             K_\theta'(0)=c_0(\mathcal G_-^{\rm flat})'(0)(x),
             \qquad c_0=\widehat\omega(x)/\omega .                \tag{2}
$$
Indeed the derivative of each removed half-determinant factor multiplies exactly the zero in (1). In particular no prime-dependent half-power is present in the complex construction below.

## Tame representatives of one degree

We may choose this tame operator to be a tensor product of local finite sums, all terms having the **same** unramified determinant. At $2$ and at the oriented split prime $\ell$, the primitive local representation has no unramified quadratic determinant self-twist. In fact it is a principal series whose inducing-character ratio is ramified, respectively $\eta_2$ and $\vartheta^2$ (or their inverses) in R23. An unramified quadratic character cannot preserve either individual inducing character or interchange the pair.

Here is a direct explanation of the required orbit claim. In the unitary local realization put $H=\{g:v(\det g)\text{ is even}\}$, normal of index two. If a proper closed $H$-subrepresentation exists, let $Q$ be its orthogonal projection. For $g_1$ in the other coset, $Q-\pi(g_1)Q\pi(g_1)^{-1}$ intertwines $\pi$ with its unramified quadratic determinant twist. If this difference is zero, $Q$ commutes with the entire group and is scalar, also impossible. Thus restriction to $H$ is topologically irreducible. The $H$-orbit of the primitive newvector spans every required smooth vector by a finite combination: project its dense span to the invariants of a compact open subgroup in $H$ fixing the target. That invariant space is finite-dimensional by admissibility and the compact averaging on a smooth translate is a finite sum. Central uniformizer powers adjust every $H$ representative to determinant valuation exactly zero, changing its action only by a scalar. Algebraic coefficients can be chosen by linear algebra in the algebraic smooth realization of R23.

At $3$ when $b=3$ the full nonsplit torus modulo center is compact and its character line is one-dimensional by R23 §2. Project a single translate of the newvector having nonzero projection to that line. Such a translate exists by irreducibility. Since the Gaussian extension at $3$ is unramified, this projector averages only integral units modulo the rational center. Thus the determinant valuation is the same on all terms there too. At the other places take the spherical vector. The final unit projectors at each of the finitely many places do not change any determinant valuation. Retain the scalar identifying the resulting tensor with the original vector. These choices use the actual local vector also at the oriented split prime, for which an arbitrary unit-torus projection alone need not specify the Kirillov function.

Write the resulting finite geometric list as $(b_j,g_j)$. On the given CM point these maps are prime-to-$p$ quasi-isogenies with transported tame labels and differential, where $p$ is outside their fixed finite support. Their positive rational degrees have one common value $d_0$. Indeed the lattice index of a local component of a quasi-isogeny is given by its determinant valuation (with the common sign for the chosen moduli convention). The compact changes of integral basis do not change it. All maps can equivalently be represented after a common central integer isogeny, retaining its scalar differential factor. Work directly with the quasi-isogeny and its transported differential. Thus in the complex universal cover with fixed differential $dz$ their target lattices, divided by $\Omega$, are commensurable with $\mathbf Z[i]$ and have area $1/d_0$. Write them $v_j(\mathbf Z+\tau_j\mathbf Z)$ with $v_j,\tau_j\in\mathbf Q(i)$, $\Im\tau_j>0$. Choose the oriented basis for the primitive newform's arithmetic level structure (its cyclic generator is in the standard position), absorbing any fixed character factors in $b_j$. Hence
$$
                          |v_j|^2\Im\tau_j=1/d_0.                 \tag{3}
$$
This uses the transported primitive differential, for which the complex quasi-isogeny has derivative one in the common $z$ coordinate.

## A single elliptic theta section

Extend $\vartheta(z)=\theta((z))$ by zero on Gaussian integers not prime to its conductor, including zero. This is periodic modulo $\ell$ and invariant under all Gaussian units. In the following formula label the two signs by R52's orientations, so that the active sign corresponds to $\theta\rho^{-s}$ on ideals. They are given by $a+ib$ and $a-ib$ in some order. Define the two fixed functions (with these labels)
$$
 \Phi_\pm(w)=\frac14\sum_j\frac{b_j}{v_j}
      \sum_{a,b\in\mathbf Z}\vartheta(a+ib)
       \exp(2\pi i\tau_j(a^2+b^2))\exp(2\pi i(a\pm ib)w/v_j).   \tag{4}
$$
They are entire by Gaussian decay uniformly on compact sets. For every $s\ge0$ divisible by four, if $u_{\pm,s}$ denotes the undepleted, flat-lifted form of weight $1+s$ evaluated on $(E_0,\omega)$ then
$$
               u_{\pm,s}=(2\pi i/\Omega)\,\Omega^{-s}
                                    \Phi_\pm^{(s)}(0).            \tag{5}
$$
Indeed the primitive newform in its Tate frame has Fourier coefficients from the Gaussian ideals with the harmonic insertion $z^s$ or $\bar z^s$. Replacing ideals by generators contributes exactly $1/4$. The transported differential is $\Omega v_j\,dz_{\rm per}$, while the Tate differential in the period-one uniformization is $2\pi i\,dz_{\rm per}$. This gives the factor $(2\pi i/(\Omega v_j))^{1+s}$ term by term. For $4\nmid s$, both derivatives in (5) vanish by rotating the lattice by $i$ and we set $u_{\pm,s}=0$. All $u_{\pm,s}$ lie in one number field by their fixed marked algebraic evaluations, finite coefficient field of $\theta$ and the Gaussian generators in the classical Fourier coefficients. In the actual cusp description, the finite tame labels of the primitive form are those of the transported points; passing to their period bases is not changing the arguments of a newform at unrelated cusps.

Choose a fixed positive even integer $D$ sufficiently divisible that for every $\lambda\in D\mathbf Z[i]$ and every $j$, both $\lambda/v_j$ and $\pm i\lambda/v_j$ belong to $\ell\mathbf Z+2\tau_j\ell\mathbf Z$. This is possible by commensurability of the Gaussian lattices. Also impose $d_0D^2\in2\mathbf Z$ and $d_0D^2\Re\tau_j/(4\Im\tau_j)\in\mathbf Z$, possible since all those ratios are rational. Write the two translations as $A+2\tau_j B$ and $C+2\tau_j E$. Shifting $a,b$ by $B,E$ preserves $\vartheta$. The resulting exponential factor is
$$
 \exp\{-2\pi i[\tau_j(B^2+E^2)+(B\pm iE)w/v_j]\}.
$$
Here $B\pm iE=i\bar\lambda/(2\bar v_j\Im\tau_j)$, and $B^2+E^2=|\lambda|^2/(4|v_j|^2(\Im\tau_j)^2)$. The rational real-part phase is one by the choice of $D$. Equation (3) now gives the **same exact law** for every term of (4):
$$
           \Phi_\pm(w+\lambda)=
              \exp\{\pi d_0(\bar\lambda w+|\lambda|^2/2)\}\Phi_\pm(w).
                                                                 \tag{6}
$$
The factor satisfies its cocycle because $d_0D^2$ is even. Its Hermitian form is $d_0 w\bar w$ and its positive degree on $\mathbf C/(D\mathbf Z[i])$ is $d_0D^2$ (the integral alternating form on the oriented periods has this absolute value). Thus the finite sum is a section of one fixed positive theta line. Equivalently use $\mathbf C/(\Omega D\mathbf Z[i])$ and replace $w$ by $Z/\Omega$.

For every $4\mid s$, the undepleted first branch evaluates to zero by the first line of R52(8). Indeed the finite **unit** characters of $\rho^s$ are trivial already for $4\mid s$, the archimedean and rational-central characters match, and the fixed unit-torus projector gives exactly the class-number-one collapse. No dyadic uniformizer character equality is needed for the collapse. The condition $8(p-1)\mid s$ in the $p$-adic interpolation was stronger than needed here. Therefore the whole function $\Phi_+$ vanishes identically.

## Nonvanishing of the actual other section

We verify that the flat finite vector does not kill all positive weights of the other branch. For $8\mid s$ the local unitary characters at the nonsplit exceptional primes $2$ and $3$ are identical to their weight-one counterparts even on uniformizers (the dyadic uniformizer has eighth-root value, the rational uniformizer at $3$ has at most quadratic value). Therefore the local representations, full prescribed torus characters, primitive lines and fixed finite translated test lines there give the same nonzero local functionals as in R23. Weight-dependent conversion between geometric and unitary translation multiplies by a common nonzero factor at each place because the local determinant valuations in the specified list are constant. At unexceptional places use the unramified spherical pairings.

At the remaining split $\ell$ we give the test-vector check. In an integral diagonalization of the local Gaussian torus, the unitary representation has inducing characters $\chi_{1,s}=\vartheta_\ell\nu_s,\ \chi_{2,s}=\chi_{1,s}^{-1}$, where $\nu_s$ is an unramified power and its parameter is a power of $\rho_{\mathfrak l}(\ell)^{s}$, possibly inverted. The two toric components of $\xi_s$ are inverse. Put $X=\rho_{\mathfrak l}(\ell)^s$. In the normalized induced compact model on $\mathrm{GL}_2(\mathbf Z_\ell)$ the inducing characters on the unit Borel do not vary. The compact newvector line for the common conductor is thus the same space of functions on the compact group. Choose a single nonzero representative on this line. Its usual Whittaker normalization at each classical weight only rescales it by a nonzero number. Applying the fixed finite translations and compact projector gives a compact-model vector $v_X$ polynomial in $X,X^{-1}$ on a fixed finite quotient: in Iwasawa decomposition for a fixed translate, the Borel diagonal valuations on the compact group take finitely many values. The determinant normalization costs a common scalar as above.

For transparency the unique split toric functional on this induced model is given up to scalar by
$$
 v\longmapsto \int_{\mathbf Q_\ell^\times}
          |t|_\ell^{1/2}(\chi_{2,s}\xi_{s,\mathfrak l})^{-1}(t)
                v\bigl(w n(t)\bigr)\,d^\times t ,
 \quad w=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\
 n(t)=\begin{pmatrix}1&t\\0&1\end{pmatrix}.                    \tag{7}
$$
The identity $w n(t)\operatorname{diag}(y,1)=\operatorname{diag}(1,y) w n(t/y)$ proves the required transformation; the center matches automatically. The open torus orbit on the projective line is one copy of this group modulo the scalar center. Its equivariant functional is unique up to Haar normalization. A difference supported on the two omitted fixed points is a sum of point evaluations on locally constant functions, and their inducing characters contain $|\ |_\ell^{\pm1/2}$, incompatible with the unitary torus character at every classical weight under discussion. Thus (7) is the functional.

Its value on the stated $v_X$ is a rational function of $X$, regular at $X=1$. On small $t$, the compact function at $w n(t)$ is constant in $t$; on large $t$, the Borel factor has absolute-value term $|t|_\ell^{-1}$ times the ratio of the two unitary inducing characters and the compact argument tends to a fixed matrix. Indeed
$$
 w n(t)=\begin{pmatrix}1/t&-1\\0&t\end{pmatrix}
                  \begin{pmatrix}1&0\\1/t&1\end{pmatrix}.
$$
The intervening annulus uses only finitely many compact classes. On either tail the integral on units is zero for a nontrivial unit character. Otherwise the tail is a geometric series with denominator $1-\ell^{-1/2}c X^a$, $|c|_\infty=1$, for an integer $a$. The same description shows absolute convergence at all unitary parameters. At $X=1$ the value is nonzero: this is the R23 **actual** oriented split Kirillov vector, whose toric zeta integral there is nonzero, and (7) spans that same functional. The fixed normalization/split change of basis used above is transported on both the vector and the functional.

Take one auxiliary good split prime $p_0\ne\ell$ and $s_n=8(p_0-1)p_0^n$. The algebraic unitary parameters $X$ tend $p_0$-adically to 1: their squares before taking the $s$-th power are Gaussian units at $p_0$, and $s_n/2$ is divisible by $p_0-1$. Hence (7) is nonzero on the original translated vector for all sufficiently large $n$. By [Greenberg with the verified signs, #17 R1](../../Astra-ShaPair-4ec5e805-20261203/results/R1-greenberg-nonvanishing-of-the-four-fixed-central-values.md), $L_d(s_n)\ne0$ for all large $n$. The other factor in R52(8) is $L(E_b,1)\ne0$.

To see explicitly that the global period is nonzero for this vector, at $\ell$ one may first use the usual good test from the proof of R23: one constituent times $\xi_{s,\mathfrak l}$ is unramified, the other has conductor one through $\vartheta_\ell^2$. [Hsieh, Proposition 2.1, Proposition 3.3 and Lemma 3.4–Proposition 3.5](https://ftp.gwdg.de/pub/misc/EMIS/journals/DMJDMV/vol-19/24.pdf) give a nonzero normalized split test, a nonzero holomorphic archimedean test at $m=0$, and the global bilinear period identity. The compact places already have the R23 nonzero tests just checked. Thus the resulting global toric functional with the other components held fixed is nonzero. By uniqueness of (7) at $\ell$ it is nonzero also on our actual test $v_X$. The integral is again the value at the designated point times a nonzero volume. Hence $u_{-,s_n}\ne0$ for all sufficiently large $n$, proving $\Phi_-\not\equiv0$ for this actual common-degree choice. No nonvanishing of a first $p$-adic derivative follows just from these higher classical weights.

## One fixed elliptic formal germ and its ordinary Mellin transform

Put $u_s=u_{-,s}$ and
$$
                 \Psi(Z)=\sum_{s\ge0}u_s Z^s/s!
                        =(2\pi i/\Omega)\Phi_-(Z/\Omega).         \tag{8}
$$
The fixed algebraic formal series on the original elliptic formal group is $\Psi(\log_{E_0,\omega} T)$, where $T$ here denotes any fixed algebraic local parameter of the elliptic curve and $\log_{E_0,\omega}T=\int_O^T\omega$. Formula (6) is on the fixed isogenous complex torus with period sublattice $D\Omega\mathbf Z[i]$; its formal tangent with this differential agrees with the chosen formal elliptic coordinate (outside the primes dividing $D$ the isogeny is also étale). We do not replace $\Omega$ by a chosen $p$-adic period in (8); its coefficients are the algebraic values just proved.

Now suppose $p$ splits in the full Gaussian ray and is outside the fixed exceptional set. Let $\pi,\bar\pi$ be as in R50 and use the ordinary Igusa trivialization whose differential is $c_0\omega$ at the canonical point. There exists an actual bounded measure $\widehat\nu_p$ with Amice transform
$$
        \int_{\mathbf Z_p}(1+S)^y\,d\widehat\nu_p(y)
                   =\Psi\bigl(c_0^{-1}\log(1+S)\bigr).           \tag{9}
$$
This is the very same fixed elliptic formal germ in its ordinary Igusa coordinate. Equation (9) is first a formal identity at the origin and an identity on its initial convergence disk. Its left side has the bounded Amice continuation on the full open unit disk. At nontrivial $p$-power torsion points one must use this continuation, not substitute $\log\zeta=0$ into a possibly nonconvergent right-hand Taylor series. At all such $p$ it gives the exact original identity
$$
 \boxed{\quad K_\theta'(0)=(1-\bar\pi^{-1})
           \int_{\mathbf Z_p^\times}\frac{\log_p y}{\log_p(1+p)}
                                                     d\widehat\nu_p(y).\quad} \tag{10}
$$
In particular the auxiliary Clifford/Taylor construction has not silently changed the local logarithmic test.

Here are details verifying (9),(10) including the discarded Gaussian Euler place. Use the genuine binary theta measure on $\mathbf Z_p^2$ with primitive modular-function values and Tate expansion
$$
             h\longmapsto \tfrac14\sum_{z\in\mathbf Z[i]}
                         \vartheta(z)h(x(z),y(z))Q^{N z}
$$
where $x(z),y(z)$ are the two $p$-adic embeddings labeled so that $y^s$ gives the active harmonic branch. For arbitrary continuous $h$ this follows by approximating it uniformly by tests constant modulo $p^n$: for such tests it is the theta series of finitely many lattice residue classes, a classical weight-one form at finite level, and the map is continuous by uniform $Q$-expansions. This is the general even-lattice construction of [Rodriguez Villegas, Theorem 4.1](https://frvillegas.github.io/pdf/frv-cm-theta.pdf), allowing the displayed fixed tame residue classes by the same proof (take their common level prime to $p$). It is only that general theorem and its elementary congruence proof that are used, not the five-other-curves factorization of that paper. Apply the fixed flat tame operator and evaluate at $x$ to obtain a bounded scalar measure $\mu$. The test $h=y^s$ has the $Q$-expansion of the primitive undepleted weight $1+s$ harmonic theta form for $4\mid s$, and is zero otherwise by rotating the summation. The ordinary expansion principle identifies these actual modular functions. Therefore the moments of $\widehat\nu_p=c_0(\mathrm{pr}_y)_*\mu$ are $c_0^{-s}u_s$, which gives (9) as a formal power series by expansion in $\log(1+S)$. Integrality/boundedness is supplied by the measure construction, not by formally substituting a logarithm beyond its convergence radius.

The full-ray generator $\beta$ of the prime for which $x(\beta)$ is nonunit has $y(\beta)=\bar\pi$ (choose the conjugate generator if the two embedding labels are reversed), with $\vartheta(\beta)=1$. In the binary theta sum on $x\in p\mathbf Z_p$, substitute $z=\beta z'$. Thus the modular form at moment $y^s$ is $\bar\pi^s V_p$ of the undepleted form at that same moment. The canonical connected $p$-quotient on the **modular CM curve** is $[\pi]$ in the fixed differential embedding, independently of which lattice coordinate is called $y$. With the induced Igusa basis its differential is multiplied by $\bar\pi$, as checked in R52. The full tame ray makes its marking identical, and the tame flat operator commutes with $V_p$. Hence on evaluation the factor is exactly $\bar\pi^s\bar\pi^{-1-s}=\bar\pi^{-1}$. All moments of the $y$ pushforward restricted to $x\in p\mathbf Z_p$ thus equal $\bar\pi^{-1}$ times the full pushforward moments, including the automatic zeros for $4\nmid s$. Polynomial density on $\mathbf Z_p$ gives the equality for all continuous tests. It follows that the $y$ pushforward restricted to $x$ a unit is $(1-\bar\pi^{-1})$ times the full one.

Finally restrict $y$ also to the units and use $(1+T)^{\ell_p(y)}$ as test. The binary Tate expansion then removes exactly all $p$-divisible norm indices and is the full original active $p$-depleted family with the flat operator of (2). Taking the derivative in $T$ and applying (2) gives (10). The Euler multiplier is a unit at the good full-ray primes by the reference nonanomalous check in #17 R9. The proof is compatible with a change of ordinary trivialization and explicitly retains the resulting $c_0$ in (9).

The true section in (6),(8) has positive degree and a zero at the origin. Equation (10) tests the ordinary Mellin **weight** derivative of its additive measure. The logarithm of a theta value at an algebraic point, or a logarithm of an algebraic elliptic unit, has not been identified with that integral. The proof therefore supplies neither a fixed such logarithm nor a horizontal nonvanishing assertion.
