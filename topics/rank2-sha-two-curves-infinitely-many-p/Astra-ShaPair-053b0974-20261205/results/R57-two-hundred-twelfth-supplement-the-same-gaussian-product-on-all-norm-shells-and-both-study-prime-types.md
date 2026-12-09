# The same Gaussian torus product on all norm shells, its two study-prime Euler corrections and the full directed congruences

Let \(K=\mathbf Q(i)\), \(S=\{2,3,73,137\}\), \(\mathcal D=K+Kj\), \(j^2=-3,\ jz=\bar z j\), \(\omega=(-1+j)/2\), and \(\mathcal O=\mathbf Z[\omega]+i\mathbf Z[\omega]\). Use \(E':y^2=x^3+3x\), its weight-two newform \(f\), its usual integral Hecke coefficients \(a_n=a_n(f)\), and \(a_1=1\). The old characters are precisely those of R195/R199: \(a=\chi_{137}\circ N\), \(c=\chi_{73}\circ N\), \(\theta=\delta_{-3}^{-1}\), \(\theta^2=\kappa=\chi_{-3}\circ N\). In subscripts \(a,c\) index the original curves \(E_{137},E_{219}\) respectively; indices on \(a_n\) always denote Hecke coefficients of \(E'\). At every stage \(e=\lambda\theta\) with \(\lambda=a\) or \(c\). Choose the same actual rational old vector as R199 (4),
\[
              v=v_0+R(e_3)T_{137}v_0+T_{73}v_0.
\]
It is scaled to be integral, spherical away from \(S\), and invariant under the simultaneous \(j_S\). The admissibility of this vector for the R195 and R210 tests follows from the three old toric tests of R199, including the phase at 3 of the first nontrivial branch. In particular its unmarked global \(e\)-mass is zero for each of the two targets. There is no obligation for an individual finite-level summand of that mass to vanish.

Take exactly the full product \(H\) of old projective unit quotients in R199, before division by the diagonal Gaussian projective units. For \(N x\) prime to \(S\) define
\[
 w_e(x)=\sum_{b\in H}e(b)v((x_\ell^{-1}b_\ell)_{\ell\in S},1^S),
 \qquad F_\lambda(x)=\operatorname{Im} w_e(x)\in\mathbf Z .
\]
For each such positive \(m\), with *every* integral right ideal of norm \(m\) present, put
\[
 \begin{split}
  Q(x)&=X^2+3Y^2=N_{\mathbf Q(\zeta_{12})/K}(X+\sqrt{-3}\,Y),
       \qquad x=X+Yj,\\
  U_\lambda(m)&=\prod_{\mathfrak a=x\mathcal O,\ N\mathfrak a=m}
        (Q(x)/\overline{Q(x)})^{F_\lambda(x)}\in K^\times .             \tag{1}
 \end{split}
\]
The class-number-one order is norm-Euclidean. The twelve right-unit choices of a generator give the same term: right \(\omega\) fixes \(Q\) and right \(i\) negates it; both fix the weight by rational translation on the old vector. Also \(2Y,X+Y\in\mathbf Z[i]\) imply \(Q\in\mathbf Z[i]\) and \(-3\) is not a square in \(K\), so \(Q(x)\ne0\). Thus the norm-one number in (1) is defined in characteristic zero, including on both coordinate axes. At a split auxiliary prime \(q\nmid S\), it is exactly the undivided ideal product of R199 (2). Its reduction at the selected Gaussian prime is \(B_{\lambda,\mathfrak q}^2\). That earlier equality includes the zero-weight horizontal ideals and the proof of absence of any nonzero-weight \(0/0\) when \(-3\) happens to be square at \(q\). We use (1) with the same coefficients also when its argument has several prime factors.

