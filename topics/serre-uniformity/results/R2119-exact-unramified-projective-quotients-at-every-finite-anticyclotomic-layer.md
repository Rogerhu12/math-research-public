# Exact unramified projective quotients at every finite anticyclotomic layer

**Theorem (proved).** Let $E/\mathbf Q$ be non-CM and $p>37$ an actual nonsplit-normalizer prime, with imaginary Cartan sign field $K$. Write
$$
  V=\mathbf Q(\mathbf P E[p^\infty]),\qquad L=\mathbf Q(\mathbf P E[p]),
        \qquad A_m=L K^-_m ,
$$
where $K^-_m$ is the degree $p^m$ layer of the anticyclotomic $\mathbf Z_p$-extension of $K$, $m\ge0$. Let $a$ be the largest depth of global nonsplit-normalizer containment, $b$ the analogous local depth over $\mathbf Q_p$, and
$$
        t=\min_{v_q(j)<0} v_p(-v_q(j)),\qquad \min\varnothing=\infty .
$$
Here $K_p$ is unramified quadratic, $a$ is finite and $b,t\ge a$. For the semistability defect $e_p$ the local input is
$$
 b=\begin{cases}
 \infty&e_p\le2,\\
 \lfloor v_p(j)/3\rfloor&e_p=3,6,\\
 \lfloor v_p(j-1728)/2\rfloor&e_p=4 .
 \end{cases}                                                        \tag{1}
$$
Use $s_K$ for the log to base $p$ of the index of inertia at $p$ in $\operatorname{Gal}(K^-_\infty/K)$. Let $B$ be the maximal abelian $p$-extension of $K$ in $V$. It is cyclic of degree $p^{2a-1}$ and totally ramified at $p$. Write
$$
 \begin{aligned}
 h&=\log_p[B\cap K^-_\infty:K],&
 d_m&=1+\min(m,h),& u_m&=\max(0,m-s_K),\\
 r_m&=\min(b,a+u_m+1,t),&
 s_m&=\min(u_m+1,a+b,t).
 \end{aligned}
$$
The maximal everywhere-unramified extension of $A_m$ **inside** $VA_m$ in which all primes over $p$ split completely has degree exactly
$$
                    p^{\,2(r_m-a)+s_m-d_m}.                          \tag{2}
$$
Over $A_\infty=LK^-_\infty$ use the same formula with $u_m=\infty$, $d_m=1+h$. The quotient is infinite precisely for integral $j$ and $e_p\le2$. In this case the finite-layer log degree is eventually exactly $3(m-s_K+1)-(1+h)$, and the infinite quotient is an open pro-$p$ subgroup of $\mathrm{PGL}_2(\mathbf Z_p)$. This extends the [R1898 ring class tower](R1898-original-projective-division-tower-and-minimal-anticyclotomic-base.md) calculation to all defects and all poles, with an exact finite-level correction.

## 1. The two matrix depths

