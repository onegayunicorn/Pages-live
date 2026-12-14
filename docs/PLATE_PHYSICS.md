# Plate physics notes

For a square thin plate, the simply-supported reference frequency is calculated from

`f_nm = (pi / 2) * (h / a^2) * sqrt(E / (12 * rho * (1 - nu^2))) * (n^2 + m^2)`.

The browser laboratory uses this expression for its simply-supported comparison and a Rayleigh–Ritz generalized eigenproblem using free-free beam functions for the free-edge approximation. Mode entries are sorted by eigenvalue. Simply-supported `(n,m)` and `(m,n)` are retained as separate entries so degenerate mode pairs remain visible to analysis and testing.

Expected scaling checks are monotonic and reproducible: frequency scales linearly with thickness, inversely with the square of side length, and with the square root of `E / (rho * (1 - nu^2))`. The free-edge result depends on basis size and numerical conditioning; it should be treated as an approximation and not as an experimentally certified resonance.
