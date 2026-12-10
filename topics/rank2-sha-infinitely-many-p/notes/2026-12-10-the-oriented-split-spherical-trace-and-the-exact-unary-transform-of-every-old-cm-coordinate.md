# The oriented split spherical trace and the exact unary transform of every old CM coordinate

Use $\mathcal O=\mathbf Z[\omega]$, $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$, $d=90$ and $\chi=\chi_{-3}$. Write $\mathcal H=H^0(E_1,\mathcal O(d[O]))$ in the same rigidified unitary frames and $e$ for evaluation at $O$. We determine the exact two oriented terms in the spherical covector at a split prime. This identifies all 108 old coordinates of [the principal-character family](2026-12-10-all-principal-characters-of-the-original-theta-pair-in-one-fixed-tame-cm-space.md) as transforms of its coordinate at one. Both tensor factors use the same unary transform. We keep the orientation even when the two old residues coincide.

## The finite unary representation

For $Nt=1$, $t\in K$, let $T_t$ be the normalized unary correspondence
$$
 (T_t v)(z)=[\mathcal O:\mathcal O_t]^{-1/2}
       \sum_{u\bmod\mathcal O_t}
             \exp(-\pi i d[u,z])\,v(t(z+u)),\qquad
 \mathcal O_t=\mathcal O\cap t^{-1}\mathcal O .
$$
The brackets denote integral oriented area. The correspondences compose exactly for coprime indices by the common-representative calculation for the [rigidified graph operators](2026-12-10-the-bounded-old-matrix-alphabet-at-all-depths-and-the-first-integral-moment-of-the-single-original-theta-coordinate.md). For each unit residue $b\bmod180\mathcal O$ take a degree-one prime generator $\xi\equiv b$ of norm prime to $180$. Define
$$
                  W(b)=\frac{\xi}{\sqrt{N\xi}}\,T_{\xi/\bar\xi}.    \tag{1}
$$
This is a genuine unitary representation of $(\mathcal O/180)^\times$. On rational unit residues $u$ it acts by $\chi(u)I$. For $\epsilon\in\mu_6$, $W(\epsilon)=\epsilon U_{\epsilon^2}$, with $U_v f(z)=f(vz)$ for a lattice automorphism.

Here is a trace calculation fixing the phase in (1). Allow any $v\in\mathcal O$ with $(v,\bar v)=1$, $Nv$ prime to $180$, and $m=v+\bar v$ a unit at $2,3,5$. For $t=-v/\bar v$ one has $\mathcal O_t=\bar v\mathcal O$, $(t-1)\mathcal O_t=m\mathcal O$. The coincidence trace of the finite correspondence on the positive line gives
$$
 \operatorname{tr}T_{-v/\bar v}
 =\frac1{\sqrt{Nv}(1+v/\bar v)}
       \sum_{x\bmod m\mathcal O}\exp(\pi i d[x,(t-1)^{-1}x])
 =\chi(m)\frac{\bar v}{\sqrt{Nv}} .                               \tag{2}
$$
For the first equality apply the local holomorphic Lefschetz calculation of [the signed old action](2026-12-10-the-exact-level-one-hundred-eighty-action-and-the-sign-of-every-old-quaternion-graph.md) in dimension one: the inverse branches contribute the indicated line phases, the derivative determinant is $1-t$, and their common normalization is $1/\sqrt{Nv}$. The area pairing of the discriminant module is nonsingular at every prime dividing $m$ since $d$ is a unit there and $(t-1)^{-1}=-\bar v/m$; the alternating area coefficient is primitive there because $(v,\bar v)=1$ and $m$ is odd and prime to $3$. The quadratic phase is a unit multiple of the norm on each primary component. At split primes the two residue lines pair perfectly, and at inert prime powers $\ell^k$ the unnormalized Gauss sum is $(-1)^k\ell^k$ by summing over the last digit. The full sum is $\chi(|m|)|m|$. Since $\chi$ is odd, division by $\sqrt{Nv}\,m/\bar v$ yields the signed expression in (2).

Any two operators in (1) for the same $b$ have identical old Heisenberg covariance, since their slopes are congruent modulo $2d$. The finite Heisenberg representation on $\mathcal H$ is irreducible. To determine the possible scalar, choose a prime generator $\gamma$ of norm coprime to the candidate norms and such that $m=\gamma\xi+\bar\gamma\bar\xi$ is old-invertible. At the two inert old primes choose $\gamma/\bar\gamma$ avoiding the one forbidden norm-one residue, and at the ramified prime every unit has ratio $+1$ modulo $\delta$ and has nonzero trace. The ray-class prime ideal theorem supplies $\gamma$. Composition and (2) give
$$
 \operatorname{tr}\left(T_{-\gamma/\bar\gamma}
       \frac{\xi}{\sqrt{N\xi}}T_{\xi/\bar\xi}\right)
                 =\chi(\operatorname{Tr}_{K/\mathbf Q}(\gamma b))
                            \frac{\bar\gamma}{\sqrt{N\gamma}} .
