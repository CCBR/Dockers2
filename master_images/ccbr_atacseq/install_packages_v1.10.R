install.packages("pak")
install.packages("tidyverse")
install.packages("tidyr")

stopifnot(
  requireNamespace("pak"), packageVersion("pak") == "0.3.1",
  requireNamespace("tidyverse"), packageVersion("tidyverse") == "1.3.2",
  requireNamespace("tidyr"), packageVersion("tidyr") == "1.2.1"
)

# The exact private library shipped in the original v1.10 image.
expected <- c(
  R6 = "2.5.1", callr = "3.7.3", cli = "3.6.0", crayon = "1.5.2",
  curl = "4.3.3", desc = "1.4.2", distro = "0.1.0", filelock = "1.0.2",
  glue = "1.6.2", jsonlite = "1.8.4", lpSolve = "5.6.17",
  parsedate = "1.3.1", pkgbuild = "1.4.0", pkgcache = "2.0.4",
  pkgdepends = "0.4.0", pkgsearch = "3.1.2", prettyunits = "1.1.1",
  processx = "3.8.0", ps = "1.7.2", rappdirs = "0.3.3",
  rprojroot = "2.0.3", withr = "2.5.0", zip = "2.2.2"
)
installed <- installed.packages(lib.loc = file.path(find.package("pak"), "library"))
actual <- setNames(installed[, "Version"], installed[, "Package"])
if (!setequal(names(actual), names(expected)) ||
    !identical(actual[names(expected)], expected)) {
  stop("pak private library differs from the original v1.10: ",
       paste(names(actual), actual, sep = "=", collapse = ", "))
}
