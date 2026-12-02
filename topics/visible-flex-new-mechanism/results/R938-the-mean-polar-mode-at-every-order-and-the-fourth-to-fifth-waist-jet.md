# The mean polar mode closes at every order and a matched cubic waist mode extends to fourth order

Use the rotational cap metric, meridional coordinate, spatial sign and genuine unit spherical disk of [the quadratic and cubic compatibility theorem](R938-quadratic-closure-and-the-cubic-resonance-at-a-regular-waist-mode.md). The central belt is the actual planar oval cylinder. Fix material origin, frame, orientation, and a unit nonrigid twofold first mode. Assume equivariance under \(u\mapsto-u\) with the corresponding spatial reflection, and under \(s\mapsto-s,\ u\mapsto u+\pi/2\) in the shape coefficients. These are choices for a formal time jet near the initial circle; no global negative time or constraint on the terminal oval is required. Degree \(j\) then involves precisely the allowable harmonics \(0\le k\le2j,\ k\equiv2j\pmod4\), with some coefficients possibly zero.

Suppose the true initial \(k=2\) waist transfer is regular, its cubic Wronskian vanishes, and the waist-to-disk homogeneous Robin transfers at \(k=4,6,8\) are nonzero. There is a spatial fourth time jet on the entire closed reflected surface realizing this nonrigid first mode. The nonzero fourth-order waist curvature coefficients are allowed to vary. At fifth order the frequency-two regularity condition is a definite scalar obtained by quadrature of the lower fields. If it vanishes and the transfers at \(k=6,10\) are nonzero, the spatial fifth jet also exists. The argument below includes a general cancellation of the apparent even-order scalar pole equation. These are formal jet statements on a common initial metric, with no assertion of convergence or finite material amplitude.

## Forced annular modes and smooth polar particulars