$$
This common nonzero trace determines the normalization. The argument includes primitive products $\xi$ supported on split primes with $(\xi,\bar\xi)=1$, and units. Choosing pairwise coprime representatives proves the group law. The intertwining relations imply $W(b)^*W(b)$ is a positive scalar, and the finite order from the group law makes this scalar one. For rational $b=u$ the operator is scalar by its covariance; comparing the trace above with the trace for $b=1$ gives $\chi(u)$. Taking the representative $\xi=\epsilon$ gives the asserted formula on the six roots of unity.

## Two oriented summands in a split quaternion sphere

Fix $a$ in $\mathcal N=\ker N$ at level $180$. Write $\tau=1$ or $-1$ according as $a$ is $1$ or $-1$ modulo $\delta$. Choose a unit residue $b$ satisfying
$$
                           b/\bar b=\tau a .                         \tag{3}
$$
To verify existence, at the two unramified old places the kernel of $b\mapsto b/\bar b$ consists of rational units, and the norm map onto rational units is surjective. Modulo $9$ the unit group has order $54$ and its fixed units have order $6$. Indeed $u+v\omega$ is fixed precisely when $v\delta=0\bmod9$, which for integral $v$ is equivalent to $9\mid v$. The image of the coboundary has order $9$ and is precisely the norm-one residues reducing to $1\bmod\delta$. This proves (3). The ambiguity in $b$ is a rational unit.

Choose a prime generator $\lambda\equiv a\bmod180$ and put $\ell=N\lambda$, $s=\lambda/\bar\lambda$. Thus $\ell=1\bmod180$. On the two-variable section space, $D_a=\mathrm {diag}(a,\bar a)$ belongs to the old special unitary image. In fact, for a prime generator $\xi\equiv b$ the scalar $s_0=\tau\xi/\bar\xi$ represents $a$, and $\operatorname{diag}(s_0,s_0^{-1})$ is a lift. Its two-variable correspondence is a tensor product of the individual ones. Its least rational denominator has only split prime factors, so the signed special-unitary normalization from the old action is positive. We obtain
$$
                \rho(D_a)=U_\tau W(b)\otimes U_\tau W(b)^{-1}.      \tag{4}
$$
The inverse factor follows also from $W(\bar b)=W(b)^{-1}$, since $Nb=1\bmod3$. All scalar complex unit phases from the two lifts cancel exactly in (4).

For an integral quaternion matrix $R$ of norm $\ell$, set
$$
                  G_R=R\,\operatorname{diag}(1/\bar\lambda,1/\lambda).
$$
It is special unitary and $G_R\bmod180=R D_a$. Its denominator is $1$ or $\ell$, so its signed operator equals its geometric correspondence. The pullback convention gives $\rho(R^{-1})=\mathcal T_{G_R^{-1}}\rho(D_a)$, where $R^{-1}$ in this expression is its old reduction. We claim the full split shell satisfies
$$
 \frac1{12}\sum_{NR=\ell}(e\otimes e)\rho(R^{-1})
   =\sqrt\ell\,\big\{(eT_{s^{-1}})\otimes e
                         +e\otimes(eT_s)\big\}\rho(D_a).            \tag{5}
$$

Here is the actual character sum. Write $\mathcal O/\ell=k_+\times k_-$ with $\lambda^+=\bar\lambda^-=0$. For $u=R^\dagger x$, the images modulo $\ell$ in the two factors are a line in $k_+^2$ and its perpendicular in $k_-^2$. Every such pair occurs up to the twelve left unit multiples of $R$. Indeed the inverse-image lattice of the pair has index $\ell^2$, covolume $3\ell^2/4$, and all its norms are divisible by $\ell$. Minkowski in the open ball of squared radius $2\ell$ supplies a vector of norm $\ell$. Its quaternion perpendicular belongs to the same lattice, and the determinant $\ell$ gives a basis. The adjoint matrix supplies the corresponding $R$; a second choice of basis matrix of the same norm differs by an integral unitary quaternion, with twelve choices. One pair has $u_1^+=u_2^-=0$ and gives an integral $G_R^{-1}$. Its evaluation is $e\otimes e$.

For the other $\ell$ pairs, $u_2^+=k u_1^+$ and $u_1^-=-k u_2^-$, with $k\in\mathbf F_\ell$. At zero the correspondence evaluates the section at $(u_1/\lambda,u_2/\bar\lambda)$ with normalization $1/\ell$. Each pair of labels $(i,j)=(u_1^+,u_2^-)$ occurs once in this normalized sum. Relative to $k=0$ the coordinates change by periods $v,w$ satisfying
$$
                  v^-=-kj/\lambda^-,\qquad w^+=ki/\bar\lambda^+.
