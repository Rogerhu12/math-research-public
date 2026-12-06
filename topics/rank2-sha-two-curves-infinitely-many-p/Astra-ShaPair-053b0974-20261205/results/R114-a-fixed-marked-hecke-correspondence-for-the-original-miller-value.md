# A fixed marked Hecke correspondence for the original 137 Miller value

Let $K=\mathbf Q(i)$, $E=E_{137}$, and use the original $137\times1$ representation $\Pi=\operatorname{AI}_K^{\mathbf Q}(\rho\eta^c)$, where $\eta((\alpha))=(\alpha\bmod\lambda_{137}/137)$. Put $n=32\cdot137$ and $X=X_1(n)$. The two marked points and the torus correction are

$$

 P=(-3136/25,77112/125),\qquad T=[i](-38025/289,2151240/4913),
 \qquad c=(1073-840i)/(1073+840i).

$$

For a good split prime $Q$ write $a_Q=Q+1-\#E(\mathbf F_Q)$, $N_Q=Q+1-a_Q$, and $Z_Q=c^{N_Q}f_{N_Q,P}(T)/f_{N_Q,P}(-T)$, with the Gaussian embedding fixed in the Miller comparison. Here $\operatorname{div} f_{N_Q,P}=N_Q([P]-[O])$ in characteristic $Q$.

There are a fixed finite Galois extension $L/\mathbf Q$, a map $\varphi:X_L\to E_L$ through the cotangent and Jacobian quotient for $\Pi$, and two fixed $L$-points $x,x_0$ with $\varphi(x)=P,\ \varphi(x_0)=O$. For every sufficiently large prime $Q$ splitting completely in $L$, set $B_Q=T_Q-a_Q$, with the unnormalized degree-$Q+1$ correspondence. There are rational functions $m_Q$ on $E_L$ and $v_Q$ on $X_L$, unique up to constants, such that

$$

 \operatorname{div}m_Q=\varphi_*B_Q([x]-[x_0]),\qquad
 \operatorname{div}v_Q=B_Q^t\varphi^*([T]-[-T]),                                  \tag{1}

$$


$$

 d\log v_Q=B_Q^t\varphi^*\left(\frac{y_T\,dx}{y(x-x_T)}\right),\qquad
 \frac{v_Q(x)}{v_Q(x_0)}=\frac{m_Q(T)}{m_Q(-T)},\qquad
 c^{N_Q}\frac{v_Q(x)}{v_Q(x_0)}\equiv Z_Q\pmod{\mathfrak Q}.                      \tag{2}

$$

The $x,y$ inside the differential are Weierstrass coordinates. The two ratios have valuation zero. The prime $\mathfrak Q\mid Q$ is taken above the prescribed embedding of $K$. The fully split condition puts this assertion on the plus branch with $\xi=1$.

**The fixed quotient and marks.** Let $A_\Pi$ be the newform quotient of $J_1(n)$. Its coefficient field is contained in $K$. The series at a split prime has the two algebraic CM terms, a primary generator and its conjugate times the finite signs. At 5 those signs are opposite since $(5/137)=-1$, and either primary factor has imaginary part of absolute value 2. This gives $a_5(\Pi)=\pm4i$ and coefficient field $K$. Over $K$ the two-dimensional representation attached to one embedding of the newform separates into the CM character of $E_1$ times $\eta^c$ and its conjugate. For the other coefficient embedding the same two CM types occur up to finite characters. On a fixed finite extension containing $K$ that kills these characters and the quadratic twist from $E_1$ to $E$, the four-dimensional rational Tate module of $A_\Pi$ consists of two copies of that of $E$. One can check this at a single rational Tate prime split in $K$. The isogeny theorem then gives $A_\Pi\sim E^2$ over this fixed extension. A nonzero homomorphism $A_\Pi\to E$ after clearing its fixed isogeny denominator gives a nonconstant map from $X$ using the Abel–Jacobi map. Translate its value at a fixed algebraic point $x_0$ to $O$; its surjectivity supplies a fixed algebraic $x$ above $P$. Enlarge $L$ once to contain the maps and marks, all the old finite character fields, and $\mathbf Q(\mu_n)$, and take the normal closure. At a completely split $Q$, each old character is trivial and $a_Q(\Pi)=a_Q(E_1)=a_Q(E)$ as a rational integer. The operator $T_Q$ on the entire quotient is therefore $[a_Q]$. The diamond at $Q$ acts trivially, so the transpose equals $T_Q$.

Both divisors in (1) have degree zero and zero Jacobian class. For the second use the transpose of the relation $\varphi_*B_Q=0$ on Jacobians with their canonical polarizations. The functions descend to $L$, by Hilbert 90 or by descent of a rational principal divisor. With the standard CM-newform construction this argument only uses the finite twist and isogeny fields once. The same fixed $L$ may be adjoined to the old base in the R112 Kummer selection, with its finite exceptional set of study primes.

