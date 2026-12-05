# A fixed Gaussian alphabet for the full principal cross-correlation of the two original Jacobi measures

Let $K=\mathbf Q(i)$ and take a sufficiently large good split $p=\pi\bar\pi$. Use the fixed underlying original curve $E'$, common ordinary Igusa frame and both *signed original* Jacobi measures $m_{d,a,j}=\mu_{P_d}(a+p^j\mathbf Z_p)$ of R43, R45, R85 and R87. The two rows use the same side $\pi$. Write $q=p^j,\ B_{d,a,j}=\bar\pi^j m_{d,a,j}$. Choose a fixed positive integer $C_0$ such that every product $C_0 B_{137,a,j}B_{219,b,j}$ is an algebraic integer, possible by R85. For every unit class $c\bmod q$ define
$$
 V_{j,c}=\sum_{a\in(\mathbf Z/q)^\times}m_{137,a,j}m_{219,ca,j},\qquad
 U_j(c)=C_0\sum_{a\bmod q} B_{137,a,j}B_{219,ca,j}.
$$
Both belong to $K$: the congruent common Galois action on the two rows changes $a$ by the same unit multiplier. Take $U_0=0$ as the sum over the single zero point. Put $\epsilon=\epsilon_{137,p}\epsilon_{219,p}$, with $\epsilon_{d,p}=(p/d)$ as in R87.

There is a **single finite set** $\mathscr W\subset\mathbf Z[i]$, independent of $p,j,c$, such that
$$
 W_j(c):=\bar\pi^{-j}U_j(c)\in\mathscr W,\qquad
 C_0\bar\pi^j V_{j,c}
 =W_j(c)-\epsilon\,\bar\pi^{-1}W_{j-1}(c\bmod p^{j-1}). \tag{1}
$$
At $j=1$ use $W_0=0$. The actual measure with the cells $V_{j,c}$ is the pushforward, on the two unit restrictions, under $(x,y)\mapsto y/x$. Consequently its principal Mellin transform equals $M_{137}((1+T)^{-1}-1)M_{219}(T)$ in the original signed normalization for these two principal transforms. In particular their orders add. The following compatibility holds for every unit $c$:
$$
 \sum_{c'\equiv c\bmod p^j}V_{j+1,c'}=V_{j,c},\qquad
 \sum_{c'\equiv c\bmod p^j} C_0\bar\pi^{j+2}V_{j+1,c'}
 =\bar\pi\, C_0\bar\pi^{j+1} V_{j,c}. \tag{2}
$$
The sum is over the $p$ lifts. These statements require no hypothesis about $\Sha$, generation by auxiliary rotations or quadratic residue symbol of $137\cdot219$.

### The exact inputs and the paired Weyl sum

R87 (5) is the algebraic equality $B_{d,a,j}=c_{d,p,j}P^{\rm op}_{d,\rm ar}(aS_{d,j})$; the common scalar on each row has absolute value one. The specified generator $S_{d,j}$ has the factor $(4d)^{-1}$ in its numerator in R87. Relative to the common doubled lattice $\Lambda_1=\mathbf Z[i]$, represent each $S_{d,j}$ by $t_d/\alpha$ with a rational unit residue $t_d\bmod q$, where $\alpha=\bar\pi^j=A+iB,\ |\alpha|^2=q$. Indeed $\mathbf Z[i]/(\alpha)\simeq\mathbf Z/q$. We retain the two separate $t_d$. In R85's individual-house supplement, the exact arithmetic value on any such cyclic line is its Weyl-translated original section at zero multiplied by the quadratic chirp. Specifically for the primitive point $1/\alpha$ the chirp exponent $c_d'$ satisfies $4A c_d'\equiv D_d B\bmod q$, $D_d=4d$; at the point $u/\alpha$ it is $c_d'u^2$. These are the formulas immediately after R85 (4). The exact arithmetic phase, not just its modulus, is needed to add the summands.

On $\Lambda=\Lambda_1^2$ put the positive Hermitian form $\langle h,z\rangle=\sum_{\nu=1}^2D_\nu\bar h_\nu z_\nu$, $D_1=4\cdot137,\ D_2=4\cdot219$. The section $F$ is the tensor product of the two R85 functions $P_d(2\Omega z_\nu)$. Denote by $W_z$ the corresponding product of magnetic translations, with R85 convention $W_zW_y=e^{\pi i\,{\rm Im}\langle z,y\rangle}W_{z+y}$. Let $t=(t_{137},ct_{219})$, using integer representatives, and put $w=t/\alpha$. Define $C\bmod q$ by
$$
 4AC\equiv B\sum_\nu D_\nu t_\nu^2\bmod q,\qquad
 G(F)=q^{-1/2}\sum_{a\bmod q}e_q(Ca^2)W_{aw}F. \tag{3}
