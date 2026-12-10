# A missing Gross rotation bounds the whole denominator almost linearly in the level

**Proved.** Let $J$ be the invariant of a non-CM elliptic curve over $\mathbf Q$ with an actual nonsplit-normalizer prime $p>37$, $p\equiv3\bmod4$. Put $n=p+1$, and let $b_J$ be the positive denominator of $J$ in lowest terms. For $e=0$ use all the Gross forms of level $p^2$. For $p\equiv3\bmod8$ we may also use $e=1$, the binary-twisted system of level $4p^2$ with exact ring conductor two, separately. Write $\mathcal D_e$ for the common set of orders on the actual marked span in [the class-twist theorem](R2119-one-rotation-order-for-all-ideal-class-twists-of-the-gross-system.md), with the prescribed twist $\delta^e$.

For every $\epsilon>0$, if even **one** divisor $m$ of $n$ other than $4$ is missing from $\mathcal D_e$, then, uniformly in the curve, the actual rotation field, its ramification and $m$,
$$
                         \log b_J\ll_\epsilon p^{1+\epsilon}.          \tag{1}
$$
The estimate is ineffective. The precise finite inequality (6) below has no ineffective constant. Order four is omitted because the quartic type has identically zero projection there. Thus above the bound in (1), every compatible rotation occurs for every one of the indicated forms. In particular all primitive rotations occur, irrespective of $\omega(n)$.

For example, for a fixed $\epsilon>0$ consider $p\equiv3\bmod8$, with two inert in the actual rotation field $K$, projective inertia of order three there, and binary sign unramified at two. If $|D_K|\le p^{1/1000}$ and
$$
             U_{\ne p} S_{\rm odd}\le p^{1/64-\epsilon},
$$
in the notation of [the moving-field theorem](R2119-a-moving-rotation-field-and-exact-cancellation-of-positive-odd-shifted-contacts.md), then (1) holds unconditionally for sufficiently large $p$ by [the positive-power nonvanishing theorem](R2119-positive-powers-for-both-the-moving-field-and-the-missing-rotation-index.md) with $m=n$. This example uses no rank assumption, number of pole primes, or restriction on positive odd shifted contacts beyond the stated conditions. The bound controls the denominator only.

## 1. One cyclotomic integer for all cusps and all ideal classes

Assume there is a pole. In the finite group $G=\mathrm{PGL}_2(\mathbf F_p)$, let $V$ be the quartic cuspidal representation, and $T$ the actual nonsplit torus of order $n$. Denote by $A$ the sum of the projectors onto all $T$-characters of order $m$. Its group-algebra coefficients are rational with denominator dividing $n$, by summing roots of unity over primitive powers. Fix an upper unipotent $U$ with generator $u$ and a primitive $p$-th root $\zeta$. Write
$$
 E_i=\frac1p\sum_{j\bmod p}\zeta^{-ij}u^j,\qquad
 Z_i=pn\,\mathrm{tr}_V(E_i A)\quad(i\in\mathbf F_p^\times).
$$
By the finite cuspidal character formula used in [the individual supercuspidal theorem](R2119-rotation-differences-at-every-individual-supercuspidal-form-including-the-quartic-type.md), the character of $V$ is rational integral. Indeed the two label values appearing on a nonsplit regular element are inverse fourth roots. Also the $E_i$ have rank one and sum to the identity, and $V|_T$ is the regular character minus the two inverse quartic labels. Consequently
$$
  Z_i\in\mathbf Z[\zeta],\quad
  \sigma_r Z_i=Z_{ri}\quad(\sigma_r\zeta=\zeta^r),\qquad
  0< Z_i\le pn                                                    \tag{2}
$$
at the chosen complex embedding. To see strict positivity use a unitary realization. The trace of the product of two orthogonal projectors is nonnegative and here at most one. The sum of the traces is $\operatorname{rank} A>0$, so Galois conjugacy excludes zero. In particular
$$
                   1\le |\operatorname{Norm}Z_1|\le(pn)^{p-1}.       \tag{3}
$$
Changing the cusp changes the unipotent subgroup. Its fixed line can be taken to the original fixed line by $T$, which acts regularly on the projective line. After this conjugation the only possible change of generator is a common scaling of all indices. Thus (2)–(3) can be used for every pole, with no product of different norm bounds.

