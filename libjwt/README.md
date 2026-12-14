# libjwt

[libjwt](https://github.com/benmcollins/libjwt) is a C library implementing JSON
Web Tokens. Slurm requires it to be built with JWT authentication support
(`--with jwt`), used by `slurmrestd` (`auth/jwt`) and then by most Slurm-web
setups.

openSUSE Leap and SLES do not distribute libjwt in their repositories. This
artifact provides it so Slurm can be built with JWT support on these
distributions. It is built only for `opensuse15` and `opensuse16` targets.
Debian, Ubuntu and RHEL (with EPEL) already provide libjwt, so HPCk.it does not
build it for those distributions.

## Selected version

libjwt is pinned to **1.18.4**, the latest release of the 1.x series, for these
reasons:

- libjwt 3.0.0 removed the legacy API that Slurm `auth/jwt` plugin relies on
  (`jwt_decode()`, `jwt_get_grant()`, `jwt_get_grants_json()`,
  `jwt_add_header()`, etc.). Slurm configure script checks for
  `jwt_add_header()` and the plugin calls the others. This is still the case in
  Slurm 26.11.0, so libjwt 3.x cannot be used for any Slurm version built in
  HPCk.it (24.05 to 26.11).
- libjwt 2.x keeps this API with the same `libjwt.so.2` soname, but adds
  nothing Slurm uses (only pluggable crypto operations). It also changes
  crypto backend selection to enable GnuTLS when it is found, in addition to
  OpenSSL. The 1.x series uses OpenSSL only.
- 1.18.x is also the version packaged by SUSE in the OBS `network:idm`
  devel project.
- Slurm requires `libjwt >= 1.10.0`, so 1.18.4 meets this requirement.

Do not bump libjwt to 3.x until all Slurm versions built in HPCk.it support
the libjwt 3 API.

## Packages

The RPM spec file follows openSUSE shared library packaging policy:

- `libjwt2`: shared library. It also provides `libjwt` because the Slurm spec
  file requires libjwt runtime package by this generic name.
- `libjwt-devel`: header, development library symlink and pkg-config file.

## Build

Build libjwt before Slurm packages on openSUSE targets:

```sh
export FATBUILDR_URI=https://build.rackslab.io/hpckit
export BUILD_MESSAGE="New upstream release 1.18.4"
fatbuildrctl build -a libjwt -d opensuse15 -m "${BUILD_MESSAGE}"
fatbuildrctl build -a libjwt -d opensuse16 -m "${BUILD_MESSAGE}"
```
