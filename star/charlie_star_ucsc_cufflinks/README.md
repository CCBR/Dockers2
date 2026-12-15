# Novoalign for NCLscan

This image includes NCLscan but does not redistribute Novoalign. Bioconda
[removed its Novoalign package](https://github.com/bioconda/bioconda-recipes/pull/69908).

CHARLIE's reference creation invokes NCLscan's `create_reference.py`, which
needs `novoindex` even when NCLscan calling is disabled. NCLscan calling also
needs `novoalign`. Obtain both binaries and any required license from the
vendor. Bind-mount the installation and license into the container, then set
`novoalign_bin` and `novoindex_bin` in `nclscan.config` to the paths inside the
container. Verify reference creation and NCLscan calling with this setup
before replacing the existing stable image tag.
