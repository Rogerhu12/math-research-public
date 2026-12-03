# R56 supplement. Integral theta transfer and simultaneous unit masses on the genuine cylinders

**已证明（R56 补充）。** Keep the actual $A,L,s=\Psi,\nu=\widehat\nu_p$, Igusa coordinate, and the labelled sections $S_a$ of R54/R56 on either row. Choose one fixed finite Galois number field $k$ defining both elliptic curves, their Gaussian actions, their algebraic differentials and theta sections in the rigidifications below, all individual support points of their fixed zero divisors $D_s$, and their full 2-torsion. Enlarge $k$ to include the original full Gaussian ray field and its conjugates. Omit a fixed finite set of rational primes of ramification, bad reduction, denominator or degenerate reduction of these fixed data, and primes dividing the fixed theta degrees. For a remaining ordinary full-ray prime $p$ use the prescribed embedding and let $f_p$ be the residue degree of $k$ there. With $v_p(p)=1$, the actual masses satisfy
$$
  v_p\bigl(\nu(a+p^n\mathbf Z_p)\bigr)=0
  \quad\text{if }a\not\equiv0\bmod p^n,\quad n-v_p(a)\ge f_p.   \tag{1}
$$
At any such $p$ this includes ALL unit cylinders at depths $n\ge[k:\mathbf Q]$. On the fixed positive-density set of primes splitting completely in $k$, every nonzero residue cylinder at **every** depth is a unit for **both original rows simultaneously**. The zero residue cylinder at every depth still has mass zero.

**The actual integral rigidification.** Write $m=\deg L$, $Z$ for the logarithm in the specified algebraic differential, and use R56(4), $s(Z)=\sigma_\Lambda(Z)^m R(Q)$. The map from $\mathscr L=\mathcal O_A(m[O])$ to the reduced complex theta presentation sends a meromorphic representative $R$ to $\sigma_\Lambda^m R$. Choose an algebraic local parameter $w$ with $w=Z+O(Z^2)$ in the fixed differential. This can be done using the standard parameter $-x/y$ in a compatible short Weierstrass model and a fixed scale if needed. The local generator $e=w^{-m}$ of $\mathscr L$ has reduced representative tending to 1 at the origin, since $\sigma_\Lambda'(0)=1$. Its value gives the algebraic rigidification used here. Over the good DVR $\mathscr O$ at $p$, take the smooth proper abelian scheme $\mathscr A$, the same section $O$, and the line $\mathscr L=\mathcal O_{\mathscr A}(m[O])$. Away from finitely many primes $e$ is an integral generator at the zero section. The fixed algebraic section $R$ extends integrally with nonzero reduction and its zero divisor is the closure of $D_s$: extend the fixed data and their divisor over the localization of the integers at finitely many primes, or observe that the finitely many vertical components of the fixed divisor may be excluded.

For $\gamma=\pi^n$ or $\bar\pi^n$, $N=p^n$, the particular characteristic-zero isomorphism
$$
 i_\gamma:[\gamma]^*\mathscr L\longrightarrow\mathscr L^{\otimes N}
$$
used in R56 is the identity of the two *reduced* theta presentations $j_{\gamma\lambda}(\gamma Z)=j_\lambda(Z)^N$. Algebraically its multiplier on meromorphic representatives is
$$
 \frac{\sigma_\Lambda(\gamma Z)^m}{\sigma_\Lambda(Z)^{mN}}
       =(\gamma d_\gamma(Q))^m .
$$
It is rational by R56 and sends the pulled-back frame $[\gamma]^*e$ to a multiple of $e^N$ whose value at $O$ is
$$
 \left.\frac{\sigma_\Lambda(\gamma Z)^m}
                  {\sigma_\Lambda(Z)^{mN}}\,
       w([\gamma]Q)^{-m}\,w(Q)^{mN}\right|_{Q=O}=1.             \tag{2}
$$
Here $\sigma_\Lambda(\gamma Z)\sim\gamma Z$ and $w([\gamma]Q)\sim\gamma Z$, even for the connected isogeny. In particular the apparent differential factor $\gamma^m$ is actually canceled in the specified frames.

Both Gaussian endomorphisms extend over the abelian scheme at good reduction. In the line of homomorphisms between the two integral invertible sheaves, the divisor of the generic isomorphism $i_\gamma$ is supported on the special fiber. The total model is regular and that fiber is integral, so the divisor is $c$ times the special fiber for an integer $c$; multiplication by a uniformizer to the power $-c$ makes the map an everywhere invertible integral isomorphism. Comparing its value on the two **integral rigidified** fibers at $O$ with (2) forces $c=0$. This argument works separately for every $n$ without excluding any prime depending on $n$.

**Valuation of the actual mass.** All the statements persist on finite extensions containing the torsion labels. For $h\in H=A[\bar\pi^n]$, the identity $[\bar\pi^n]\circ t_h=[\bar\pi^n]$ gives the integral canonical translation linearization on the pullback of $\mathscr L$. Transport it by $i_{\bar\pi^n}$. The resulting integral isomorphism of fibers is precisely $T_h$ of R56(9), because both have that particular descent, not merely the same translation commutator. The identification of $B_n=[\pi^n]^*s$ with a section of $\mathscr L^{\otimes N}$ is $i_{\pi^n}$, also integral. The exact identities R56(7)–(9) therefore yield
$$
  \nu(a+p^n\mathbf Z_p)=S_a(O)
        =\bar\pi^{-n}(T_{h_a} B_n)(O),                           \tag{3}
$$
where $\bar\pi^{-n}$ is a unit. In particular its valuation equals that of the value of the **original integral section** $s$ at $[\pi^n]h_a$, measured in any integral local frame. This incorporates the original $c_0$ in $\widehat\nu_p$; the R56 Fourier projector with denominator $p^n$ has already been evaluated in the exact equality (3). No further scaling of $\nu$ or its cylinders is being made. For a nonzero mass, this also expresses its valuation as the local intersection multiplicity with $D_s$, with the absolute normalization $v_p(p)=1$.

The group $H$ is finite étale at this ordinary prime. Reduction therefore preserves the exact order $p^{n-v_p(a)}$ of $[\pi^n]h_a$ for $a\ne0\bmod p^n$, since $[\pi^n]$ is an automorphism on $H$. Every support point of the fixed $D_s$ reduces into $\mathscr A(\mathbf F_{p^{f_p}})$. Write $q=p^{f_p}$. Hasse gives $0<\#\mathscr A(\mathbf F_q)<2q$ at the stated sufficiently large primes. This number is even because $k$ contains the full 2-torsion, whereas $q$ is odd. Hence $q$ does not divide it. A point of order at least $p^{f_p}$ that is a power of $p$ cannot belong to that finite group. For the indices in (1) the reduction of $[\pi^n]h_a$ consequently avoids the reduction of $D_s$; (3) is a unit. For $a=0$, $h_0=0$ and $s(0)=0$. Finally apply Chebotarev to the identity conjugacy class of the one fixed Galois extension $k/\mathbf Q$. Its splitting condition implies the prescribed ordinary full-ray condition and $f_p=1$, proving the simultaneous assertion.

The original ordinary derivative tests the sum of unit masses with the varying weight $\log_p(y)/\log_p(1+p)$. Equation (1) excludes zero residues of individual deep masses and imposes no noncancellation condition on those weighted sums.


Complete inputs: [R54 fixed section and original measure](R54-fixed-positive-gaussian-theta-section-and-original-ordinary-derivative.md), [R56 exact theta group and cylinder formula](R56-fixed-theta-group-transfer-of-every-original-ordinary-cylinder.md).
