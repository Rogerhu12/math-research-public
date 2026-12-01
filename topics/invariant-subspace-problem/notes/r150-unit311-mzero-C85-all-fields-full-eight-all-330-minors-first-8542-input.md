{
  "invocation": "ISP-8542-20261201-unit311-mzero-C85-all-fields-330-fixed-xpower-FIRST",
  "goal": "WHOLE_UNIT311_MZERO_C85_ALL_QQ_FIELDS_ORIGINAL_MULTIPLICITIES_ALL_EIGHT",
  "inner_seconds": 120,
  "address_space_bytes": 1073741824,
  "outer_seconds": 135,
  "dependency": "python-flint==0.9.0",
  "original_labels": [
    "P0",
    "P1",
    "P2",
    "PB",
    "PC",
    "N0",
    "N1",
    "N2",
    "NB",
    "NC",
    "E0",
    "E1",
    "E2",
    "EB",
    "EC"
  ],
  "contracted_labels": [
    "Q1",
    "Q2",
    "QN",
    "Eplus",
    "GP",
    "HP",
    "GN",
    "HN"
  ],
  "matrix_rows": [
    "Q1",
    "Q2",
    "QN",
    "Eplus",
    "GP",
    "HP",
    "GN",
    "HN",
    "Y_Q1",
    "Y_Q2",
    "Y_QN"
  ],
  "coefficient_order": [
    "1",
    "Y",
    "Y^2",
    "Y^3"
  ],
  "necessary_input_minor_indices": [
    0,
    1,
    8
  ],
  "necessary_input_profile": {
    "Dclear_degree": 95,
    "Dclear_sha256": "ecca3a710308bdb1f2eab20ad48ad4c88736fbc8dfec33cb769b4f3f7500c006",
    "Kpaid_degree": 10,
    "Kpaid_sha256": "4dbaaac5f19bdf58fd6ba50c76a19031dd47a514aef004dccbb5f5bfb70b378e",
    "C85_degree": 85,
    "C85_sha256": "5313c5633cfca19ed2fd985d46da965c93a4849ba4ee5cd0cd92a9c7f155e971"
  },
  "factor_order": "one complete QQ factor(monic=True), returned order, all original multiplicities",
  "minor_order": "lexicographic 4-subsets of rows 0..10; all 330 ordinary adjugate returns",
  "field_gcd_order": "all 330 in the same order, including zero and post-unit original divisions",
  "field_target": "literal x^degree(g_phi), once; degree(1)=0; g_phi=0 has no target",
  "support_zero_rule": "S_R=R^2-4; if phi divides S_R, use S_R^multiplicity and (S_R/phi)^multiplicity; no undefined physical field",
  "pure_R_paid_support": [
    "R-2",
    "R+2"
  ],
  "physical_support": [
    "c",
    "t",
    "t-1",
    "t+1",
    "kappa",
    "nu"
  ],
  "no_inverse": [
    "R+1",
    "F",
    "ell",
    "new physical heads",
    "Dnum",
    "Norm(Dnum)"
  ],
  "final_target": "factor_content*Kpaid*Fopen*product(closed_field_targets_to_original_multiplicities)",
  "output": "stdout <=65536 bytes: compact profiles/counts/SHA; complete exact field and ordinary DAG operands retained in RAM and losslessly stream-hashed; no coefficient payload",
  "no_old_entry": true,
  "no_old_330_generic_scan": true,
  "no_pilot": true
}