We give the group calculation including the relative positions of the local and global tori. For (1) and the full local congruence kernel we use [Studnia, Theorems 1.1–1.2 and Corollary A.3](https://borowiecki.dev/pdf/2611.37466), including the local image theorem of Bisatt–Furio–Lombardo recalled there. The residual index locally is one or three. Use the local torus for coordinates; even with index three its residual rotations have order at least $(p+1)/3>2$. The prime is inert in $K$ by the local normalizer description (the Cartan character is unramified and nontrivial there). Serre openness gives $a<\infty$. The pole bound $t\ge a$ follows from Tate unipotent inertia at each pole $q\ne p$: a nontrivial nilpotent leading digit cannot lie in the nonsplit Cartan algebra, and the residual normalizer has order prime to $p$.

Identify the projective principal Lie lattice with the traceless matrices, decomposed as
$$
               \mathfrak c\oplus\mathfrak m
          = \mathcal O^0\oplus\mathcal O\,\sigma ,
$$
where $\mathcal O$ is the unramified quadratic order acting by multiplication and $\sigma$ is bar. For $x,y\ge1$ with $y\le2x$ put
$$
           U(x,y)=\exp(p^x\mathfrak m\oplus p^y\mathfrak c)
$$
in the projective group, allowing a zero summand for infinite depth. These are groups by the bracket identities
$[\mathfrak c,\mathfrak m]=\mathfrak m$,
$[\mathfrak m,\mathfrak m]=\mathfrak c$ (as spans), and $[\mathfrak c,\mathfrak c]=0$. Concretely one can use the determinant-one principal representatives, whose logarithms are traceless. The bracket estimates give the same depth inclusions for group commutators, with the bracket as first digit, and $p$-powering increases depths by one. For clarity, the estimates follow also by writing the matrices as scalar plus the two traceless parts. Products of two off-axis parts are in the quadratic algebra, products of an axial and an off-axis part are off-axis; logarithm and exponential multiply the traceless part by a unit since its square is scalar. In particular reduction through simultaneous congruence depths gives the usual three independent additive digits whenever allowed by the two thresholds.

Over $K_p$ the image consists of the local tame rotations times $U(b,1)$ by the local theorem. In the same coordinates over $K$ it consists of the global tame rotations times $U(a,1)$. Indeed any containing Cartan at an attained depth must be the centralizer of a fixed regular local tame rotation, since that rotation has order greater than two even projectively and elements outside the Cartan in its normalizer have order two projectively. The regular element generates the unramified algebra at that depth. All rotations lie over $K$, and the local image contains the full toral principal group. Tame lifts of the global residual rotations can be obtained by taking prime-to-$p$ parts of lifts in the compact group. More explicitly, to obtain a pure off-axis leading digit at $a$ take an element not in the torus modulo $p^{a+1}$ and commute it with a local tame rotation. Such an element over $K$ must exist: if the whole image over $K$ lay in the torus to depth $a+1$, normality and the regular rotation would put the rational image in its normalizer at that depth. The commutator is trivial modulo $p^a$ and has nonzero off-axis digit there, since rotation minus one is invertible on the plane. The local rotations act irreducibly on this plane modulo $p$ (multiplication by a norm-one element of order greater than two). The resulting digits and their $p$-powers, together with the full toral principal group, give the whole $U(a,1)$ by successive approximation. Hence all off-axis errors in the original global lifts may be removed, leaving the actual tame subgroup of the chosen torus.

For either depth $x=a,b$ the closed commutator group over the corresponding quadratic field is exactly $U(x,2x)$. Indeed the projection onto multiplication modulo $p^{2x}$, up to scalars, is a homomorphism: products of two off-axis errors have depth $2x$. Its kernel is $U(x,2x)$. Conversely commutation with the tame rotation generates all leading plane digits, and their mutual brackets give the axial digit at $2x$. Lifting by $p$-powers gives the claimed group. One may obtain the plane generators with no axial ambiguity below $2x$ by commuting a pure plane exponential with a rotation. At $x=\infty$ the group is abelian. Thus the global abelianization over $K$ has tame part cutting out $L$ and cyclic wild part of order $p^{2a-1}$ cutting out $B$. The latter is anticyclotomic by conjugation and the local principal torus maps onto it. It is totally ramified: a local anticyclotomic $p$-character kills $\mathbf Q_p^\times$ by inversion, including the uniformizer. This proves the assertions about $B$.

## 2. Intersections with the anticyclotomic layers

Since $A_m/K$ is abelian with tame part $L$ and $p$-part $K_m^-$, §1 gives
$$
                   \operatorname{Gal}(VA_m/A_m)=U(a,d_m)
$$
under restriction to $V$. Locally the maximal anticyclotomic pro-$p$ abelian quotient of $K_p^\times$ is a single $\mathbf Z_p$ from the principal units modulo rational principal units. The decomposition in $K^-_\infty$ has open image: otherwise this tower would be everywhere unramified and abelian, contradicting finiteness of the class group. Indeed a $\mathbf Z_p$-extension is unramified away from $p$ by local class field theory, and local inversion kills the rational uniformizer. Thus the local $p$-degree of $K_m^-$ is $p^{u_m}$, and this accounts for precisely the first $u_m$ wild digits of the unique local anticyclotomic tower. The local abelianization computed in §1 has the same anticyclotomic action since a local lift of the nonidentity automorphism of $K_p/\mathbf Q_p$ reverses the torus to the abelianization depth. To see this last point at finite $b$, the local group lies in the normalizer modulo $p^b$ but one may use the pure normalizer lift: it differs from any prescribed reversing element by a principal error at depth $b$, which is available by the local image theorem. The case $b=\infty$ is immediate.

The local tame subfield is already supplied by $L$. Therefore the decomposition group at the chosen prime of $VA_m/A_m$, as a subgroup of the projective image, is exactly
$$
                 U(b,z),\qquad z=\min(2b,1+u_m).
$$
This uses the intersection with the **local** abelianization. The global quantity $h$ and local quantity $u_m$ need not coincide. In the infinite case with $b=\infty$ this local group is trivial.

## 3. Normal closure and true poles

All the conjugates under the global group must be killed to split every prime over $p$, since $A_m$ is normal over $\mathbf Q$. Their closed span as a normal subgroup is
$$
                 U(\min(b,a+z),\min(z,a+b)).                       \tag{4}
$$
For the inclusion from above, conjugating by the global torus preserves the two spaces and the plane error of depth $a$ has brackets with the two local parts of depths $a+z$ and $a+b$. The same holds for an outside element since it is in the normalizer modulo $p^a$. More explicitly strip off a lift of its normalizer reduction; what remains lies in the principal kernel at $a$. The thresholds in (4) are stable under these operations. For the reverse inclusion the pure local generators give the original thresholds. Commuting global plane elements at $a$ with each of the local parts gives the missing plane or axial leading digit if its threshold is improved. The other component of such a commutator starts after the leading digit. Together with $p$-powering, this proves equality by ordinary depth induction. The formula includes the trivial summands with infinite thresholds.

At a potentially good prime away from $p$ the projective inertia is finite of order prime to $p$, so restriction over $L$ kills it. At a true pole $q$ the projective Tate inertia is conjugate to
$$
                1+p^{t_q}\mathbf Z_p N,\qquad
             t_q=v_p(-v_q(j)),\qquad N^2=0,\quad N\not\equiv0\bmod p.
$$
Here $N$ is traceless and both its axial and plane projections are nonzero modulo $p$: a nonzero pure element of either space is invertible. This inertia is unchanged by $A_m$ as $L$ and the anticyclotomic $p$-tower are both unramified at $q$. Conjugating by all the residual rotations spans all three digits at $t_q$, by the trivial line and irreducible plane decomposition and prime-to-$p$ semisimplicity. Hence the subgroup generated by the conjugates is exactly $U(t_q,t_q)$ by powering and lifting. Killing them all in addition to (4) gives $U(r_m,s_m)$, using $b\ge a$. There are no further archimedean conditions over $K$.

The desired group is consequently
$$
                           U(a,d_m)/U(r_m,s_m).
$$
Counting the two plane and one axial coordinates proves (2). All intersection and closure arguments apply also directly at the infinite layer. For $b=t=\infty$ and finite $m$ the thresholds are $r_m=a+u_m+1$, $s_m=u_m+1$, yielding the asserted eventual formula. If either is finite, both final thresholds are finite at the infinite base. The conclusion is internal to this division tower and imposes no bound on the maximal class tower of an arbitrary base.