$$
All these Weyl operators act on entire functions. For inputs invariant under $W_h$, $h\in\Lambda$, the sum is periodic in $a$ since $qw=\bar\alpha t\in\Lambda$ and the two displacements are collinear. By the exact phases just given, $U_j(c)=C_0\,c_{137,p,j}c_{219,p,j}\sqrt q\,G(F)(0)$. Only the modulus of the two common row scalars will be used for (3).

### The new integral polarization and its finite theta spaces

For $h\in\Lambda$ set $L(h)=q\,{\rm Im}\langle h,w\rangle\bmod q$. This character is onto: with $h_\nu=m_\nu+in_\nu$ it is $-\sum_\nu D_\nu t_\nu(Bm_\nu+An_\nu)$, and $p\nmid A D_1 t_1$. Put
$$
 \Lambda'=\{h+kw:\ h\in\Lambda,\ k\in\mathbf Z,\ L(h)=2Ck\bmod q\}.
 \tag{4}
$$
The common sublattice $\ker L$ has index $q$ in both lattices. Indeed each $k\bmod q$ is admitted, and $w$ has exact order $q$ modulo $\Lambda$. Direct Weyl composition shows $W_{h+kw}G(F)=G(F)$ in (4): after shifting $a$ by $k$, the term linear in $a$ is $a(L(h)-2Ck)/q$; the constant sign is $\exp(\pi i k(2Ck-L(h))/q)$. Compute $L(h)$ as the integral lift above. Since $D_\nu$ are even, $2Ck-L(h)$ is both even and divisible by the odd $q$, and this sign is one. Thus the fixed theta multiplier on the new lattice is the same exact Weyl-invariance convention.

At the pair of Gaussian places dividing $q$, reduce at the opposite ideal $(\bar\alpha)$, where $i\equiv A/B\bmod q$ and $\alpha\equiv2A\bmod\bar\alpha$. Then $L(h)=-B\sum D_\nu t_\nu h_{\nu,\bar\alpha}$. Consequently (4) is exactly the lattice whose component at $\alpha$ is $\mathcal O_{(\alpha)}^2+\mathcal O_{(\alpha)}t/\alpha$ (at the place dividing $\alpha$), whose component at $\bar\alpha$ is
$$
 \{z\in\mathcal O_{\bar\alpha}^2:\sum D_\nu t_\nu z_\nu\equiv0\bmod\bar\alpha\},
$$
and which is unchanged elsewhere. Here the subscripts on the local rings specify the prime dividing the written ideal. Inclusion follows directly from (4) and the congruence for $C$; equality follows since one local index is $q$ upwards and the other $q$ downwards, in agreement with the covolume already computed. This description proves Gaussian stability. The two components are dual under the original Hermitian pairing at this split prime, as the extra vector $t/\alpha$ pairs integrally exactly with the displayed linear congruence. At all other primes the given lattice stays integral. Thus $\langle z,z'\rangle\in\mathbf Z[i]$ on $\Lambda'$, and $\langle z,z\rangle\ge1$ for nonzero $z$. No division by $\sum D_\nu t_\nu^2$ occurred.

