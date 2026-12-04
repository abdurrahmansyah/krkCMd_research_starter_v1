# M08R-B AED Worksheet Boundary Contract

Profile features `x1..x501` occupy Excel worksheet columns `7..507`. Any VBA operation indexing `< col 7` (e.g. `j_upper - step < 0`) or `> col 507` (`j_lower + step >= 501`) raises `UnsupportedWorksheetBoundaryError` and marks the 6-stage stack `UNSUPPORTED_WORKSHEET_BOUNDARY` without silent clamping or padding.
