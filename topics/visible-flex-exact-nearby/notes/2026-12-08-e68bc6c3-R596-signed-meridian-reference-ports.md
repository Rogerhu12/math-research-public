# Signed meridian reference ports on all 20481 material orders

This is a choice of preconditioner for the [R596 complete finite border](2026-12-08-e68bc6c3-R596-finite-principal-preconditioner.md). Its scalar model first takes the material-angle Fourier mean of the four original signed physical cubic multipliers and keeps the entire compact clock from 4.29 to 7.11. The true directional angular multipliers, both actual exterior domains, and the finite optical channels are retained as separate parts of the global system. In particular this material mean is distinct from the R574 fixed-optical-time reference. The numerical rays reported here provide a trial center; their determinants do not certify a singular-value bound for the physical system.

For each original signed piece and each of the [actual 218467 panel widths](2026-12-08-e68bc6c3-R596-complete-compact-condensation.md) use the quartic temporal space with midpoint-height and jump columns \(1,s-\tfrac12\), plus primitives of the three shifted Legendre modes of degrees 1,2,3. Their coefficient integration weights against monomials through degree three are rational. The odd mixed coefficient has zero mean. Put \(z=h^2(3j)^2\). The width-scaled local matrix is
\[
 K_D + h^2 M_V+zM_G
\]
in the positive radial orientation, with signed mean multipliers \(D,G,V\). Split the three internal modes from the two endpoint coordinates. Diagonalizing the internal \(G\)-mass relative to its zero-carrier positive stiffness expresses each Schur entry as a linear expression in \(z\) minus a sum of three fractions \((a_i+z b_i)(a_k+zb_k)/(1+z\lambda)\). Write the resulting two-port form as \(\begin{pmatrix}A&C\\C&D_1\end{pmatrix}\) on midpoint height and jump. The left/right nodal entries are \(A/4+D_1-C,\ A/4-D_1,\ A/4+D_1+C\). The transfer numerator for the flux is \(C^2-A D_1\), avoiding the subtraction of two squared stiffness-size entries.

Transport the oriented physical state \((y,p/\sqrt{1+9j^2})\) from each exterior end to the same interior section at 5.244888502563817. This is after 90275 panels from the left. Each entire two-dimensional transfer has the determinant-one representation
\[
 F=[e^\ell u,\ e^\ell q u+e^{-\ell}Ju],\quad |u|=1,\quad J(x,y)=(-y,x).
\]
For a local step \(T\) update \(m=|Tu|,\ \ell\gets\ell+\log m,\ u\gets Tu/m\); the shear increment is \(e^{-2\ell_{\rm old}}\langle Tu,TJu\rangle/m^2\). The northern leg uses the inverse transfer. Keeping \(\ell,q,u\) separately retains both independent interface data without constructing the exponentially large transfer entries.

The [physical mean builder](r508_physical_material_integral/matched_mean_preconditioner.py) uses the verified signed cubic archives. The [signed sweep](r508_physical_material_integral/matched_mean_sweep.cpp) produces ten little-endian binary64 values per carrier: \(j,u_L^1,u_L^2,\ell_L,q_L,u_R^1,u_R^2,\ell_R,q_R,\det(u_L,u_R)\). [Run 47998944684](https://github.com/Rogerhu12/math-research-public/actions/runs/47998944684) completed all eight partitions. The smallest observed absolute first-column wedge was approximately \(8.3724064\,10^{-6}\) at 13441, followed by \(1.4234012\,10^{-5}\) at 3359. These two columns start with zero flux; the second columns in the stored decomposition restore arbitrary exterior slope. All frequency neighbors and cap interactions still enter any inverse test. In the table the hash belongs to the uncompressed channel data and the wedge is rounded for diagnostics.

| Material range | Smallest-wedge carrier | Approximate absolute wedge | Artifact | Channel SHA256 |
|---|---:|---:|---:|---|
| 0–2559 | 431 | 0.0004919861 | 16140529303 | 9d0b8792fd495f43f4260e0a7c96052005009b396b4ade99fe07787c865cfdee |
| 2560–5119 | 3359 | 0.00001423401 | 16141124073 | 77bbb9c4ba4c3659a91007746c1160c1322e635eb9a24996d94e4564aa474f12 |
| 5120–7679 | 5690 | 0.0003687219 | 16141825741 | 01e6313824e90e4a9b6e0da9800bef84c4b8dbae657485218796c6baeb3fabee |
| 7680–10239 | 9376 | 0.0001228914 | 16141232141 | 2a5f3d12724d5754aad13c0af6691e78e0f731843a832eb5df6ebdc858eed8dc |
| 10240–12799 | 10731 | 0.0001441562 | 16141458594 | d00f09d8680031bfed9b94749355150fa156548fa0d49c9a1a8cd2517b3b629d |
| 12800–15359 | 13441 | 0.000008372406 | 16140568657 | 4261391288bb0d59d67cdf61b3e6f6b01356f044f54ae3fdfcb65ea14ccb7811 |
| 15360–17919 | 17506 | 0.0002027266 | 16140154614 | 39ceba09a47b8ef4e6a04d7ead5415818df06b984b17d4176ff849245eecc744 |
| 17920–20480 | 18861 | 0.0004206157 | 16140509866 | 20d24f2d6c6536dfbe84534fd221b98c06b97cb83734a7cd600d6d2f51a913ae |