For $a\ne a'\bmod q$, $W_{aw}F$ and $W_{a'w}F$ are orthogonal on the common torus for $\ker L$. Its finite translation group $\Lambda/\ker L$ acts by unitary Weyl operators, with respective characters $h\mapsto e_q(a L(h)),e_q(a'L(h))$; surjectivity separates them. Each has the same normalized $L^2$ norm as $F$, by invariance of the Gaussian metric under Weyl translation. With Haar probability on each torus, pullback to the common finite covering preserves the norm. Therefore (3) is an isometry from the original theta space into the one for $\Lambda'$.

Only finitely many unitary isometry types of $\Lambda'$ occur. Here is an elementary verification. The real covolume is fixed and the positive shortest squared length is at least one. Minkowski's successive minima give four independent lattice vectors of bounded length, and their span has index bounded by the covolume ratio. Hence there is an integral basis of bounded length (adjoin lifts in the bounded fundamental parallelepiped, or use the finitely many superlattices of a given bounded index in an abstract rank-four lattice). The real and imaginary parts of the Hermitian Gram entries of this basis are bounded integers. Two bases having identical Hermitian Gram matrix are related by a complex-linear unitary map: their linear spans over $\mathbf C$ are the full space and the Gram matrix determines the complex linear relations as its kernel. This proves the assertion. It also immediately gives $|U_j(c)|\ll\sqrt q$ by equivalence of point-evaluation and $L^2$ norms on each one of finitely many finite-dimensional theta spaces.

In fact there is only a finite set of possible values for $|U_j(c)|/\sqrt q$. For the details let $\Lambda^\vee=\{u:\operatorname{Im}\langle u,\Lambda\rangle\subset\mathbf Z\}=D^{-1}\Lambda$, $D=\mathrm{diag}(D_1,D_2)$. For any one of the four fixed generators $u$ of $\Lambda^\vee/\Lambda$, surjectivity of $L$ on $2\Lambda$ supplies $h\in2\Lambda$ with $\operatorname{Im}\langle u+h,w\rangle\in\mathbf Z$. The character $q\operatorname{Im}\langle u,w\rangle$ is an integer because $D u\in\Lambda$. Now $W_{u+h}$ commutes with every $W_{aw}$, and $W_{u+h}F'=W_uF'$ for every original section $F'$, since $h\in2\Lambda$. Also $u+h\in(\Lambda')^\vee$ directly from (4). We obtain the true intertwining identity
$$
                 G W_u=W_{u+h}G. \tag{5}
$$
Identify the new lattice by a unitary map with one of the finitely many representatives. Each image of $u+h$, modulo twice the representative lattice, has only finitely many possibilities. Modulo twice the lattice is sufficient for equality of the Weyl operators, including their sign.

Both theta spaces have the same dimension $D_1D_2$. One elementary form of the usual theta dimension argument is to take a symplectic elementary-divisor basis for the integral alternating form $\operatorname{Im}\langle\, ,\,\rangle$ on a lattice. The two periods on an isotropic half can be made true periods after multiplying by an exponential of a holomorphic quadratic and a linear form. Fourier expansion for these periods is unique. The other two period equations identify the Fourier coefficients separated by the elementary divisors; hence the dimension is at most their product, the absolute Pfaffian of the form. The Pfaffian has not changed because the real covolume is unchanged. On the original product lattice the two one-dimensional bases of R87 give exactly $D_1D_2$ independent products. The isometry gives the reverse dimension bound for the new lattice. On the original space the Weyl generators act irreducibly: on each factor the two operators cyclically permute $D_\nu$ one-dimensional eigenspaces by the primitive commutator, as proved in R87, and their tensor product has scalar commutant. Thus two identified isometries with the same finite list in (5) differ by a scalar of absolute value one. Point evaluation at zero is unchanged by unitary changes of variables. This proves the asserted finiteness of moduli. In particular
$$
                p^{-j}U_j(c)\overline{U_j(c)}\quad
                \hbox{lies in a fixed finite subset of }\mathbf Q_{\ge0}. \tag{6}
$$

### The trace ideal selects the orientation and gives the exact stabilization

