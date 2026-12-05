# R23. Actual angular Hecke correlations and energy in the original order-$p$ quotient

**Proved intermediate result.** This is an upper bound on the specified complex spectral mass, and a conditional lower bound for a full-packet fourth primitive. The original quadratic augmentation coefficient remains uncontrolled.

Use the integral $219$-vector and the same definite Shimura set as [#85 R16](https://github.com/Rogerhu12/math-research-public/blob/297147a22f3252f797241b8091c5ca572d2875ed/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R16-fixed-definite-integer-square-and-full-angular-energy.md). Let $Q\equiv1\bmod8$ be prime, $Q\nmid2\cdot219$, $G_Q'=\mathbf F_Q^\times/\mu_4$, $N_Q=(Q-1)/4$. We keep the old toric places $2,3,73$ and the original rational integral normalization. For an odd $p\mid N_Q$ let $e:G_Q'\to C_p$ be the cyclic quotient. All norms of group-ring coefficient vectors use counting measure. Define the probability distribution on $\widehat G_Q'$
$$
 \mu_Q(\chi)=\frac{|\Theta_Q(\chi)|^2}
  {N_Q\sum_{g\in G_Q'}|\Theta_Q(g)|^2}.
$$
Use sufficiently large $Q$, so its denominator is positive. The numerator denotes character evaluation, the denominator uses the coefficients. Our main estimate is
$$
 \mu_Q(\widehat C_p)=\frac p{N_Q}\,
     \frac{\|e_*\Theta_Q\|_2^2}{\|\Theta_Q\|_2^2}
 \ \ll_t\ (p/\log Q)^t+Q^{-1/4}                                \tag{1}
$$
for every fixed positive integer $t$, uniformly for $p\le c_t\log Q$. Constants depend also on a fixed choice of $t$ good split Gaussian prime angles below and on the old data. In particular the relative energy carried by these **specified** characters on a fixed-$p$ ray is $O_{p,t}((\log Q)^{-t})$. This upper bound does not rule out a nonzero original quadratic coefficient: the latter is an integral congruence on the unnormalized projection. There is also a lower bound on the size of a fourth antiderivative in a fixed actual angle, given below.

## The finite vectors and their translated pairings

Write $B=(-1,-1)_{\mathbf Q}$, $K=\mathbf Q(i)$, $\tau=\chi_{-219}\circ{\rm N}_{K/\mathbf Q}$. R16 constructs one integer-valued function $\Phi$ in the transfer of $\pi_1=\pi_{E_1}$, and its fixed translate-sum $V(x)=\sum_{s\in U_{219}}\tau_{219}(s)\Phi(xs g_{219})$. This uses the original nonsplit conductor-three neighbor and the off-apartment split conductor-73 neighbor. $V$ is spherical at all remaining odd good primes and transforms by the prescribed old compact torus characters. For $u\in\mathbf F_Q^\times$ let $x_u=t_u g_Q$, where $t_u$ is a split diagonal unit with ratio $u$ and $g_Q$ moves the base vertex to the marked off-apartment neighbor. These are the $Q-1$ nonaxis neighbors. R16's actual class sum, including its size-two global Gaussian-unit divisor, gives
$$
                  \Theta_Q([u])=2V(x_u).
$$
Its two omitted axis neighbors are denoted $x_\pm$. In particular $\sum_g\Theta_Q(g)^2=\sum_u V(x_u)^2=a(Q+1)+O_V(\sqrt Q)$ with the same $a>0$ as R16. No new square root or varying coefficient scale occurs.

Fix distinct split rational primes $\ell_1,\ldots,\ell_t$ outside the old level, take once and for all $h_i\in\mathbf Z[i]$ with norm $\ell_i$, and exclude $Q=\ell_i$. Write $\alpha_i$ for the image in $G_Q'$ of $h_i/\bar h_i$ at the first split place of $Q$. For $\mathbf j\in\mathbf Z^t$ put $h=\prod h_i^{j_i}$, $\alpha^\mathbf j=\prod\alpha_i^{j_i}$, $\epsilon_i=\chi_{-219}(\ell_i)$, and
$$
 I(\mathbf j)=\prod_{j_i\ne0}(\ell_i+1)\ell_i^{|j_i|-1}.
$$
For each $\ell_i$ define the real sequence $\phi_{i,0}=1,\ \phi_{i,1}=a_{\ell_i}(E_1)/(\ell_i+1)$ with $\ell_i\phi_{i,n+1}=a_{\ell_i}(E_1)\phi_{i,n}-\phi_{i,n-1}$ for $n\ge1$. The uniform moment estimate is
$$
 \sum_{\chi}\mu_Q(\chi)\prod_i\chi(\alpha_i)^{j_i}
 =\prod_i\epsilon_i^{j_i}\phi_{i,|j_i|}
       +O_V\big(\sqrt{I(\mathbf j)/Q}+Q^{-1}\big).               \tag{2}
$$

Indeed the numerator of the normalized coefficient correlation, before dividing by the diagonal coefficient energy, is
$\sum_{g}\Theta_Q(g)\Theta_Q(\alpha^{\mathbf j}g)=\sum_{u} V(x_u)V(x_{\alpha^{\mathbf j}u})$, by the four lifts of each $[u]$. Parseval gives exactly the left side of (2) after division. Changing all signs of the exponents merely reindexes this real autocorrelation. In $x_{\alpha^{\mathbf j}u}$ one can use $h_Qt_u g_Q$ up to center and the stabilizer of the neighbor. Multiplication on the left by $h^{-1}\in B^\times(\mathbf Q)$ rewrites its value as $V_h(x_u)$ for a **fixed away-from-$Q$** right translate $V_h$: translate $V$ by $h_v^{-1}$ at the other finite places. The archimedean vector is trivial. At good places other than the $\ell_i$, these components are integral up to center and spherical. The old-place product of character scalars is $\prod_i\epsilon_i^{j_i}$: the principal idele has $\tau(h)=1$, and the split $\ell_i$-contributions are $\chi_{-219}(\ell_i)^{j_i}$. These scalars are real signs. At $\ell_i$ the translate of the spherical vector is at tree distance $|j_i|$; taking the spherical inner product gives exactly $\phi_{i,|j_i|}$ by the unnormalized adjacency eigen-equation and its tree recurrence.

Set $W_h=V V_h$ pointwise in the real realization. Its sum on the nonaxis neighbors is
$$
            (T_Q W_h)(1)-W_h(x_+)-W_h(x_-),                       \tag{3}
$$
where $T_Q$ is the full, unnormalized adjacency. Both omitted terms are bounded by $\|V\|_\infty^2$, uniformly in $\mathbf j$. Use invariant probability measure on the fixed central quaternion quotient and its finite-level quotients. The old level may be intersected with its conjugate at each $\ell_i$ to make $W_h$ invariant. Its total index in the old level is $I(\mathbf j)$, since ${\rm PGL}_2(\mathbf Z_{\ell_i})$ acts transitively on the sphere of that distance and the stabilizer is exactly the intersection. The mass of the identity class at this refined level is at least its old mass divided by $I(\mathbf j)$: the compact volume is divided by the index and the rational stabilizer can only shrink. Hence identity evaluation on the refined space has norm $O_V(\sqrt{I(\mathbf j)})$. Also $\|W_h\|_2\le\|V\|_\infty\|V_h\|_2=\|V\|_\infty\|V\|_2$. The cuspidal part of $T_Q$ on the whole refined level, including new vectors, has norm at most $2\sqrt Q$ by weight-two Jacquet–Langlands and Ramanujan at the good $Q$, precisely the input in R16. This bounds the cuspidal remainder of (3) by $O_V(\sqrt{QI(\mathbf j)})$.

The noncuspidal part is the space of norm characters from the finite class quotient. With trivial center they are quadratic or trivial, each of norm one in probability measure. The inner product of $W_h$ with such a character is a pairing of $V_h$ against the corresponding twist of $V$. Orthogonality of inequivalent irreducible automorphic representations kills it unless the character is a self-twist of $\pi_1$; as in R16 these are $1,\chi_{-4}$ at most. Both already factor through the original quotient whenever they occur: the refinement at each split $\ell_i$ still contains diagonal unit matrices of every unit determinant, and the other levels are fixed. Alternatively $\chi_{-4,\ell_i}$ is trivial at every such split place. For each surviving norm character the pairing is its pairing with $V^2$ times $\prod_i\epsilon_i^{j_i}\phi_{i,|j_i|}$: both representations have the same fixed spherical line at the indicated $\ell_i$, so project the translated vector back to that line locally, one factor at a time. The characters have value one at the identity and at the split $Q$. Their total in (3) is therefore exactly $a(Q+1)\prod_i\epsilon_i^{j_i}\phi_{i,|j_i|}$. Division by the original diagonal energy and $|\phi_{i,n}|\le1$ prove (2).

## The spectral density and the projected mass

Writing $z_i=\chi(\alpha_i)$, the limiting measure in (2) is the product of the following densities relative to unit Haar probability on the circles:
$$
 P_i(z)=
 \frac{\ell_i-1}{\ell_i+1}\,
 \frac{(\ell_i+1)^2-a_{\ell_i}^2}
      {\ell_i^2\big|1-\epsilon_i a_{\ell_i} z/\ell_i+z^2/\ell_i\big|^2}.
                                                                    \tag{4}
$$
In fact the positive-index generating series, including index zero before inserting the sign, is $(1-a_\ell z/(\ell(\ell+1)))/(1-a_\ell z/\ell+z^2/\ell)$. Add its complex conjugate on the circle, subtract one, and replace $z$ by $\epsilon_i z$. The roots in the recurrence give absolute summability, using $|a_\ell|\le2\sqrt\ell$, including the double-root bound $O_\ell((n+1)\ell^{-n/2})$. Formula (4) is bounded above and strictly bounded below on the entire circle. This proves the claimed product measure and supplies explicit upper and lower bounds for any fixed collection of angles.

For $L\ge1$ put $K_L(z)=|L^{-1}\sum_{k=0}^{L-1}z^k|^2$. It is nonnegative, equals one at 1, has Haar integral $1/L$, and has nonnegative Fourier coefficients of total sum one. Use the product window $\prod_i K_L(z_i^p)$. It equals one at every character factoring through $C_p$. Each exponent in its Fourier expansion has $|j_i|\le p(L-1)$ and the Fourier $\ell^1$-norm is one. Its integral against (4) is $O_t(L^{-t})$, since each density is bounded and $z\mapsto z^p$ preserves Haar probability. Thus
$$
 \mu_Q(\widehat C_p)\ll_t L^{-t}
       +Q^{-1/2}\Big(\prod_i (1+1/\ell_i)\ell_i^{p(L-1)}\Big)^{1/2}
       +Q^{-1}.
$$
Taking $L=1+\lfloor(\log Q)/(2p\sum_i\log\ell_i)\rfloor$ gives (1), with the nontrivial range $p\le c_t\log Q$. The initial equality in (1) is Parseval on $C_p$ and on $G_Q'$. For $Q\le p^C$ with fixed $C$ and $p\to\infty$, the permitted nonconstant moments do not reach exponents $p$. The proof gives no lower bound for $e_*\Theta_Q$ in that range.

For one fixed angle there is a separate lower bound. If $\Theta_Q=(1-[\alpha])^4 v_Q$ on the **full** $G_Q'$, with any complex coefficient vector $v_Q$, then
$$
          \|v_Q\|_2\gg_{V,\ell}(\log Q)^{7/2}\|\Theta_Q\|_2.      \tag{5}
$$
Use the window $K_L(z)^4$, of Fourier degree $4(L-1)$ and Fourier $\ell^1$-norm one, with $L$ a sufficiently small fixed positive multiple of $\log Q$, rounded down. Its Haar integral is $\gg1/L$, by the arc $|\arg z|\le1/(2L)$. Formula (4) gives the same lower bound for its limiting integral, and (2) has error $O(Q^{-1/4})$ with this choice. For every $z$ one has $|1-z|^8 K_L(z)^4\le 2^8/L^8$ by the geometric-sum identity. Applying Parseval to the assumed fourth difference proves (5). It excludes a uniformly bounded fourth primitive in the fixed rational Gaussian direction on the full packet. Failure of the original $p$-test asks for an integral augmentation condition **on its quotient**, and makes no such archimedean assumption on a primitive.

The original regular-ray criterion in R16 separates augmentation depth two from depth at least four after projection. Neither a positive mass on a fixed open angular box nor the upper bound (1) controls that depth. Also, the auxiliary $Q$ here is Gaussian split; the $C_q$ of [this session's R6](R6-fractional-moments-and-vanishing-primary-counting-exponent.md) is the actual absolute cycle for Gaussian-inert $q$. No lower bound for its fractional moment follows from (1)–(5).
