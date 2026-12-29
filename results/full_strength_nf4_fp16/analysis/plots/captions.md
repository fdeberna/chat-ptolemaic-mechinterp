# Figure scope

All figures describe the sampled, piecewise-linear activation path of the separately labeled
NF4/FP16 series. Numerical integration points are not additional model samples or verified
instantaneous model derivatives. Interpolation boundaries have separate incoming/outgoing
derivatives; sensitivity-profile line segments are deliberately not joined across kinks.

`representative_rotation.png`: stance/style × layers 6/16/28; solid integrated directions,
independently fitted reference dots. `*_all_layer_rotation.png`: supplementary full-depth curves.
`*_direction_error_heatmap.png`: sampled-knot direction accuracy. `*_representative_profiles.png`
and `*_one_sided_heatmaps.png`: probe-gradient perturbation, raw-weight response gain,
perpendicular fraction, raw weight norm/inverse norm, and angular speed along this constructed
path. Gain depends on forcing alignment as well as curvature; raw gain includes scaler conversion.
`endpoint_angle_and_path_length.png`: endpoint angular separation and left-quadrature angular
path length versus depth. Excess path length reflects bending and/or backtracking.
