# R165, supplement — The finite toric projection of the two original weight-one operators

Retain [R165's original horizontal CM mark](R165-the-original-single-root-on-a-marked-weight-one-cm-newform.md) and the additive translate of the original weight-one calculation. The following identity takes the entire marked ring class orbit. It applies to the same old operators at every order $m\ge0$ divisible by four. The argument works in the complex automorphic realization, so has no study-prime denominators.

Let $(h,\ell,d)=(1,137,137)$ or $(3,73,219)$, let $K=\mathbf Q(i)$, and let $\delta$ be the specified prime with $i\mapsto i_\ell$. Write $\eta=\eta_\delta$, $\eta^c=\eta_{\bar\delta}$, and $G_\eta=\theta_\eta$. Its finite-order inducing character has conductor $\delta$ and trivial infinity type. Its central character is $\chi_{-4}\chi_\ell$. Put $R=4hu$, where $R\equiv i_\ell\bmod\ell$, and
$$
 \tau'=\frac{R+i}{4h\ell}.
$$
We use $V_n g(z)=g(nz)$ and the original operators
$$
 B_{137}=1-2V_2+2V_4,\qquad B_{219}=\tfrac12(-1+2V_4)(-1+3V_9).
$$
The additive translate has already been applied to the argument, so $V_n$ evaluates at $n\tau'$. Define $k=2m+1$, $\vartheta_h=\psi_h/N^{1/2}$ with the primary ideal normalization of the CM curve $E_h$, and
$$
  \xi_m=\vartheta_h^k(\eta^c)^{-1}.
$$
We take the archimedean component of $\vartheta_h$ to be $\bar z/|z|$. Our toric integral pairs the automorphic function with $\xi_m^{-1}$. The algebraic normalization is $\psi_h^k N^{-m}(\eta^c)^{-1}$ of ideal infinity type $(m+1,-m)$. Both source and toric character restrict to $\chi_{-4}\chi_\ell$ in unitary normalization on the rational ideles.

Let $\phi_m$ be the unitary adelization of $\delta_1^m(B_dG_\eta)$ where $\delta_1^m$ is the iterated Maass–Shimura raising operator. Fix the usual lowest-weight-one scalar identically in all terms. Take $g_\infty i=\tau'$. Write $\iota$ for the matrix of multiplication on the column $(\tau',1)^t$. If $t$ runs over the class group $C_{4h}$ of the order of conductor $4h$, its finite idele representatives give
$$
 \phi_m(g_\infty)=
 \frac1{|C_{4h}|}\sum_{t\in C_{4h}}
              \phi_m(\iota(t)g_\infty)\,\xi_m(t)^{-1}.                    \tag{1}
