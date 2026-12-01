{
  "schema": "R150-unit311-triple-A-all-ten-position-S81-v1",
  "original_bridge_blob": "41bd73baad1e0ae21531f8472adc2e853e61c39b",
  "generic_trace_free_definition_blob": "f6e1c09663e80c1145437984568d85dfc3dacc38",
  "source_blob": "3b8f4d6c1bed7e4a12521d1d5fb68a240c790f8f",
  "variables": ["s", "pi"],
  "chart_order": ["A_plus_2", "A_minus_6"],
  "minor_deleted_rows": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
  "target_exponent": 81,
  "target_steps_without_early_stop": 81,
  "algorithm": "integer-primitive-grevlex-buchberger-product-criterion",
  "pair_order": "increasing_lcm_total_degree_then_s_then_i_then_j",
  "division_order": "decreasing_grevlex_term_then_basis_insertion_index",
  "budget_seconds": 120,
  "outer_driver_seconds": 135,
  "memory_bytes": 1073741824,
  "all_twenty_sources_before_solver": true,
  "parameter_head_inversion": false,
  "certificate_encoding": "full original-cofactor polynomial DAG plus 81 exact local telescope edges",
  "output_directory": "/tmp/r150-unit311-triple-A-all-ten-S81",
  "matrix_row_order": ["center_0", "center_1", "center_2", "center_3", "center_4", "center_5", "residue_0", "residue_1", "residue_2", "residue_3"],
  "trace_pivot_basis_index": 0,
  "trace_pivot_numerator": -1,
  "trace_pivot_denominator": 64,
  "f_coefficients": [[], [], [], [[0, 0, 1]], [[1, 0, -1]], [[0, 1, 1]]],
  "delta_position": [[2, 0, 1], [0, 1, -4]],
  "conic_basis_sparse": [
    [[0, 2, 1], [1, 1, -2]],
    [[0, 3, 1], [1, 2, -1]],
    [[0, 4, 1], [1, 3, -2], [2, 2, 2]],
    [[0, 5, 1], [1, 4, -2], [2, 3, 1]],
    [[1, 3, 1], [2, 2, -2]],
    [[1, 4, 1], [2, 3, -1]],
    [[1, 5, 1], [2, 4, -2], [3, 3, 2]],
    [[2, 4, 1], [3, 3, -2]],
    [[2, 5, 1], [3, 4, -1]],
    [[3, 5, 1], [4, 4, -2]]
  ],
  "charts": [
    {
      "name": "A_plus_2",
      "A": 2,
      "q0": -16,
      "s0": -42,
      "r0": 3,
      "b3": 16,
      "K": [
        [0, 0, 0, 16, 5, -3],
        [0, 0, -16, 16, 15, -1],
        [0, -16, -42, -12, 5, 0],
        [16, 16, -12, -8, 0, 0],
        [5, 15, 5, 0, 0, 0],
        [-3, -1, 0, 0, 0, 0]
      ],
      "D_d": [
        [0, 2, 256], [1, 1, 80], [2, 0, -48],
        [0, 1, 121], [1, 0, -15], [0, 0, 9]
      ],
      "W_A": [
        [0, 2, -256], [1, 1, -80], [2, 0, 48],
        [0, 1, -208], [1, 0, -32], [0, 0, -40]
      ]
    },
    {
      "name": "A_minus_6",
      "A": -6,
      "q0": 144,
      "s0": -234,
      "r0": -5,
      "b3": 112,
      "K": [
        [0, 0, 0, -144, 5, 5],
        [0, 0, 144, 112, -25, -1],
        [0, 144, -234, 20, 5, 0],
        [-144, 112, 20, -8, 0, 0],
        [5, -25, 5, 0, 0, 0],
        [5, -1, 0, 0, 0, 0]
      ],
      "D_d": [
        [0, 2, 20736], [1, 1, -720], [2, 0, -720],
        [0, 1, 1465], [1, 0, 25], [0, 0, 25]
      ],
      "W_A": [
        [0, 2, -20736], [1, 1, 720], [2, 0, 720],
        [0, 1, -3760], [1, 0, 416], [0, 0, -120]
      ]
    }
  ]
}