$$
The two rigid multipliers multiply to the additive phase of
$d([v,\bar\lambda u_1]+[w,\lambda u_2])/2$ divided by $\ell$, using the $k=0$ lifts. In split coordinates the two contributions have the same sign: $u_1^-=u_2^+=0$ at $k=0$, and the reversals from the area pairing and from $v^-$ cancel. The total character is $e_\ell(\pm d k i j/\delta^+)$ with the common sign depending only on the orientation of the area form. Its full $k$-sum preserves exactly $ij=0$. At $j=0$ choose $u_1=\bar\lambda u'$ and $u_2=0$; the surviving points are $(s^{-1}u',0)$ for $u'\bmod\lambda$. At $i=0$ one obtains $(0,s u')$ for $u'\bmod\bar\lambda$. The origin counted by both axes is balanced by the exceptional integral correspondence. The unary normalizations are $1/\sqrt\ell$. These observations give precisely (5).

## Identification of every old coordinate

Apply the unweighted quaternion theta sum to a variable tensor $T$ using
$$
       H_{T,c}(q)=\frac1{12}\!\!\!
         \sum_{\substack{A\ {\rm integral}\\A/c\bmod180\in S_0}}
                (e\otimes e)\rho((A/c)^{-1})T\,q^{NA}.
$$
The complete spherical proof at inert primes applies on this entire evaluation covector. It gives the fixed CM space and the same norm-one binary expansion as for the finite rows, with covectors $\Xi_a$ on $\mathcal H^{\otimes2}$ for the coefficients in that expansion. Its first coefficient is $\Xi_1(T)=(e\otimes e)T$, from the twelve unit quaternions. At the split prime $\ell$ chosen above the coefficient is
$$
                       \lambda\Xi_a+\bar\lambda\Xi_{\bar a}.
$$
All its norm-$\ell$ matrices qualify for the old action by their lifts $G_R$ and (4). Now $\sqrt\ell T_{s^{-1}}=\lambda W(\bar a)$ and $\sqrt\ell T_s=\bar\lambda W(a)$. By (3), the finite group law gives $W(a)=\tau W(b)^2$, using $W(\tau)=\tau I$ and $W(Nb)=I$. Substitution in (4) and (5), and $e U_\tau=e$, give
$$
 \lambda\Xi_a+\bar\lambda\Xi_{\bar a}
      =\lambda\tau(eW(b)^{-1})^{\otimes2}
                  +\bar\lambda\tau(eW(b))^{\otimes2}.
$$
Use two distinct prime ideals of distinct rational norms in the same marking. The determinant of the two rows $(\lambda_i,\bar\lambda_i)$ is nonzero by their divisors. Hence, including all self-conjugate $a$,
$$
              \Xi_a=\tau(eW(b)^{-1})^{\otimes2},\qquad
              \Xi_{\bar a}=\tau(eW(b))^{\otimes2}.                  \tag{6}
$$
Replacing $b$ by a rational unit times $b$ preserves these squares.

To apply (6) with the marked right kernel $Q_0$ in the even row and $c=1$ after the $p^h$ shift, factor $AQ_0/p^h=A(Q_0/p^h)$. The right factor has special-unitary reduction in $S_0$. Thus the coefficient extraction in the left variable $A$ gives exactly $\Xi_a\,\rho((Q_0/p^h)^{-1})$. The operator $W(b)^{\otimes2}$ commutes with this special-unitary operator. To check the phase, choose the generator $\xi\equiv b$ with norm coprime to the denominator of a chosen lift of the latter matrix. The scalar rational matrix $(\xi/\bar\xi)I$ commutes with the lift and its correspondence index is coprime to that of the lift. The two ordered products of actual geometric correspondences consequently agree, and the two scalar normalizations preserve that equality. This also proves the commutation for a general left variable in $S_0$.

It follows at every finite depth, and hence for the complete signed series of the principal-character family, that
$$
 \boxed{\displaystyle
   \mathscr D_p^{R,S}(a;Y)
     =\tau\,\mathscr D_p^{\,W(b)^{-1}R,\,W(b)^{-1}S}(1;Y).}         \tag{7}
$$
A common clearing factor $D$ can be used for all the finitely many old tests. If $R,S$ are eigenvectors of the unary representation with characters $\nu_R,\nu_S$, the multiplier in (7) is $\tau/(\nu_R(b)\nu_S(b))$. One must use the actual old sections to specialize these characters; the geometric frame $B$ used to divide the original angular coordinate has its own row. In particular switching to a Yang eigenvector with nonzero value at the origin can calibrate the mixed derivative, whereas equality of the full resulting series with the frame row would require their entire principal-character coordinates to agree. The formula determines the marked transformation of those rows and leaves the variation of their arithmetic scalar with the study prime open.
