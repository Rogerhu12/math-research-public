# Integrality from the matched cubic eigenspaces of the original twist when $p\equiv8\bmod9$

Let $p>37,\ 9\mid p+1$, and suppose an original rational elliptic curve has full nonsplit normalizer at $p$, full Cartan inertia there, and potentially supersingular defect $3$ or $6$. We use the original $K$, the normalizer quadratic field, and write $D=|\mathrm{disc}(K)|$, $n=p+1$, $R=\mathbb F_{p^2}^\times/\mathbb F_p^\times$. Fix a generator $\Theta$ of the complex character group of $R$. With the actual fundamental-character orientation write $B$ for the own tame exponent on $R$. For $s\equiv1\bmod3$ put

$$
                 \theta_s=\Theta^s,\qquad
                 \varphi_s=\theta_s^{B^{-1}},\qquad
                 \Xi_s=\varphi_s\circ(\rho_{E,p}|_{G_K}). \tag{1}

$$
When $p\equiv17\bmod36$, take just the even $s\equiv1\bmod3$; when $p\equiv35\bmod36$, take all $s\equiv1\bmod3$, in both cases modulo $n$. Let $a_s$ be the exact prime-to-$p$ ring conductor of $\Xi_s$.

**Theorem.** Suppose for each of the indicated $s$ at least one normalized weight-two newform of trivial character and level $p^2$, of regular finite type $\{\theta_s,\theta_s^{-1}\}$, has $L(1/2,\pi_{f,K}\otimes\Xi_s)\ne0$. Then the actual rational $j(E)$ is an integer. The central-value hypotheses hold unconditionally if each of the conductors that occurs passes either of the two explicit tests (1) of [the full-inertia rank-zero theorem](R2119-a-rank-zero-quotient-on-the-full-cartan-inertia-twist-using-only-the-matching-additive-primes.md), with $a=a_s$ and with $a_D$ taken literally in its error test. In particular $p\ge D\max_s a_s^2$ suffices.

For $p\equiv17\bmod36$ all $a_s$ are the same $a_3$, detecting *only* projective order-three inertia over $K$ away from $p$. No size restriction on the opposite-type conductor or true denominator occurs in these sufficient hypotheses. In this congruence class, the size-free conductor families of [the fixed CM-order prime replacement theorem](R2119-replacing-every-prime-of-a-fixed-cm-order-by-arbitrarily-large-primes-at-full-cartan-inertia.md) also give $j(E)\in\mathbb Z$ for all their tuples, even before removal of its computable finite exceptional conductor list. For $p\equiv35\bmod36$ the possible $a_s$'s are $a_3$ and $a_2a_3$, where $a_2$ detects order-two inertia over $K$. If $a_2=1$, the same simultaneous prime-replacement corollary applies. These conclusions do not exclude the remaining integral $j$'s or prove a bound on the unrestricted $p$.

## 1. The original rank-zero quotients force equations at one common cusp

The full-inertia calculation cited above gives $B\equiv1+b n/3\bmod n,\ 3\nmid b$ and $(B,n)=1$. Since $9\mid n$, $B\equiv B^{-1}\equiv1\bmod3$ and $B^{-1}-1$ has additive order 3 in $\mathbb Z/n$. For all $s\equiv1\bmod3$, the ratio

$$
                           \eta=\varphi_s/\theta_s

$$
is the same primitive order-three character. Each $\theta_s$ has order at least $3^{v_3(n)}\ge9$. Thus $\varphi_s\ne\theta_s^{\pm1}$: equality with the inverse would imply order at most 6. These are therefore genuine finite cuspidal pairing lines, not the two missing parameters in $R_{\theta_s}|_C$. All types are non-CM. The transfer, complete $p$-local toric matching, rational Hecke/normalizer projection and KLZ proof in the cited theorem apply with the same proofs since the order is $>4$, the full projective character is present, and the local equality is exact. At each $q\ne p$ the projective inertia over $K$ has order $1,2$, or $3$. Each $\varphi_s$ is faithful on the order-three subgroup; it is nontrivial on the order-two subgroup precisely when $s$ is odd. Inertia characters of a fixed order differ by a prime-to-order power there, so their conductors on that subgroup coincide. The disjoint supports give $a_s=a_3$ or $a_2a_3$ as claimed. Pi and R213's estimates in the full-inertia theorem use only the matched regular pair and the exact conductor; the $u_a$ factor permits the extra units at $a=1$.

For the prime-replacement assertion in the cases where only $a_3$ is used, the proof there constructs its Chebotarev sets using the full integral refined Brandt module and *all* characters of $\mathrm{Pic}(\mathcal O_p)$. For every required $s$, the prime-to-three part of $\Xi_s^{-1}$ factors through this same group since its entire prime-to-$p$ ramification has order three. Its ring-class toric divisor therefore has nonzero reduction under that proof, at the same replaced conductor. No assertion about a model of its rank over an extension or a simultaneous same $f$ is needed.