## 2. Isolating a single first norm

Write $k=\mathbf Q(\sqrt{-p})$. Let $\mathcal R$ consist of the **distinct** odd integers $a$ in $[\sqrt p/10,\sqrt p/5]$ that are norms of primitive integral ideals of $k$ (meaning not divisible by any rational integer greater than one). Choose one such ideal $\mathfrak a$ per integer. If an integral ideal $\mathfrak b$ in the same ordinary class has norm $j$ with $aj<p/4$, then $\mathfrak b\bar{\mathfrak a}$ has a generator of norm $aj$ which must be a rational integer, since a nonreal element has imaginary part of absolute value at least $\sqrt p/2$. Thus $\mathfrak b$ is a positive rational multiple of $\mathfrak a$ and primitivity makes the multiple an integer. As $4a^2<p/4$, the only ideal in this class of norm strictly less than $4a$ is $\mathfrak a$.

At $e=0$ use the canonical character $\phi$ of $k$. At $e=1$ fix one exact-conductor-two ring class character $\lambda_0$ and start with $\phi\lambda_0$ instead. Denote the starting character by $\rho$. In both cases twist by **all ordinary class characters** $\lambda$. These are among the forms of the statement. Take their normalized theta series with coefficients $a_j(\lambda)$, and use Fourier inversion on the ordinary class of $\mathfrak a$:
$$
  b_j=\frac1{h(k)}\sum_\lambda\lambda(\mathfrak a)^{-1}a_j(\lambda).
$$
These are sums of the algebraic integers $\rho(\mathfrak b)$ on that ordinary class with norm $j$, omitting conductor primes. We obtain
$$
              b_a=\rho(\mathfrak a),\qquad
              b_j=0\quad(1\le j<4a,\ j\ne a).                      \tag{4}
$$
The value $b_a$ is a unit above every pole prime $q$, since $q\ge2p-1>a$ and $\rho(\mathfrak a)\overline{\rho(\mathfrak a)}=a$. All averaging denominators are also units there by $h(k)<p$.

## 3. Using the gap in the abelian logarithm

Fix a pole $q$ and a local embedding, normalized by $v_q(q)=1$. Put $N=2^e p$ and use the actual marking and the cusp into which it specializes, as in [the leading-functional argument, §§1–2](R2119-a-full-rotation-difference-set-for-each-individual-principal-or-steinberg-form-at-one-original-pole.md). Take coordinates making this the standard cusp, and let $z$ be its Tate parameter of width $N$ evaluated at the point. Then
$$
                 u_q=v_q(z)=-v_q(J)/N\ge1/2.
$$
Take the local generator $u$ at $p$ and the corresponding primitive root $\zeta$ so the coefficient of $z^{j-1}dz$ has $U$-index $j\bmod p$. The binary sign at width $2p$ causes no difficulty: the translation in the $p$-factor can be taken trivial modulo two.

Here we need to use the **same** coefficient functionals on distinct Hecke systems. For each form take the vector $v_\lambda$ obtained by the two cyclic steps of the leading-functional argument, so that its expansion on the chosen component is $\sum_j a_j(\lambda)z^{j-1}dz$. It is fixed by the diagonal split torus at $p$, since the two marked cyclic directions are unchanged by diagonal rescaling. This fixed line in the finite type is unique: the diagonal torus permutes the nontrivial $U$-lines simply transitively. Consequently there is a unique intertwining identification of the copies of $V$ sending the chosen vector to the chosen vector. We use $v$ for that vector in the common model.

For $p\nmid j$ the $j$-th coefficient functional on this model equals $a_j(\lambda)w_j$ where $w_j E_j=w_j$ and $w_j(v)=1$. Indeed the row in question lies on the one-dimensional eigenspace and $E_jv\ne0$ by diagonal invariance. For $p\mid j$ the coefficient vanishes throughout. All the normalized $w_j$ are integral on the lattice spanned by the translates of $v$. To see this start with $w_1$, integral by the normalized integral cusp expansion and its translates on the good model, and use the diagonal torus to move index 1 to any nonzero index. In fact $w_j$ depends only on $j\bmod p$. These observations prevent different normalization factors in (4) after applying any fixed group-algebra operator.