$$
In fact every summand on the right is equal to the left side. The weight and character factors in this formula are part of the marking. In classical coordinates the common scalar includes $(\Im\tau')^{k/2}$ and the one fixed choice of the raising operator. In particular $\delta_1^m V_ng=n^m V_n\delta_1^mg$; dropping $n^m$ changes the test.

## The finite marked orbit

The matrix of $i$ is
$$ \iota(i)=
 \begin{pmatrix} R&-(R^2+1)/(4h\ell)\\ 4h\ell&-R\end{pmatrix}.
$$
At $\ell$ it is integral and upper triangular modulo $\ell$. The bottom diagonal character on $a+bi$ is $(a-bi_\ell\mid\ell)=\eta^c(a+bi)$, as also follows by applying the CM multiplier to the horizontal marked generator $1/\ell$. A choice of $\eta$ instead of $\eta^c$ in $\xi_m$ would annihilate the period for this marking. The two finite residue characters are different on local units. At primes outside $2,3,\ell$ the entire unramified unit torus fixes the test; at $3$ for $h=1$ it does so as well. At infinity $\iota(t)$ fixes $\tau'$, with the normalized factor of automorphy $(t/|t|)^{-k}$, cancelled by $\xi_{m,\infty}^{-1}$.

At $2$ the torus units of $\mathbf Z_2+4\mathbf Z_2 i$ preserve every translate and act by $\chi_{-4}(a)$ on $a+bi$. At $3$ for $h=3$ the units in $\mathbf Z_3+3\mathbf Z_3i$ have trivial local character in the toric integrand. These assertions also follow from the matrices below. Thus the summand in (1) is well-defined on $C_{4h}$ by central and rational invariance. Explicitly $C_{4h}$ is
$$
   (\mathcal O_K/4h)^\times\big/((\mathbf Z/4h)^\times \mathcal O_K^\times).
$$
Here class number one was used and rational ideles impose no further reduction. Before dividing by the Gaussian unit $i$ the local factors have orders $4$ at $2$ and, when present, $4$ at $3$. Thus the class numbers in (1) are $2,8$ respectively. This construction retains the level-$\ell$ mark and its character; it is not the trace with an unweighted differential and an arbitrarily chosen generator.

We prove (1) by killing every nontrivial finite Fourier coefficient of its right-hand function. Write $\nu$ for a character of $C_{4h}$. A local calculation that annihilates the $\xi_m\nu$ toric functional annihilates the corresponding global coefficient. Indeed the local nonsplit torus acts transitively on the projective line in the induced model at $2$ and $3$. Its character quotient on restriction of the principal series is one-dimensional for a central-compatible character, by integration on the compact quotient $T/\mathbf Q_v^\times$. Equivalently one can project the actual test by the corresponding unit-torus average. This assertion needs no global nonvanishing.

## The four neighbours at 3

For the second curve $3$ is inert and $G_\eta$ is spherical there, with $a_3(G_\eta)=0$ and central uniformizer value $\chi_{-4}(3)\chi_{73}(3)=-1$. Put $v_j=\operatorname{diag}(1,3^j)K_3$. The unramified torus fixes $v_1$: in its basis the two off-diagonal entries of $\iota(i)$ are units and the reduction is nonsplit. The vertices $v_0,v_2$ are opposite neighbours of $v_1$ and $\iota(i)$ interchanges them, since $3\mid R$. More precisely the second representative differs from $3\iota(i)$ by a right integral unit. The residue directions carry the regular action of $\mathbf F_9^\times/\mathbf F_3^\times$ of order four. The original $\xi_{m,3}$ on those units is the nontrivial quadratic norm character and takes the value $+1$ on $i$.

If $I_j$ denotes the $\xi_m\nu$ component, these identities give $I_2=-\nu_3(i)I_0$. To see the classical coefficient, adelic right translation at $s$ by $\operatorname{diag}(1,s^j)$ gives $s^{j/2}V_{s^j}$ at the original weight one, up to passive unit nebentypus factors. For $9$ they are one. Raising at infinity commutes with all the finite translations. The $3$ polynomial therefore gives $-(1+\nu_3(i))I_0$. When $\nu_3$ has order four this is zero. When $\nu_3$ is the nontrivial quadratic character it cancels the original quadratic character. The projection at any neighbour is then its spherical average on all four neighbours, zero by $a_3=0$. Only $\nu_3=1$ survives this local test. In that case the local quadratic component of the four vectors is nonzero. For instance twist to trivial central character by an unramified unitary character, which scales all four neighbours equally. The spherical kernel between different neighbours is $-1/3$, by the tree Hecke relation and $a_3=0$. Its diagonal is $1$, so the Gram matrix is nonsingular on the three nonconstant characters.

## The actual scalar at 2

Once $\nu_3=1$, the only candidates in either row are $1$ and the unique nontrivial character of $C_4$, namely the genus character $\chi_8\circ N$. It has the latter conductor because it is trivial at $i$ and nontrivial at $1+2i$; the order-four unit quotient at $2$ is generated by these two residues. At $2$ the principal series of $G_\eta$ is the normalized induction of $\mu,\mu\chi_{-4}$, with $\mu$ unramified and $\mu(2)=u_2=\eta(1+i)=+1$ for $\ell=137$, $-1$ for $\ell=73$. This follows since the unramified local $\eta$ extends from the ramified $K_2$ through the norm. The conjugate character has the same value at $1+i$. In the induced model the normalized newvector on $g=\left(\begin{smallmatrix}*&*\\C&D\end{smallmatrix}\right)$ is supported on $C/D\in4\mathbf Z_2$, with value
$$
             |\det g/D^2|_2^{1/2}\,\mu(\det g)\,\chi_{-4,2}(D).
$$
Indeed, factor out the upper triangular matrix with bottom entry $D$ and the lower unipotent matrix with parameter $C/D$. The formula on this coset is right $K_0(4)$-equivariant with the lower-diagonal character. It gives the conductor-two newvector with value $1$ at the identity. The local character $\chi_{-4,2}$ has value $1$ at $2$.

Use $t_z=1+zi$ on $K_2^\times/\mathbf Q_2^\times$; the missing point has measure zero. Haar measure is $c\,dz/|1+z^2|_2$, with $dz(\mathbf Z_2)=1$ and common $c>0$. This follows from the fractional-linear torus action and its derivative. For the translate $g_j=\operatorname{diag}(1,2^j)$, substituting $\iota(t_z)g_j$ gives support $z\in2^j\mathbf Z_2$ for $j=0,1,2$. Indeed $C/D=4h\ell z/(2^j(1-Rz))$; outside the asserted disk the inequality fails, including when $z$ is not integral. On it $D/2^j=1-Rz\equiv1\bmod4$. For the following integrals divide by $c$. At even $z$ the untwisted finite character on $1+zi$ is $+1$ at $z=0\bmod4$ and $-1$ at $z=2\bmod4$, since $-(1+2i)\equiv1\bmod(1+i)^3$. At odd $z$ write $1+zi=(1+i)t$. The primary multipliers of the unit $t$ are $1,i$ for $z=1,3\bmod4$, respectively. With inverse-toric integration these are the two character factors at $t$. The factor at $1+i$ is $\varepsilon_h e^{-\pi i/4}$ times the unramified $\eta^c(1+i)$, where $\varepsilon_1=1,\varepsilon_3=-1$. For this last identity, the unitary primary $\vartheta_{1,2}(1+i)=e^{\pi i/4}$ follows from the principal idele and its archimedean component. Twisting by $\chi_{-3}\circ N$ multiplies it by $-1$ for $h=3$. The exponent $k$ is $1\bmod8$. The remaining $u_2$ from $\mu(Nt_z)$ cancels $\eta^c(1+i)$.

Combining the local newvector and Haar factors gives the following exhaustive table:
$$
\begin{array}{c|ccc}
 &j=0&j=1&j=2\\ \hline
  \nu=1&\varepsilon_h/2&0&1/2\\
  \nu=\chi_8\circ N&1/2&u_2/\sqrt2&1/2 .
\end{array}                                                        \tag{2}
$$
For the second row $\chi_{8,2}(N(1+zi))$ is $+1,-1$ at even $z=0,2\bmod4$ and cancels the untwisted sign. On odd $z=1,3,5,7\bmod8$ its signs are $+,-,-,+$, since $\chi_{8,2}(2)=1$, and the weighted sum vanishes. The $j=1,2$ entries follow by the volumes of $2\mathbf Z_2,4\mathbf Z_2$ and the factor $2^{j/2}u_2^j$ on the support. For $j=0$ the odd-$z$ sum in the first row is $\varepsilon_h(1+i)e^{-\pi i/4}/(2\sqrt2)=\varepsilon_h/2$.

The right translates in (2) must be multiplied by $2^{-j/2}$ for the classical $V$ normalization; the passive character at $\ell$ on $2$ is $+1$. Thus $1-2V_2+2V_4$ at $h=1$ has values $1,0$ on the two rows of (2), respectively. At $h=3$ the operator $-1+2V_4$ also has values $1,0$. This proves that every nontrivial $\nu$ disappears from the complete old test, including its scalar factor $1/2$ in the second curve. Finite Fourier inversion proves (1).

## Differential normalization of the original marked value

In the original model let $\phi_0:E_1\to E_0$ be the original quotient isogeny of degree $4d$, with $\phi_0^*\omega_0=dz$ and the period lattice of $E_0$ equal to $\Omega(\mathbf Z+i\mathbf Z/(4d))$. Passing from $i/(4d)$ to $\tau'$ accounts for the specified additive translation; it does not scale the analytic differential. Keep the fixed prefactor $4\kappa_d/\sqrt{2h}$ of the original operator and $\kappa_0=1/(2\sqrt2\,i)$. Then its Néron-normalized value in (1) is precisely the original
$$
 D^mG_d(E_0,\omega_0)=\kappa_0^{-1}4^m P_d^{(m)}(0)\,\delta^m P_h^{(m)}(0)
$$
with the original embedding used for $\kappa_d$. This statement uses the heat identity from the preceding single-root result and the preceding $n^m$ normalization. Haar projection is linear, so the common fixed scalar is retained on both sides. For a prime-to-level ideal $\mathfrak a$ the compatible quotient isogeny satisfies $\phi_{\mathfrak a}\phi_0=\phi_0^{\sigma_{\mathfrak a}}[\psi_1(\mathfrak a)]$. Normalizing $\phi_{\mathfrak a}^*\omega_{\mathfrak a}=\omega_0$ gives $\omega_{\mathfrak a}=\psi_1(\mathfrak a)^{-1}\omega_0^{\sigma_{\mathfrak a}}$. This records the weight-$k$ factor $\psi_1(\mathfrak a)^k$ when converting a marked evaluation to its Galois conjugate. The angular normalization uses $N(\mathfrak a)^{-m}$ algebraically, or the additional $N(\mathfrak a)^{-1/2}$ unitarily. A fixed scalar outside the field of definition of a chosen Galois element must be retained as a scalar at the original embedding, or conjugated explicitly if one rewrites the summands as Galois conjugates.

## The elliptic factor at the central point

After unitary center normalization the two completed base-change factors are those of $\vartheta_d^k$ and $\vartheta_h^k$. Indeed $\eta^c/\eta=\chi_\ell\circ N$ and $\psi_d=\psi_h(\chi_\ell\circ N)$. If using $\xi_m^{-1}$ in the global period, take the complex conjugate or equivalently invert the unitary characters and interchange conjugate ideals. The complex central numbers are $L_K(\psi_d^k,m+1)$ and $L_K(\psi_h^k,m+1)$. The two original elliptic curves in each pair are visible even though $G_\eta$ has finite Artin image. For $m=0$ the entire toric integral vanishes directly by (1) and the registered identity $P_d(0)=0$. The equality of the single CM value with this full period does not identify its first weight or anticyclotomic derivative with a nonzero class.

Bertolini–Darmon–Prasanna, [*p-adic Rankin L-series and rational points on CM elliptic curves*, Pacific J. Math. 260 (2012), Theorems 1–2 and §3](https://www.math.mcgill.ca/darmon/pub/Articles/Research/52.BDP2/bdp-pjm.pdf), identify a conjugate Katz value with a squared point logarithm under their hypotheses. Theorem 1 assumes a simple central zero. Theorem 2 assumes the odd functional-equation sign, odd CM discriminant and the specified conductor conditions; its point is nonzero exactly in the simple-zero case. Those statements are not applied to this rank-two point. Here the toric family has algebraic weights $(m+1,-m)$, of fixed sum one. In particular it does not pass through a finite-order Artin character of the same $p$-adic weight. A nonvanishing statement for its derivative requires additional arithmetic input on the elliptic factor.