Suppose $\ell$ divides the reduced denominator of $j(E)$. The Tate and nonsplit-normalizer conditions give $\ell\equiv\pm1\bmod p,\ \ell>p+1$ and projectively scalar inertia at $\ell$, so the actual full-level twist is unramified and has good reduction there. Use one actual pairing component, its cusp of specialization, its bound primitive additive character $\Psi$ and frequency $a\in\mathbb F_p^\times$, and one sufficiently large coefficient residue field of characteristic $\ell$. All roots of unity of order dividing $6pn$ retain their orders. Write $v_b$, $b\in\mathbb F_p^\times$, for the genuine integral full-level Whittaker vectors of the corresponding $f$, restricted after projecting to the $\varphi_s$ line. [R181 §4](R181-all-cuspidal-orders-integral-rows-and-the-order-four-cm-boundary.md) constructs these via a normalized $X_0(p^2)$-differential pulled back to full level and Fourier projectors of denominators $p,n$; the argument applies to any regular occurring pair. The vectors lie on the actual optimal quotient as integral pullbacks by [R169 §§4–6](R169-cuspidal-whittaker-lattices-and-the-specified-cusp-row.md) and R72's good unramified cotangent exactness. Only this inclusion is needed. Its rational points are finite by the preceding paragraph. An integral pullback with nonzero evaluation at this cusp would make the quotient formally immersive there. Indeed the projected difference of the original point and cusp is torsion: use a rational total cusp divisor and Manin–Drinfeld for the difference of cusps, together with rank zero for the rational quotient. Its reduction is zero, so it is zero by torsion injection over the unramified field of the cusp (or an extension of ramification at most two, still $<\ell-1$). Formal immersion would then identify the original point with the cusp, impossible. All the indicated evaluations must vanish **at this same fixed cusp**.

## 2. The complete nontrivial order-three Mellin component

Use the simultaneous coordinates of [R174 §§2–4](R174-cuspidal-norm-kernel-and-cubic-fourier-functions.md): $k=\mathbb F_p(\tau)$, $\tau^2=z$ nonsquare, $c_t=[t+\tau]\in R$ for $t\in\mathbb F_p$, and $c_\infty=1$. Set

$$
 S(y)=\sum_{t\in\mathbb F_p}\eta(c_t)^{-1}\Psi(ty),\qquad
 F(w)=\Psi(-\mathrm{Tr}(\tau w))S\bigl(N(w-a)/a\bigr),\qquad
 G(w)=F(w)-p\,1_{w=a}.

$$
With $b\ne0$ the zero Whittaker row is exactly

$$
                     \sum_{Nw=ab}\theta_s(w)\,G(w)=0. \tag{2}

$$
In fact the finite Weyl kernel is $-p^{-1}\sum_{N\beta=ab}\theta_s(\beta)\Psi(-\mathrm{Tr}\beta)$. In the Bruhat expression for $c_t$ replace $\beta$ by $(t+\tau)w$; its Cartan weight cancels to $\theta_s(w)\eta(c_t)^{-1}$, leaving $a+b-\mathrm{Tr}(w)=N(w-a)/a$. The identity coset contributes $p1_{a=b}$ and $\theta_s(a)=1$. This proves (2) with exactly the displayed signs in the fixed residue field.

Let $U=\ker(N:k^\times\to\mathbb F_p^\times)$, and choose $z_0\in U$ of order three. On $U/\{\pm1\}$ the character $\Theta$ is faithful: for a generator $g$ of $k^\times$, $\Theta(g^{p-1})=\Theta(g)^{-2}$ has order $n/2$. Thus $\tau_0=\Theta(z_0)$ has order 3. When $s$ ranges as specified, the restrictions $\theta_s|_U$ are *all* characters of $U/\{\pm1\}$ with value $\tau_0$ on $z_0$. If $n/2$ is odd, $s$ and $s+n/2$ have opposite parity and the same residue mod 3, so one may use just the even lift. For each norm shell (2) gives every Fourier coefficient of the indicated component. Multiply by the inverse of one fixed character in the component, or sum the orthogonality relations on $U/(\{\pm1\}\langle z_0\rangle)$; this yields, for every nonzero $w$,

$$
        \sum_{j=0}^2\tau_0^j\big[G(wz_0^j)+G(-wz_0^j)\big]=0. \tag{3}

$$
The norm-shell representative contributes a nonzero common character factor to each instance of (2). Formula (3) holds also for $w=0$ because $\sum_j\tau_0^j=0$.

## 3. The order-three rotation in the finite Weil representation

Use the matrices of [R177 §§2–3](R177-weil-parity-obstruction-and-complete-cuspidal-row-ideals.md). On a basis $e_j$, $j\in\mathbb F_p$, let $X_0e_j=e_{j+1}$, $Y_0e_j=\Psi(-4zj/a)e_j$, $D_{x+y\tau}=\Psi(-2zxy/a)X_0^xY_0^y$. They satisfy $D_vD_w=\Psi(\omega(v,w))D_{v+w}$, $\omega(v,w)=-\mathrm{Tr}(\tau v\bar w)/a$, and form a basis of the matrix algebra by trace orthogonality. Put $R_0e_j=e_{-j}$ and