Suppose $m$ is missing. By the class-twist theorem it is missing for every form in this Fourier inversion. The actual marked point, centered by its component average, has zero $A$-projection on each such system. As in the leading-functional argument one may subtract the cusp inside the logarithm, and the binary orientation is accounted for by the prescribed twist. Evaluating on the differential given by $A E_a v$ is legitimate since $A$ is invariant under inversion. The logarithm therefore gives, after (4),
$$
                  0=\sum_{\substack{j\ge1\\p\nmid j}}
                      b_j w_j(AE_a v)\frac{z^j}j.
$$
All $w_j(AE_a v)$ are integral at $q$ since $q\nmid pn$. Because $E_a=(E_a v)w_a$ as a rank-one operator, the coefficient $w_a(AE_a v)$ equals $\mathrm{tr}(E_a A)$. On dividing by $z^a$ all terms with $j\ge4a$ have valuation at least
$$
             (j-a)u_q-v_q(j)\ \ge\ 2a u_q.
$$
Indeed $v_q(j)\le j/(q-1)$ and $j-3a\ge j/4$. Hence
$$
                       v_q(Z_{r_q a})\ge 2a u_q
                                     \qquad (a\in\mathcal R)         \tag{5}
$$
for one common scaling $r_q\in\mathbf F_p^\times$ by §1. For a fixed $q$ these indices are distinct. Since all the other conjugates are integral, the product formula (3) now gives the finite assertion
$$
 \boxed{\qquad
  2\left(\sum_{a\in\mathcal R} a\right)\log b_J
                \ \le\ 2^e p(p-1)\log(p(p+1)).
       \qquad}                                                      \tag{6}
$$
In this calculation the valuation of the norm is the sum over **all embeddings** in the fixed local algebraic closure. Distinct embeddings need not give distinct primes. No residue degree is divided out.

## 4. Counting distinct headings

We include the estimate since a class number lower bound alone does not put reduced norms in the required interval. Write $\chi=\chi_{-p}$. For $Y$ between $p^{.43}$ and $\sqrt p$ the count of odd-norm integral ideals up to $Y$ is
$$
 \frac Y2(1-\chi(2)/2)L(1,\chi)+O(Yp^{-1/3000}).
$$
Indeed sum $1*\chi$ on odd integers. For the $\chi$ variable at most $p^{.34}$ the inner odd count has total rounding error $O(p^{.34})$. The omitted tail of the main series saves $O(p^{-1/2000}\log p)$ relatively to the factor $Y$, by dyadic summation using the **rational** estimate (2) in §2 of the positive-power theorem with $B=1$ and its large-argument estimate. That estimate uses only the nontrivial quadratic character modulo $p$, valid also for $p\equiv7\bmod8$. In the remaining convolution reverse the summation, applying the same cancellation above $p^{.34}$ and summing the harmonic weights of the other variable. This proves the assertion.

Remove rational integer divisors of ideals by Möbius inversion on odd squares. For either endpoint of our interval we may restrict the square roots to at most $p^{.02}$, since the remaining count by the divisor bound is $O(\sqrt p\,p^{-.02}\log p)$. Within that range the arguments still exceed $p^{.43}$ for large $p$. The new main term acquires the positive constant $\prod_{\ell>2}(1-\ell^{-2})$ over primes, with truncation error $O(\sqrt p\,p^{-.02}\log p)$. Thus there are $\gg\sqrt p\,L(1,\chi)$ primitive ideals in the interval, by Siegel's theorem. A norm occurs at most $\tau(a)=p^{o(1)}$ times, giving
$$
               |\mathcal R|\gg_\epsilon p^{1/2-\epsilon},
           \qquad \sum_{a\in\mathcal R} a\gg_\epsilon p^{1-\epsilon}.
$$
Together with (6) this proves (1) for sufficiently large $p$, as usual with a decrease of $\epsilon$. For a fixed smaller prime one can use the principal class and $a=1$ alone in §§2–3: $4<p/4$, and the same gap argument applies whether or not 1 lies in the displayed interval. This covers every $p>37$ after enlarging the constant.

In particular if even one permissible order is absent, the total number of pole primes, counted with weights $-v_q(J)/p$, is $O_\epsilon(p^\epsilon)$, by $q\ge2p-1$. This allows a single shallow pole, and does not exclude an integral invariant.
