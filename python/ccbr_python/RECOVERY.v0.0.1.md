# `ccbr_python:v0.0.1` recovery

The original Docker Hub image is
`nciccbr/ccbr_python@sha256:12c2b23f25f5d11f1d8dbadc8ad70d41dc4f3519808a80124c9a7b7275e935ca`.
Its base is
`ubuntu:xenial-20190610@sha256:3288f31c6b3760981b5a9ad8fc13735d236cb1f5bae79b2d0750bcadfb00fed5`.

The final image installs 455 historical Ubuntu packages over that base. The
Launchpad URLs and SHA256 checksums in `ubuntu-packages.v0.0.1.tsv` come from
the original image's `apt-cache dumpavail`, selecting installed versions that
differ from the base. Epochs remain in the dpkg inventory, but not in `.deb`
filenames. Five checksum-pinned `ADD` instructions bootstrap only the original
`ca-certificates`, `libidn11`, `libssl1.0.0`, `openssl`, and `wget` packages.
Their remaining dependencies are already present in the original base.
The recipe then downloads all 455 packages with certificate verification,
checks every SHA256, and installs them using apt with remote sources disabled.
The downloaded archives are removed in the same installation step. There is
one original `FROM`, no mutable apt bootstrap, and no auxiliary build stage.

`dpkg.v0.0.1.tsv` records all 548 original dpkg packages.
`pip.v0.0.1.txt` records the complete active Python 2 and Python 3 distribution
inventories, including system packages. Python 3 pip is temporarily upgraded
to install historical wheels, then restored to its original version, 8.1.1.
Both complete inventories must match during the build, in addition to the
import and Snakemake smoke tests.

Regenerate the original inventories with Docker (or Podman with
`--platform linux/amd64`):

```sh
original=nciccbr/ccbr_python@sha256:12c2b23f25f5d11f1d8dbadc8ad70d41dc4f3519808a80124c9a7b7275e935ca
docker run --rm "$original" dpkg-query -W \
    '-f=${Package}\t${Version}\t${Architecture}\n'
docker run --rm -e LC_ALL=C "$original" sh -c \
    'python -c "import pkg_resources; print(chr(10).join(sorted(str(x) for x in pkg_resources.working_set)))";
     echo PYTHON3;
     python3 -c "import pkg_resources; print(chr(10).join(sorted(str(x) for x in pkg_resources.working_set)))"'
docker run --rm "$original" apt-cache dumpavail
```

Build from this directory. Compare the same inventories from the resulting
`v0.0.1-dev` image before considering a stable publication. A successful build
does not imply digest identity: metadata and layer layouts differ. Do not
replace the existing stable tag until complete software-version parity is
independently verified.
