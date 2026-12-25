Solving Kamat and Kola's AVD-total coloring problem for direct products of odd complete graphs
Haobo Ma and Wenlin Zhang, 24 December 2026. CC BY 4.0.

Build with Tectonic 0.17.0
    tectonic --untrusted note.tex
Alternatively run pdflatex note.tex twice. The bibliography is embedded.

The Lean theorem linked on page 4 proves the palette threshold in
Theorem 1. The uniform shift rule in Section 2 and the extension to
2-regular factors in Corollary 2 have written proofs.

Optional finite checks with Python 3.9 or later and the standard library
    python3 check.py
Expected output (instances, vertices, edges)
    91 15743 2166710
    518 56007 547624

The first line covers odd 1 <= m <= n <= 25. The second covers odd
3 <= m <= 15 and every disjoint union of simple cycles on 3 to 15
vertices up to isomorphism, enumerated by partitions into parts >= 3.
The two ranges overlap. Each graph is counted once within its own list
of parameters. Each check constructs a coloring, enumerates the edges
by adjacency, and checks edge coverage, the palette, all properness
conditions and the color sets of adjacent vertices.

For the Hamilton cycles, the row at infinity has label m-1. For the
two-matching construction the program orders rows by their least
nonnegative representatives and reserves the successor matching.