$$
 K_1=I,\qquad K_{c_t}=-p^{-1}\sum_{v\in k}\Psi(tNv/a)\,D_v .

$$
These form a genuine representation of $R$; the quadratic Gauss sum giving the multiplication is R177 (177.8–9). Its trace is $p$ at the identity and $-1$ elsewhere; $K_{c_0}=-R_0$ for the order-two element $c_0$. Also

$$
 K_cD_vK_c^{-1}=D_{(\bar c/c)v}.

$$
Indeed on $K_{c_t}D_v$ the coefficient of $D_w$ is $-p^{-1}\Psi((tNw+tNv-\mathrm{Tr}((t+\tau)w\bar v))/a)$; the same coefficient on $D_{\kappa v}K_{c_t}$ replaces $t+\tau$ by $(t-\tau)\bar\kappa$, giving the asserted $\kappa$. The map $R\to U,\ c\mapsto\bar c/c$ is an isomorphism. Choose $c_*$ with image $z_0$, so $c_*$ has order three.

Put

$$
  P_\eta=\frac1n\sum_{c\in R}\eta(c)^{-1}K_c,\qquad
  Q=\sum_{j=0}^2\tau_0^{-j}\big(D_{az_0^j}+D_{-az_0^j}\big).

$$
Expanding $P_\eta Q$ by the displayed $K_{c_t}$ formula gives its coefficient at $D_w$ as

$$
             -\frac1{pn}\sum_{j=0}^2
                  \tau_0^j\bigl[G(w z_0^j)+G(-wz_0^j)\bigr].

$$
For the nonidentity $c_t$ this uses $N(w-a\kappa)=N(w\bar\kappa-a)$ and the phase $-\mathrm{Tr}(\tau w\bar\kappa)$ with $\kappa=\pm z_0^j$; reindex $j\mapsto-j$. The identity contributes the subtracted delta masses. Thus (3) implies $P_\eta Q=0$.

The projector $P_\eta$ has rank one by the character just computed ($\mathrm{reg}_R-1$), with odd row space for $R_0$ since $\eta(c_0)=1$. Its row space is fixed by $K_{c_*}$: the order-three element is in the kernel of any order-three character when $9\mid n$. The ranks of all these character subspaces retain their characteristic-zero values since the idempotents have unit denominators in the valuation ring above $\ell$.

On the odd row space for $R_0$, the three $K_{c_*}$-eigenspaces have dimensions

$$
         d-1,\ d,\ d,\qquad d=n/6, \tag{4}

$$
in the order trivial, then the two nontrivial cube roots. Indeed the odd row space is the sum of the even-exponent $R$-characters since $K_{c_0}=-R_0$, and only the trivial character is missing from the full representation. Exactly $d$ even-exponent characters take each prescribed value at $c_*$ before that single omission. By conjugation of the $D$'s, $K_{c_*}QK_{c_*}^{-1}=\tau_0 Q$. Right multiplication by $Q$ therefore shifts these three left row-character spaces cyclically by a nontrivial character, while preserving odd parity. The nontrivial space that maps into the smaller trivial space already has a left kernel of dimension at least one.

## 4. The odd left kernel is already exhausted

Set $v=a,\ w=az_0,\ X=D_v,\ Y=D_w,\ \gamma=\Psi(\omega(v,w))$ of order $p$, since $z_0\notin\mathbb F_p$. We have $XY=\gamma^2YX,\ z_0^2+z_0+1=0$. In the basis $f_j=Y^jf_0,\ f_0=\sum_i e_i$, one has $Xf_j=\gamma^{2j}f_j,\ R_0 f_j=f_{-j}$. The three pairs in $Q$ give

$$
 Q=X+X^{-1}
   +\beta(Y+Y^{-1})
   +\delta\gamma^{-1}(XY+X^{-1}Y^{-1}),
 \qquad \beta=\tau_0^{-1},\quad\delta=\tau_0^{-2}.

$$
Thus in $Q f_j$ the coefficients at $f_{j+1},f_{j-1}$ are
$\beta+\delta\gamma^{2j+1}$, $\beta+\delta\gamma^{-2j+1}$, respectively. Neither vanishes: $-\beta/\delta$ has order 6, whereas $\gamma$ has order $p$. A left kernel vector consequently satisfies a nonsingular second-order recurrence. Oddness forces its zeroth coordinate zero and $r_{-j}=-r_j$; all entries are determined by $r_1$. The odd left kernel therefore has dimension at most one. By (4) its sole possible line is in a *nontrivial* $K_{c_*}$-character. But $P_\eta Q=0$ would supply an odd nonzero row in the *trivial* one. This contradiction excludes the purported denominator prime and completes the proof.