Let $L_j=K(E'[\bar\pi^j])$. The Galois action on the unit labels of each row is multiplication by the same element of $(\mathbf Z/p^j)^\times$, by the common ordinary formal Fourier construction of R85 or R87 (5). At $\bar\pi$, the connected Lubin–Tate division extension is totally ramified of degree $\varphi(p^j)$. Thus this multiplication action is transitive and its full global Galois group is $(\mathbf Z/p^j)^\times$. In particular
$$
 C_0\sum_{a\in(\mathbf Z/q)^\times}B_{137,a,j}B_{219,ca,j}
  =\operatorname{Tr}_{L_j/K}(C_0 B_{137,1,j}B_{219,c,j})
  \ \in\ \bar\pi^{j-1}\mathbf Z[i]. \tag{7}
$$
For clarity, the local different in valuation normalized to a uniformizer upstairs has exponent $j\varphi(p^j)-p^{j-1}$. One may compute it after unramified base change to the multiplicative formal group, which has the same different; the derivative of $\Phi_{p^j}(X)$ at a primitive root gives precisely $j\varphi(p^j)-p^{j-1}$. Equivalently, the Lubin–Tate ramification filtration gives the same expression without changing uniformizer. The trace of the local integer ring is $\bar\pi^{\lfloor(j\varphi(p^j)-p^{j-1})/\varphi(p^j)\rfloor}=\bar\pi^{j-1}$, by the trace-dual different ideal. Away from $\bar\pi$ ordinary integrality follows from R85's fixed $C_0$. The full sum $U_j(c)$ is itself a Gaussian integer by its invariant Galois permutation.

The actual annulus relation R87 uses in its proof of (6) is
$$
 B_{d,pa,j}=\epsilon_{d,p} B_{d,[\bar\pi_\pi^2 a],j-1}.
$$
Here $\bar\pi_\pi$ is the image in $\mathbf Z_p^\times$ at the other place. Both rows have the identical multiplier on $a$, independent of $d$. Reindexing the complete sum over multiples of $p$ therefore preserves the ratio $c$. For every lift $c'$ of $c$,
$$
 U_{j+1}(c')-\epsilon U_j(c)
   =C_0\sum_{a\in(\mathbf Z/p^{j+1})^\times}B_{137,a,j+1}B_{219,c'a,j+1}
   \in\bar\pi^j\mathbf Z[i]. \tag{8}
$$
This equality includes the layer above $j=0$, for which the term at the origin is zero.

Discard the finitely many primes appearing in the positive rational numbers in (6). Unique factorization in $\mathbf Z[i]$ now gives, for each nonzero $U_j(c)$,
$$
 U_j(c)=\lambda \pi^{j-r}\bar\pi^{r},\qquad 0\le r\le j,
$$
where $\lambda$ is in a fixed finite set of nonzero Gaussian integers. To justify the integral leftover explicitly, a nonzero rational value in (6) with denominator greater than one cannot occur at such a prime: that denominator is prime to $p$, whereas $U_j\overline{U_j}$ is an integer. The occurring norm ratio is therefore a fixed positive integer prime to $p$. Unique factorization gives two valuations summing to $j$, and the remaining Gaussian integer has that fixed norm. There are only finitely many such Gaussian integers. If $r<j$, follow any infinite compatible sequence of lifts of $c$. By (8) the valuation at $\bar\pi$ stays exactly $r$ at every subsequent term, and all are nonzero. There are therefore $\lambda_k$ in that fixed finite set with
$$
 \bar\pi^{j+k-1-r}\mid \pi\lambda_k-\epsilon\lambda_{k-1}
 \quad(k\ge1).
$$
For fixed $p$ these differences take only finitely many values. The divisibility growing to infinity forces exact zero for every sufficiently large $k$. Iterating would force norms of the nonzero $\lambda_k$ to decrease by the factor $p$ at each step, a contradiction. Thus $r=j$, and every $W_j(c)$ belongs to the fixed set consisting of these $\lambda$'s and zero. Subtract the multiples-of-$p$ sum once more to obtain (1). Finally (2) follows directly by partition of clopen sets for the original product measure under $y/x$, without adding or removing any Euler factor. The finite alphabet by itself neither gives a finite-state description of the entire tree nor proves any first derivative nonzero.


### The exact tree relation for this same finite alphabet

Equations (1) and (2), with exactly $p$ lifts of a unit class, give
$$
 \sum_{c'\equiv c\bmod p^j}W_{j+1}(c')
   =(\bar\pi+\epsilon\pi)W_j(c)
      -\epsilon W_{j-1}(c\bmod p^{j-1}) \qquad(j\ge1).
 \tag{9}
$$
Indeed substitute (1) in the first equality of (2) and multiply by $C_0\bar\pi^{j+1}$; the duplicated parent term is $\epsilon(p/\bar\pi)W_j=\epsilon\pi W_j$. At the root the original unit masses both vanish, so the product measure has total mass zero and
$$
                  \sum_{c\in(\mathbf Z/p)^\times}W_1(c)=0.
 \tag{10}
$$
The finite alphabet and (9)–(10) are simultaneous constraints on the same actual tree. They do not specify its labels by finitely many states. In particular no arbitrary solution of (9) is substituted for the original signed measure, and no conclusion about its first nonzero principal coefficient is inferred from these relations alone.

### Registered sources and unchanged arithmetic target

All source labels, signed phases, and ordinary local coordinates are the registered [R85 integral opposite-division tower](R85-the-original-signed-fourier-cells-as-a-bounded-height-opposite-division-tower.md), [R85 uniform-house supplement](R85-supplement-a-uniform-house-bound-for-every-original-signed-cell.md), and [R87 exact signed reciprocity](R87-exact-signed-fourier-reciprocity-with-the-same-original-jacobi-section.md); the annular identity is R45 as used there. This note applies these exact one-row inputs to the two distinct original rows together and proves the new two-row polarization and finite-orbit claims in full. It retains the principal product after inversion of the first Mellin variable. Simultaneous infinitude of the two usual primary Tate–Shafarevich groups forces order at least four of that product, by the registered R86–R94 comparison. Excluding that order for infinitely many primes remains unproved here.