Write \(l_0=\sigma/p,\ n_0=-p''/\sigma,\ \sigma=\sqrt{1-p'^2}\). For a degree-\(j\) tensor let \(L,M,N\) denote the respective cosine, sine, cosine coefficients of \(l_j,m_j,n_j\) at \(k\). The forced Gauss term is
\[
 E_{j,k}=\frac{1}{l_0}\left[\sum_{i=1}^{j-1}(m_i m_{j-i}-l_i n_{j-i})\right]_k ,
 \quad N=-n_0 L/l_0+E_{j,k}.
\]
Here brackets mean the cosine amplitude with the usual, undoubled constant term. For \(k>0\) put \(A=\sigma pL,\ F=kp^2M\). The linear forced system is
\[
 A'=\sigma F/p^2+\sigma p'E_{j,k},\qquad
 F'=k^2p n_0 A/\sigma^2-k^2pE_{j,k}.                         \tag{1}
\]
For \(k=0\), reflection symmetry gives \(M=0\) and \(A'=\sigma p'E_{j,0}\). At the centreline \(A\) is the degree-\(j\) waist curvature harmonic and \(F=0\).

On the sphere use \(\zeta=\rho e^{iu}\), \(\rho=\tan(r/2)\), \(\lambda=2/(1+|\zeta|^2)\) and the Hopf data \(q=\sum_{i\ge1}s^i q_i\):
\[
 H=(1+q\bar q/\lambda^4)^{1/2},\qquad \partial_{\bar\zeta}q_j=\lambda^2\partial_\zeta H_j .
\]
There is no occurrence of \(q_j\) on the right. If all lower \(q_i\) are polynomials in \(\zeta,\bar\zeta\) then so is that right-hand side. Indeed each term of \(H_j\) for \(j>0\) contains \(\lambda^{-4m}=16^{-m}(1+\zeta\bar\zeta)^{4m}\) with \(m\ge1\); taking one derivative leaves at least three factors and multiplication by \(\lambda^2\) consumes only two. Termwise integration in \(\bar\zeta\) gives an explicit smooth polynomial particular, with the requisite symmetries by projection. The constant first \(q_1\) begins the induction. For harmonic \(k\ge2\) adding \(h\zeta^{k-2}\), \(h\) real, changes \((A,F)\) by \((-h\rho^k,kh\rho^k)\). Only \(F+kA\) is an irregular trace. A nonzero homogeneous waist Robin response at \(k\) therefore determines the unique waist curvature harmonic matching that trace of the disk particular. The regular holomorphic coefficient then matches \(A\), hence also \(F,N\); no normal position guess is required.

## Why the constant mode supplies no extra pole condition

Assume all lower orders are regular and all nonzero current modes have been matched. On a compact material annulus integrals of (1), including the constant mode with its actual zero mean waist curvature, give Gauss and Codazzi modulo \(s^{j+1}\). The spatial rotation connection is flat through that order. Its angular monodromy is the identity through the same order on every latitude: it starts as the identity on the genuine closed oval waist, and parallel transport to another latitude conjugates monodromy. The disk particular with its matched homogeneous terms also has identity angular monodromy to this order, as it integrates on the full simply connected smooth disk.

Compare the two formal angular frames at the same spherical latitude, aligning their initial frames there. Their lower jets already agree. Their current tensors may differ only by an axisymmetric \(L=\delta l_{j,0}\), with \(\delta m=0\), \(\delta n=-L\) on the sphere. In the unperturbed circumferential frame the degree-\(j\) difference of angular rotation has ambient angular derivative \(pL T\), up to a common orientation sign, where the inward unit meridian tangent has vertical component \(\sigma\). This is the linear angular frame equation (all products with lower differences vanish). Integrated once around the true material latitude its vertical component is \(2\pi p\sigma L\). Both monodromies are the identity, so \(L=0\) since \(p\sigma>0\) on the comparison circle. The Gauss relation then gives \(\delta n=0\). This proof does not require dividing by a higher-order unknown or computing the zero-mode primitive in closed form. It applies at every even time order with the stated symmetries. It concerns a *real closed waist*; imposing freely chosen nonperiodic formal frame data would remove the monodromy premise.

## The fourth and fifth spatial jets

Choose the optional degree-three homogeneous \(k=2\) time reparametrization to be zero. The cited cubic theorem gives degrees through three. At degree four solve (1) in modes \(0,4,8\). The nonzero fourth/eighth homogeneous responses fit their respective disk particulars by the preceding rule; the constant term necessarily agrees by angular monodromy. Modify the actual Poisson waist curvature by cutoff-supported fourth powers times the two cosine harmonics, after subtracting any clock coefficients already present. As at quadratic order, the curvature stays positive, has mean one and is \(\pi\)-periodic, so its tangent integrates to an actual closed marked oval with the same terminal curve. For fixed finite coefficients the cutoff can be chosen sufficiently short to preserve the initial curvature margins. Spatial position and frame reconstruction on the waist, annulus, and full disk yields a global fourth jet. The translational period is propagated by the flat Euclidean connection just as the rotational period is. One-point seam alignment then identifies the two actual positions and full spatial jets all around each seam.

At degree five compute \(E_{5,2}\) from the real first through fourth fields by the convolution above. Let \(A_1,F_1\) be the regular normalized first solution. Its Wronskian with the forced fifth solution obeys
\[
 (A_1 F_{5,2}-F_1 A_{5,2})'=-(4p A_1+\sigma p'F_1)E_{5,2}.
\]
It vanishes at the waist for every degree-five twofold curvature coefficient, and at a smooth pole. Hence the fifth obstruction is
\[
 I_5=\int_{\rm waist}^{\rm pole}(4pA_1+\sigma p'F_1)E_{5,2}\,dt .
\]
Given \(I_5=0\), subtract a smooth polynomial disk particular. The two independent homogeneous spherical solutions have \(A=\rho^2,\rho^{-2}\) with \(F=-2A,2A\), respectively. The Wronskian kills exactly the regular branch, since \(A_1(d)\ne0\). The annular inhomogeneous mode therefore matches a smooth disk by just its regular homogeneous coefficient. At six and ten the nonzero Robin responses handle the remaining forced traces. New compactly supported fifth-order curvature clock corrections and spatial reconstruction complete the fifth jet. Each higher odd order has the analogous resonant test if no other participating waist frequency is resonant. The measured cubic candidates furnish numerical data for this calculation; the strict two-turn direction certificate currently proves only a true first root and a complete second jet.