Hereafter \(p\) is a sufficiently large prime, \(p\equiv2\bmod3\). This is the union of \(p\equiv5,11\bmod12\), and permits both ordinary and inert study primes. Write \(\sigma_p=\chi_{-4}(p)\). In the split case choose \(\mathfrak p=(\pi)\) with \(\pi\) primary, and take congruences at \(\mathfrak p\); in the inert case take the unramified quadratic completion. Conjugation gives the inverse congruence at the opposite split prime. For \(p\nmid n\) and \((n,S)=1\) define
\[
       C_r(n)=U_\lambda(np^r)U_\lambda(np^{r-2})^{\sigma_p},\quad
       U_\lambda(np^j):=1\ (j<0).                                      \tag{2}
\]
The asserted facts for \(r\ge1\) are
\[
 \begin{gathered}
  C_r(n)\text{ is a unit at every place over }p,\qquad
  C_r(n)\equiv C_r(1)^{a_n}\pmod {p^r},                                \tag{3}\\
 \Sha(E_{d_\lambda}/\mathbf Q)[p^\infty]\text{ infinite}
  \ \Longrightarrow\
  C_{2k}(n)\equiv U_\lambda(p)^{\,p^{2k-1}a_n a_{p^{2k-1}}}
             \pmod {p^{2k}}\quad(k\ge1).                               \tag{4}
 \end{gathered}
\]
All powers, including negative ones, are taken in the indicated field. At inert \(p\) the exponent on the right of (4) is zero, literally. At split \(p\) the same statement holds for every \(r\ge2\) with \(2k\) replaced by \(r\). Failure of even a single such directed even-level congruence proves finiteness of the original usual primary for that curve. More exactly, the collection of (4) with \(n=1\) is equivalent to vanishing of the R195 ordinary or R210 signed first derivative at this \(p\); (3) then propagates it to all coprime \(n\). This is a one-way criterion for finiteness; no converse to the implication from the usual group is assumed.

**1. The open primitive rows and all norms away from \(p\).** Right ideals primitive at \(p\) of local norm \(p^r\) correspond to lines over \(\mathbf Z/p^r\) with a primitive generator, by taking the local image lattice in a split matrix model of the order. At \(p\equiv5\bmod12\) use
\[
        x\longmapsto \begin{pmatrix}X&-3Y\\ \bar Y&\bar X\end{pmatrix}.
\]
Call a line open when a generator has both coordinates units. Its slope \(z\in(\mathbf Z/p^r)^\times\) is for the vector \((z,1)\). On every ideal with that line,
\[
                 X=z\bar Y,\qquad -3Y=z\bar X\bmod\mathfrak p^r,
          \qquad Q/\bar Q=z^2/3\bmod\mathfrak p^r.                       \tag{5}
\]
Indeed \(3Q=z^2\bar Q\); reduction of \(X^2+3Y^2\) modulo \(\mathfrak p\) vanishes only if \(X=Y=0\), since \((-3/p)=-1\). This is impossible on an open line of a primitive ideal. The same holds for \(\bar Q\), even if one input column vanishes. The two closed sectors of primitive lines consist of reductions to either axis.

At \(p\equiv11\bmod12\) fix the integral model of R210 in which \(x\) acts on \(\mathcal O_{K_p}\) by \(y\mapsto Xy+\tau Y\bar y\) with \(N\tau=-3\), \(\tau\) a unit. Every primitive line is open, and a primitive image generator \(h\) defines \(z=h/\bar h\bmod p^r\) in the norm-one unit group. This identifies the projective unit torus with the norm-one residues; surjectivity follows either from Hilbert 90 in the unramified quadratic extension, or the unit-group orders and the kernel of the ratio. Both \(X,Y\) are units, as \(NX+3NY=0\bmod p\) and the matrix is primitive. R210 (8), valid without change for norm \(p^r n\), gives \(X=z\bar\tau\bar Y,\ \tau Y=z\bar X\bmod p^r\). If \(Q=0\bmod p\), \(b=X/Y\) solves \(b^2=-3\) in \(\mathbf F_{p^2}\), hence \(b^p=-b\) as \((-3/p)=-1\). This gives \(Nb=+3\), contradicting \(Nb=-3\) since \(p>3\). Thus
\[
                       Q/\bar Q=(\bar\tau^2/3)z^2\bmod p^r.             \tag{6}
\]
The argument proves the unit assertion on every open ideal before any multiplication.

The local-to-global ideal correspondence pairs this \(p\)-line with *all* local ideals of norms prescribed by \(n\) elsewhere, allowing imprimitive ideals there. Reducing their adelic representatives by \(x^{-1}\) gives exactly \(w_e(x)\). Holding the \(p\)-line and each old \(b\) fixed, the sum of all away-\(p\) terms is the usual spherical \(T_n\) applied to \(v\) at that vertex, hence is \(a_n\) times its value there at norm one. In particular this identity holds on the level of each \(z\bmod p^r\), for the full complex weight as well as its imaginary part. The convention here is the standard weight-two Hecke operator at \(\ell^h\): the index-\(\ell^h\) lattices include all central \(\ell\)-multiples. Equivalently the sum over primitive spheres at distances \(h,h-2,\dots\) has recurrence \(T_{\ell^{h+1}}=T_\ell T_{\ell^h}-\ell T_{\ell^{h-1}}\). At distinct primes take the product. One obtains the same formula from the relative-norm count in R201 (4) with \(p\nmid n\).

