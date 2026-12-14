# Slurm

Build Slurm packages for all supported versions on all supported distributions:

```sh
export FATBUILDR_URI=https://build.rackslab.io/hpckit
export SLURM_VERSIONS="24.05 24.11 25.05 25.11 26.05 26.11"
export SLURM_DISTRIBS="bookworm trixie sid ubuntu26.04 el8 el9 opensuse15 opensuse16"
for SLURM_DISTRIB in ${SLURM_DISTRIBS}; do
  for SLURM_VERSION in ${SLURM_VERSIONS}; do
    fatbuildrctl build -a slurm -d ${SLURM_DISTRIB} --derivative slurm${SLURM_VERSION} --batch
  done
done
```

Clean repositories of all Slurm packages for all supported version and all
supported distributions:

```sh
export FATBUILDR_URI=https://build.rackslab.io/hpckit
export SLURM_VERSIONS="24.05 24.11 25.05 25.11 26.05 26.11"
export SLURM_DISTRIBS="bookworm trixie sid ubuntu26.04 el8 el9 opensuse15 opensuse16"
export SLURM_ARTIFACTS="pmi sack slurm sview"
for SLURM_ARTIFACT in ${SLURM_ARTIFACTS}; do
  for SLURM_DISTRIB in ${SLURM_DISTRIBS}; do
    for SLURM_VERSION in ${SLURM_VERSIONS}; do
      fatbuildrctl registry -a ${SLURM_ARTIFACT} -d ${SLURM_DISTRIB} --derivative slurm${SLURM_VERSION} delete
    done
  done
done
```

Remove empty distributions in repository:

```
sudo -u fatbuildr reprepro --basedir /var/lib/fatbuildr/registry/hpckit/deb clearvanished
```

```sh
export FATBUILDR_URI=https://build.rackslab.io/hpckit
export SLURM_VERSION=26.11
export BUILD_MESSAGE="New upstream release ${SLURM_VERSION}"
fatbuildrctl build -a slurm -d trixie -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d forky -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d sid -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d ubuntu26.04 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d el8 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d el9 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d el10 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d opensuse15 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d opensuse16 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}

export FATBUILDR_URI=https://build.rackslab.io/hpckit
export SLURM_VERSION=26.05
export BUILD_MESSAGE="New upstream release ${SLURM_VERSION}"
fatbuildrctl build -a slurm -d trixie -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d forky -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d sid -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d ubuntu26.04 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d el8 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d el9 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d el10 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d opensuse15 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d opensuse16 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}

export FATBUILDR_URI=https://build.rackslab.io/hpckit
export SLURM_VERSION=25.11
export BUILD_MESSAGE="New upstream release ${SLURM_VERSION}"
fatbuildrctl build -a slurm -d trixie -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d forky -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d sid -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d ubuntu26.04 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d el8 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d el9 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d opensuse15 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d opensuse16 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}

export FATBUILDR_URI=https://build.rackslab.io/hpckit
export SLURM_VERSION=25.05
export BUILD_MESSAGE="New upstream release ${SLURM_VERSION}"
fatbuildrctl build -a slurm -d trixie -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d forky -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d sid -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d ubuntu26.04 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d el8 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d el9 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d opensuse15 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d opensuse16 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}

export SLURM_VERSION=24.11
export BUILD_MESSAGE="New upstream release ${SLURM_VERSION}"
fatbuildrctl build -a slurm -d trixie -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d forky -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d sid -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d ubuntu26.04 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d el8 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d el9 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d opensuse15 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d opensuse16 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}

export SLURM_VERSION=24.05
export BUILD_MESSAGE="New upstream release ${SLURM_VERSION}"
fatbuildrctl build -a slurm -d bookworm -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d trixie -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d forky -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d sid -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d ubuntu26.04 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d el8 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d el9 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d opensuse15 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
fatbuildrctl build -a slurm -d opensuse16 -m "${BUILD_MESSAGE}" --derivative slurm${SLURM_VERSION}
```

openSUSE does not distribute libjwt in its repositories, it is provided by
HPCk.it [`libjwt`](../libjwt/README.md) artifact on these distributions. Build
it on `opensuse15` and `opensuse16` before Slurm to get JWT support.