**Reduction.** For $Q\nmid n$ the special correspondence, as a cycle, is the graph of Frobenius plus its transpose composed with the $Q$-diamond. For a section reducing to an $\mathbf F_Q$-point $y$, its image cycle for $Q\equiv1\bmod n$ is $[y]+Q[y]$, including the inseparable degree of the transposed graph. This computation holds on the compactified curve. Thus the first divisor in (1) specializes exactly to $N_Q([P]-[O])$. The smooth proper model of $E$ has one geometric special-fibre component. Multiply $m_Q$ by a local field constant to remove its vertical divisor; its nonzero reduction is a scalar multiple of $f_{N_Q,P}$. Exclude the fixed primes of bad reduction, the primes of failure of spread-out of the fixed maps and marks, the primes dividing the numerator or denominator of $c$, and those at which $P$ or $O$ meets $T$ or $-T$, or $T=-T$ after reduction. This is independent of $Q$. The individual neighbour cycles at $x,x_0$ all specialize above $P,O$, respectively. Consequently neither ratio acquires an unaccounted common intersection at the sections used for evaluation. The last part of (2) follows from the characteristic-zero ratio equality below. The two-component correspondence is described by Deligne–Rapoport, *Les schémas de modules de courbes elliptiques*, chs. V–VI, and explicitly for $X_1(n)$ by Diamond–Im, *Modular forms and modular curves*, (8.5.1)–(8.5.2) and §9.3.

**Interchanging the two marked divisors.** Let $\omega_T$ be the differential with residues $+1,-1$ at $T,-T$, respectively, and purely imaginary periods. It differs from $y_T\,dx/[y(x-x_T)]$ by a holomorphic differential. Every pullback by $\varphi$ of a holomorphic differential on $E$ is killed as a differential by $B_Q^t$. The trace of a differential under the finite correspondence preserves the real normalization of periods and takes the residue divisor to its transpose image. Thus $B_Q^t\varphi^*\omega_T-d\log v_Q$ is holomorphic with purely imaginary periods on a compact curve; it is zero. This gives the first equation in (2), including its algebraic normalization.

Take a path from $x_0$ to $x$ avoiding the finitely many relevant divisors in its interior, using the lifted branches with their multiplicities. The image chain in $E$ under $\varphi_* B_Q$ has holomorphic integral zero as a complex number: the pulled-back differential is killed before integration. Choose lifts $z_j$ of the endpoints from these paths with signed multiplicities $b_j$. Then $\sum b_j=0=\sum b_jz_j$. For the sigma function of $E(\mathbf C)$, a constant multiple of $m_Q(z)$ is $\prod_j\sigma(z-z_j)^{b_j}$, since both quasiperiod multipliers vanish. Writing $t$ for a lift of $T$ gives

$$

 \omega_T=d\log\big(\sigma(z-t)/\sigma(z+t)\big)+c_T\,dz.

$$

The holomorphic correction integrates to zero. Exponentiating the integral on the lifted chain and using the oddness of sigma therefore gives $m_Q(t)/m_Q(-t)$. On the original path the same exponential is $v_Q(x)/v_Q(x_0)$ by the differential identity. This also proves independence of every path and scalar used above.

**The angular comparison that remains.** Let $B_{\mathrm{Im},Q}$ be the original product of angular residues from the fixed signed 137 Brandt vector. On this subfamily its proposed identity becomes the concrete comparison of $B_{\mathrm{Im},Q}^4$ with the reduction of $c^{N_Q}v_Q(x)/v_Q(x_0)$. The two characteristic-zero divisors keep the unweighted Hecke correspondence. The Brandt product retains its individual $Q$-directions, their original torus signs and their multiplicative residue labels. A comparison must recover those directions. In particular $K_Q=\mathbf Q_Q\times\mathbf Q_Q$ at these $Q$; it does not embed into the division quaternion algebra over $\mathbf Q_Q$. R108 places the prescribed dyadic toric functional on the Hamilton representation. Merely choosing a preimage $x$ above $P$ supplies no assertion about this functional.

There is also a fixed-field obstruction to a direct application of the R111 old-torsion cycles. For a modulus supported on torsion points of $E_1$, the split torus character pushouts of the generalized Jacobian are classified in $\operatorname{Pic}^0(E_1)$ by degree-zero sums of the marks. They are all torsion, so after an isogeny the semiabelian variety splits. This holds for finite products and for the torus part if the modulus has multiplicities. The extension for $[T]+[-T]$ instead has class $\pm2T$, of infinite order. Pullback under a nonzero elliptic isogeny keeps this class of infinite order, whereas pushout of the old extension has torsion class. Therefore no fixed semiabelian homomorphism of the reduced-modulus old sources to the Miller extension induces a nonzero map on the elliptic quotient. This argument concerns characteristic zero and fixed homomorphisms. The Hecke cycles in (1) vary with $Q$.

References: [Deligne–Rapoport, author’s scan](https://www.math.uni-bonn.de/people/rapoport/myalggeom/preprints/Lesschemas.pdf), [Diamond–Im, §§8.5, 9.3](https://wstein.org/edu/Fall2003/252/references/diamond-im/Diamond-Im-Modular_forms_and_modular_curves.pdf).


The geometric target is the same fixed lift as in [R112](R112-auxiliary-primes-detecting-the-fixed-generalized-jacobian-point.md), and its fixed quartic expression is [R113](R113-a-fixed-quartic-character-table-for-the-generalized-jacobian.md). Enlarging the fixed Kummer base to the field $L$ in this proof preserves the proof of R112 after deleting finitely many study primes. In particular the fully split subfamily is still sufficient if its original angular comparison is established.