Write \(M_r(n)\) for the sum of \(w_e\) over all ideals primitive at \(p\) of norm \(np^r\), and \(M_0(n)\) for the all-norm-\(n\) sum. Then \(M_r(n)=0\) for every \(r\): away from \(p\) one has \(a_n\), and the spherical primitive sphere at \(p\) is a polynomial in the spherical Hecke operator, acting on the zero unmarked \(e\)-mass. The full compact \(H\) contributes the same fixed multiplicity at the unmarked vertex. For split \(p\) the masses of each closed sector vanish as well, as checked below. Hence the open mass vanishes in both cases. The constants \(1/3,\bar\tau^2/3\) in (5),(6) disappear in the product with these weights.

**2. The two closed legs give the split plus sign.** This is an identity of global Gaussian numbers in (2), before any reduction. It is convenient to keep weights \(w_e\) in the first factor of the abelian group \(\mathbf Z[i]\otimes_{\mathbf Z}K^\times\), writing this group additively. The map induced by \(\operatorname{Im}:\mathbf Z[i]\to\mathbf Z\) then gives the usual multiplicative product. No complex number is used as an exponent in a field, and no logarithm of a nonunit is necessary.

For split \(p\), a generator belongs to the first closed sector exactly when it is \(\pi y\); it belongs to the second exactly when it is \(\bar\pi y\). Indeed the first condition is divisibility of its first row by \(p\), the second that of its second row. At every other finite prime \(\pi,\bar\pi\) are units. For the first sector \(y\) runs over the \(p\)-primitive ideals of norm \(np^{r-1}\) outside the second closed sector at that depth; for the second exclude the first. When \(r=1\) the \(y\)'s have norm \(n\) and are invertible at \(p\). The correspondences are bijections on right ideals, preserving the actual old labels via
\[
   w_e(\pi y)=\xi\,w_e(y),\qquad w_e(\bar\pi y)=\xi^{-1}w_e(y),
           \qquad \xi=e(\pi_S),\qquad \xi^2=-1.
\]
The first equality reindexes the full compact \(H\), R199 (12), and the central rational unit \(p\) at \(S\) gives the inverse. For the square, \(\lambda^2=1\) and the old square is the norm character \(\kappa\). Apply the principal idele \(\pi\) to the global finite character \(\kappa\): at \(p\) its unramified evaluation is \(\chi_{-3}(p)=-1\), at all other primes outside \(S\) the component is a unit and the character unramified, and the infinity character is trivial. Thus its old evaluation is \(-1\) as claimed. Finally \(Q(\pi y)=\pi^2 Q(y)\) and the corresponding formula holds with \(\bar\pi\).

Writing \(m_r^\pm\) for the Gaussian masses of the two closed sectors and \(m_0^\pm=0\), these bijections give \(m_r^+=\xi(M_{r-1}(n)-m_{r-1}^-)\) and its opposite. The total masses vanish, so each \(m_r^\pm=0\). In particular multiplication of \(Q/\bar Q\) by \((\pi/\bar\pi)^{\pm2}\) in these bijections contributes zero to the tensor product, including its valuation. Let \(F_r,O_r,E^\pm_r\) be the tensor-product sums over the primitive, open and two closed sets, respectively, setting \(F_0=O_0\) and \(E^\pm_0=0\). Suppress \(n\) and use a formal variable \(V\) for the sequences. We get
\[
 E^+=\xi V(F-E^-),\qquad E^-=\xi^{-1}V(F-E^+),\qquad F=O+E^++E^- .
\]
It follows that \((1-V^2)O=(1-(\xi+\xi^{-1})V+V^2)F=(1+V^2)F\). If \(L\) is the sum over every ideal, \(F=(1-V^2)L\): the complement is exactly the family of generators \(p y\), with both \(w_e\) and \(Q/\bar Q\) unchanged. All identities are formal power-series identities with coefficients in the indicated abelian group. The factor \(1-V^2\) has a geometric-series inverse. Hence \(O=(1+V^2)L\). Inert primes have no closed sets, so \(O=F=(1-V^2)L\) immediately. In both cases applying \(\operatorname{Im}\) identifies the exact open product with \(C_r(n)\). Its factors are local units by (5) or (6). Taking their product, the pointwise Hecke count and vanishing open mass from Section 1 give (3), with no averaging and no reduction of the integer \(a_n\) required. In particular (3) is an unconditional comparison on the *same* global \(U_\lambda\).

**3. The principal unit, the complete tame component and the power in (4).** Let \(z\) be as in (5) or (6), and \(\epsilon_{\rm loc}=-1\) for the idelic orientation of R195/R210. Define \(g_p=1+p\) in the split case and \(g_p=(1+ip)/(1-ip)\) in the inert case. The pro-\(p\) angular coordinate is \(\epsilon_{\rm loc}\log z/\log g_p\bmod p^{r-1}\), centered by the half-translate of R195 or R210. Its centered integer moment is denoted \(S_{\lambda,r}\) as there, i.e. the imaginary part of the odd Gaussian sum. The half-translate is constant on the packet so contributes zero by the exact vanishing of its mass. The complete \(H\) times the set of vertices still counts twice the old idele classes used in defining \(S_{\lambda,r}\): quotienting by the two projective Gaussian units changes \(z\) at most by sign and leaves this pro-\(p\) coordinate invariant. There is no factor twelve here, since (1) uses ideals, not generators. Applying (5),(6) to the whole open product yields
\[
   \epsilon_{\rm loc}\log C_r(n)
              \equiv 4\log(g_p)\,a_n S_{\lambda,r}\pmod {p^r}.           \tag{7}
\]
Here the other factor two is the degree of \(z^2\), and \(\log\) vanishes on roots of unity. At an inert prime the ambient congruence is in the unramified quadratic integers and the two sides are anti-invariant. At either type \(v_p(\log g_p)=1\). At an ordinary prime the R195 formula \(D_\lambda\equiv i(1-p/\alpha^2)\alpha^{-r}S_{\lambda,r}\bmod p^{r-1}\) has unit multiplier. At an inert prime R210 gives \((\Theta^-_e)'(0)\equiv(-1)^kiS_{\lambda,2k}/p^{k-1}\bmod p^k\) with \(p^{k-1}\mid S_{\lambda,2k}\). The usual-infinite hypothesis gives the respective derivative zero by R192–195 and R210, without any hypothesis of finite usual-primary order. Consequently (7) has zero right side modulo \(p^r\) at the indicated levels; for \(n=1\) this entire collection of vanishing principal parts in turn implies derivative zero. In the ordinary case even levels are cofinal.

For the tame components keep the individual base directions \(z_0\) modulo \(p\), not just their total. Use the complete \(H\), so the sign involution of the quotient by the diagonal global units has not removed a tame direction. Let \(b_r(z_0)\) be the full old Gaussian weight on *all* depth-\(r\) open vertices above \(z_0\), at norm \(p^r\). At split \(p\) these are off-apartment branches of the base vertex. At inert \(p\) they are all branches. Every nonbase vertex in a branch has one predecessor and \(p\) successors. Applying the spherical eigenvalue \(a_p\) and subtracting the predecessor gives
\[
 b_2(z_0)=a_p b_1(z_0)-M_0(1)=a_p b_1(z_0),\qquad
 b_r(z_0)=a_p b_{r-1}(z_0)-p b_{r-2}(z_0)\quad(r\ge3).
\]
For the first step the unique predecessor is the base vertex, and its full old mass is zero. For the later steps a vertex two levels below the current one is the predecessor of exactly \(p\) vertices one level below it. This identity takes place separately above each \(z_0\); it uses no tame-character inversion. By the good-prime recursion for \(E'\), \(b_r(z_0)=a_{p^{r-1}} b_1(z_0)\). Away from \(p\) each of these masses acquires exactly \(a_n\). Since each (5) or (6) depends modulo \(p\) only on \(z_0\), this gives
\[
                 C_r(n)\equiv U_\lambda(p)^{a_n a_{p^{r-1}}}
                                   \pmod p .                              \tag{8}
\]
This equality uses \(C_1(1)=U_\lambda(p)\), already proved with its closed legs, in both types.

At split \(p\) a rational \(p\)-adic unit \(y\) satisfies \(y^{p^{r-1}}\equiv [\bar y]\bmod p^r\), where brackets mean its Teichmüller lift. Indeed \(p^{r-1}\equiv1\bmod p-1\) and the principal part has become \(1\bmod p^r\). At inert \(p\), since \(a_p=0\) and \(r\) is even, \(a_{p^{r-1}}=0\). Thus (8) is precisely \(C_r(n)\equiv1\bmod p\), with no exponent \(p+1\); there is no need to confuse \(p\)-power and \(p^2\)-power Frobenius on general Teichmüller units. Removing the principal part by (7) now proves the directed formula (4), including its integral exponent and its claimed converse to derivative vanishing at \(n=1\). At suitable auxiliary split \(p\) the right side is therefore the lift to depth \(r\) of a power of the same genuine residue \(B_{\lambda,\mathfrak p}^2\) of R199. The depth-one datum is retained even if it has large order.

**4. Global support and a single unprojected harmonic coefficient.** Every prime divisor or denominator of the fixed family (1) lies above a rational prime \(\ell\equiv1\bmod12\). Here “divisor” means a nonzero finite valuation, and no hypothesis on a usual group is imposed. Inert or ramified primes of \(K\) have valuation zero by norm one. At \(\ell\equiv5\bmod12\), for \(\ell\nmid m\) the same argument as (5) makes both numerator and denominator of each factor units: a zero requires a vanishing row and hence determinant zero. For \(\ell\mid m\) write \(m=\ell^r n\), \(\ell\nmid n\). Such \(\ell\) is good since \(m\) is prime to \(S\). The algebra in Sections 1–2 applies for every such \(\ell>3\) without the large-study-prime restriction. Its open products are units, \(U_\lambda(n)\) is a unit, and (2) successively makes all \(U_\lambda(n\ell^r)\) units. Thus \(U_\lambda(m)\), up to a Gaussian unit, is an integral product of ratios \(\rho/\bar\rho\) with integral, possibly negative exponents and \(N\rho\equiv1\bmod12\). In particular all effective finite support primes split completely in the very biquadratic field defining \(Q\).

There is a stronger polynomial description of the inert reading than simply relabeling the sextic of R210. Let now \(p\equiv11\bmod12\), \(r\ge2\), and
\[
             t=\tfrac12(p^2-1)p^{r-2},\qquad
 B_{\lambda,t}(m)=\sum_{N(x\mathcal O)=m}F_\lambda(x)Q(x)^t .            \tag{9}
\]
Here \(4\mid t\), so \(Q(x)^t\) itself is independent of the chosen generator. It is a homogeneous harmonic polynomial of degree \(2t\) on the norm space: it is holomorphic in the two Gaussian coordinates \(X,Y\), hence killed by the Euclidean Laplacian for \(NX+3NY\). Equivalently the sum with \(1/12\) over all generators is the \(m\)-th coefficient of a fixed-lattice harmonic theta series with precisely this old periodic test; its weight is \(2t+2\). At \((m,S)=1\), complex conjugation \(x\mapsto jxj^{-1}\) conjugates \(Q\) and negates \(F_\lambda\) by R199 (12) and the simultaneous old plus vector. Hence \(B_{\lambda,t}(m)\in i\mathbf Z\), before any local choice.

On a \(p\)-primitive norm-\(np^r\) row, put \(b=(X\bar Y-\bar X Y)/i\in\mathbf Q\), integral at \(p\). Direct multiplication gives
\[
 \begin{split}
  xj\bar x&=3(X\bar Y-\bar X Y)+Q(x)j,\\
  NQ(x)&=(np^r)^2-3b^2 .
 \end{split}                                                            \tag{10}
\]
Here the bar on the quaternion in the first line is its reduced conjugation, and \(N\) in the second line denotes the Gaussian norm. Since \(Q\) is a \(p\)-unit, \(b\) is a \(p\)-unit. Thus \(NQ\) is the fixed nonsquare class \(-3\) in \(\mathbf F_p^\times/(\mathbf F_p^\times)^2\). Over \(\mathbf F_{p^2}\) the square character of \(Q\) equals the square character of its norm. Both \(Q,\bar Q\) consequently have Teichmüller part whose \(t\)-th power is exactly \(-1\). This pays for the factor \(1/2\) in (9), without imposing any separate angular square-root convention.

Expanding their principal parts gives
\[
 Q^t-\bar Q^t\equiv -t\log(Q/\bar Q)\pmod {p^{2r-2}}.
\]
Indeed \(t\log Q,t\log\bar Q\in p^{r-1}\mathcal O_{K_p}\), and the exponential terms from degree two onward are in \(p^{2r-2}\) for odd \(p\). For nonprimitive ideals \(x=p y\) the polynomial terms are multiples of \(p^{2t}\) and vanish at this precision. Applying the conjugation in (9) and summing gives the single actual coefficient, for all \(p\nmid n,(n,S)=1\),
\[
     -2\epsilon_{\rm loc} B_{\lambda,t}(np^r)
       \equiv 4t\log(g_p)a_n S_{\lambda,r}\pmod {p^{2r-2}}.             \tag{11}
\]
Consequently for even \(r\) the bad hypothesis forces the *one* harmonic coefficient in (11) to vanish modulo \(p^{2r-2}\), and for \(n=1\) such vanishing at every even \(r\) is equivalent to vanishing of the original signed derivative. In (10) the scalar \(Q(x)\) has a fixed geometric interpretation, the \(j\)-coefficient of the conjugate of the same norm-three generator. Globally there is no need to divide by \(b\); on the relevant local locus the quotient \(Q/(X\bar Y-\bar X Y)\) would give the projective line coordinate multiplied by \(\bar\tau\), by (6) before squaring. Its denominator is not a unit on arbitrary global norm shells.

**5. Comparison with the specific native denominator.** In R206 let \(n_0>0\) be the first nonzero fixed undivided jet \(h_{\lambda,n_0}\) for either actual row. One has \(4\mid n_0\). At every sufficiently large inert prime, R206 gives the actual coefficient \(h_{\lambda,p+n_0+1}\) modulo \(p\) as \(C_{\lambda,p}(n_0+1)^2 h_{\lambda,n_0}\ne0\), and the ordinary Taylor coefficient at that index has valuation \(-1\). Substitution of the integral native logarithm with linear term one preserves the first nonintegral coefficient. This remains true at any prime satisfying the bad hypothesis. One can locate a precise distinction even before comparing the two global cusp forms: on the norm-one angular unit group the power \(p+1+n_0\) retains the nontrivial tame character \(z_0\mapsto z_0^{n_0}\) for \(p>n_0+1\). After the squaring in (5),(6) the corresponding \(2n_0\) is also nonzero modulo \(p+1\) for \(p>2n_0\). In contrast the signed ordinary logarithm in (7) kills that entire prime-to-\(p\) subgroup; (9) takes account of its common quadratic sign before using the logarithm. A nonzero projected native jet cannot be replaced by one of the unprojected shell coefficients in (11).

Quantitatively, even if an integral high-weight projector had been provided, on the R201 Gaussian eigenspace \(f_{2t}=\mathrm{AI}_K(\psi\,\xi_{2t})\) of that *same weight*, \(a_p(f_{2t})=0\) and \(a_{p^{2k}}(f_{2t})=(-p^{2t+1})^k\). This follows from inert CM, the trivial nebentype for \(4\mid2t\), and the weight-\(2t+2\) Hecke recursion. The old dilations away from \(p\) do not affect that scalar. Thus extraction of an \(a_1\) in this projected eigenfamily by dividing the norm-\(p^{2k}\) coefficient would cost \(k(2t+1)>2r-2\) digits for \(r=2k\). The raw polynomial \(Q^t\) in (11) also retains its internal mixed monomials rather than either pure Gaussian endpoint \(X^{2t},\bar Y^{2t}\). Neither monomial identity nor high-weight ordinary stabilization at a supersingular place supplies a transfer of (11) to the shifts in R206. In particular the directed relation says nothing about vanishing of that first pole, and does not grant a corresponding conditional saving on the Smith factors of the selected five-block minor. The full even-depth signed coordinate (7), with the explicit angular unit \(z\) of (5),(6), is the precision actually available.

The result provides one fixed multiplicative sequence for the previously distinct auxiliary and study roles and determines how its complete even-depth value must reduce when the specified usual primary is infinite. The other-prime multiplicities in (3) are Hecke translates of the same angular functional. They do not independently force a violation at infinitely many study primes.

**A homogeneous Frobenius polynomial and its converse.** The \(p\)-dependent base-unit term on the right of (4) can be removed. This uses one fixed representation, and not a separately interpolated characteristic polynomial for each row. Let \(\psi_{E'}=\psi_1\theta\). For a fixed coefficient prime \(\ell\), take the \(\ell\)-adic Hecke realization \(\rho_\psi\) whose *arithmetic Frobenius* eigenvalue on a good degree-one ideal \(\mathfrak p\) is \(\psi_{E'}(\mathfrak p)\). Fix the convention for the cyclotomic character by \(\chi_{\rm cyc}(\mathrm{Frob}_p)=p\). For rational \(p\ne\ell\) good just use the compatible system
\[
 W=\chi_{12}\ \oplus\
     \big(\operatorname{Ind}_{G_K}^{G_\mathbf Q}\rho_\psi^2\big)
            \otimes\chi_{\rm cyc}^{\,2};
\]
the tensor by \(\chi_{\rm cyc}^{\,2}\) acts only on the two-dimensional summand. Here \(\chi_{12}=\chi_{-4}\chi_{-3}\). Equivalently this specifies the two eigenvalues on that summand by multiplying the arithmetic eigenvalues of the indicated induction by \(p^2\). This convention avoids a sign ambiguity in the use of cohomological Tate-twist notation. The good polynomial on our half of the rational primes is
\[
 \begin{split}
  P_p(V)&=\det(1-V\mathrm{Frob}_p\mid W)=\sum_{j=0}^3 c_{p,j}V^j\\
    &=(1+\sigma_p V)\big(1-p^2 b_p V+\sigma_p p^6V^2\big),\qquad
                   b_p=a_p^2-(1+\sigma_p)p.                           \tag{12}
 \end{split}
\]
At a split prime the inducing eigenvalues before the cyclotomic factor are \(\alpha_p^2,\beta_p^2\), where \(\alpha_p+\beta_p=a_p,\ \alpha_p\beta_p=p\). At an inert prime the induction of \(\rho_\psi\) interchanges its two lines and the square of Frobenius acts by \(-p\) (weight two, trace zero, determinant \(p\)). Its analogue for \(\rho_\psi^2\) still interchanges the lines, but now the square acts by \(p^2\). Its two eigenvalues are precisely \(p,-p\). This explains the \(-p^6\), as opposed to \(+p^6\), in the inert quadratic factor of (12).

At even levels \(r=2k\), \(k\ge3\), the bad implication gives
\[
         \prod_{j=0}^{3}
          U_\lambda(np^{\,2k-2j})^{c_{p,j}}
                             \ \equiv\ 1\bmod p^{2k}
          \qquad(p\nmid n,\ (n,S)=1).                                  \tag{13}
\]
For split \(p\) take (4) at \(2k,2k-2,2k-4\) and multiply the three congruences with exponents \(1,-p^2b_p,p^6\). The factors \(p^2,p^4\) already suffice to increase their relative principal-unit precision to \(2k\) (in the last exponent \(p^6=p^4p^2\)). The surviving exponent of \(U_\lambda(p)\), after removal of \(p^{2k-1}a_n\), is
\[
        a_{p^{2k-1}}-(a_p^2-2p)a_{p^{2k-3}}+p^2a_{p^{2k-5}}=0.
\]
This follows by applying the ordinary good-prime recurrence twice, or from its two distinct complex CM roots. In the inert case each of the unpowered lower \(C\)'s already equals 1 at its own precision, \(b_p=0\), and the multiplier \(-p^6\) on the \(2k-4\) term suffices. In either case (2) contributes the first factor of (12). Section 4 ensures each \(U\) in (13) individually has valuation zero here. In particular no order \(p-1\) or \(p+1\) test has been substituted for (13).

Conversely, for \(n=1\), (13) for all sufficiently large \(k\) implies the vanishing of the *same* usual test derivative. Indeed if \(d=v_p(D_\lambda)<\infty\) at a split prime, R195 gives \(v_p(S_{\lambda,r})=d\) as soon as \(r-1>d\). Equation (7) gives \(v_p(\log C_{2k}(1))=d+1\) for all such sufficiently large \(k\). At an inert prime take \(d=v_p((\Theta^-_e)'(0))<\infty\); for \(k>d\) R210 gives \(v_p(S_{\lambda,2k})=k-1+d\), and (7) gives \(v_p(\log C_{2k}(1))=k+d\). In the logarithm of (13) the other two terms have coefficients \(-p^2b_p,\sigma_p p^6\). At split \(p\) all their finite valuations strictly exceed \(d+1\); at inert \(p\) the middle term is zero and the last has valuation \(k-2+d+6>k+d\). These strict inequalities hold for sufficiently large \(k\) at the lower layers as well. Thus the valuation of this logarithm is exactly \(d+1\) or \(k+d\), respectively, which is smaller than \(2k\). This contradicts (13). This argument needs only the principal logarithm and also applies if the unlogged expression already fails its zeroth residue. Together with Sections 2–3 it proves that eventual (13) at \(n=1\), all of (4) at \(n=1\), and vanishing of the corresponding original first derivative are equivalent.

On the inert subray \(p\equiv11\bmod12\) the same criterion has a two-sided rational additive formulation. Form once and for all the real rational numbers
\[
 d_\lambda(m)=\frac{U_\lambda(m^2)-U_\lambda(m^2)^{-1}}{2i}
     \quad ((m,S)=1),\qquad
 d_\lambda(m)=0\quad((m,S)>1).
\]
They have complex absolute value at most one. Their denominators are supported on primes \(1\bmod12\), up to the harmless fixed prime 2 from this displayed normalization. In particular every value is \(p\)-integral at every odd inert \(p\). Vanishing of the signed first derivative at the chosen inert \(p\equiv11\bmod12\) is equivalent to the order-two Gauss congruences
\[
 d_\lambda(mp^k)\equiv d_\lambda(mp^{k-1})\bmod p^{2k}
          \quad(k\ge1,\ p\nmid m),                                     \tag{14}
\]
or to \(p\)-integrality at *all* positive \(m\) of the corresponding dilogarithmic transform
\[
      \frac1{m^2}\sum_{a\mid m}\mu(m/a)d_\lambda(a).                    \tag{15}
\]
For (14) use (4) with \(n=m^2\): the ratio of the two Gaussian numbers is \(1\bmod p^{2k}\). If \(m\) has a fixed old factor the convention makes both values zero. Conversely take \(m=1\). We have \(U_\lambda(1)=1\): the sole ideal has generator 1 and \(Q(1)=1\). Induction from the unconditional inert tame equality (8) shows \(U_\lambda(p^{2k})\equiv1\bmod p\) for every \(k\). For \(u,v\) any two such units, the difference of their two imaginary-coordinate readings equals \((u-v)(1+(uv)^{-1})/(2i)\); the second multiplier is a \(p\)-unit. Therefore (14) for \(m=1\) returns the full congruence \(C_{2k}(1)\equiv1\bmod p^{2k}\), whence the signed derivative by (7). Finally, for \(m=m'p^k,\ p\nmid m'\), the numerator of (15) is the fixed Möbius sum over \(a\mid m'\) of \(d_\lambda(ap^k)-d_\lambda(ap^{k-1})\) with multipliers \(\mu(m'/a)\). This proves (14) implies (15); invert the finite divisor convolution on divisors of each such \(m'\) to obtain the converse, including the old-factor extension. The equivalence concerns one study prime at a time and does not assume infinite usual-primary order.

In particular (12) is genuinely a polynomial of one fixed arithmetic representation, but the values to which it is applied in (13) are the multiplicative shell products (1). A Frobenius realization or an algebraic continuation theorem for the series with coefficients \(d_\lambda(m)\) has not been established. Boundedness at infinity does not bound their logarithmic heights uniformly: directly \(N(x\mathcal O)=m^2\) only gives denominators from a product of norm-shell factors of growing height. Therefore neither Chebotarev for the known \(W\) nor an algebraicity criterion with extra hypotheses yields an unconditional horizontal nonvanishing conclusion from (12)–(15).

## Root verification and scope

The root read both ordered parts of the complete frozen proof before checking the actual uploaded bytes. The complex old weights are first kept in the tensor product with the multiplicative group, so the split closed-leg factor \(\xi^2=-1\) never becomes a complex exponent of a field element. The exact primitive-to-all-ideal correction and both opposite closed legs give the sign \(\sigma_p\) in (2). The full old quotient contributes two and the squared angular coordinate contributes two in (7); the use of ideals rather than generators explains the absence of the factor twelve.

The tame component is computed branch by branch by the genuine tree recurrence. It gives the exponent \(a_{p^{r-1}}\) without averaging over a nonunit character count. At even inert levels that exponent is literally zero; at the split levels the exponent \(p^{r-1}\) implements the true Teichmüller lift. The two inducing roots of the fixed representation in (12) are multiplied by \(p^2\), while its one-dimensional summand is unchanged. The signs of the inert determinant and all lower-layer precision gains in (13) were checked directly.

The harmonic coefficient in (11) retains every term of the mixed polynomial \(Q^t\), its common Teichmüller value \(-1\), and the loss \(v_p(t)=r-2\). It has not been projected onto either pure endpoint. The reciprocal imaginary-coordinate map near one has a unit derivative, which justifies the reverse direction of (14) using \(m=1\). Möbius inversion is over the complete prime-to-\(p\) divisor set, with the stipulated old-factor extension.

The root separately checked the hypotheses of the primary Gauss-congruence algebraicity criterion in [the source note](../notes/gauss-congruences-and-the-required-algebraic-differential-source-20261209.md). No algebraicity or fixed period realization for the new sequence is assumed. These exact equivalences and implications supply no proof yet of violations for infinitely many study primes. No numerical experiment is used to assert that missing nonvanishing.
