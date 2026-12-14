# libjwt is packaged in HPCk.it only for openSUSE targets, which do not ship it
# in their repositories, to build Slurm with JWT authentication support. See
# README.md for details.

# Shared library major version, from libtool -version-info 12:6:10 in
# libjwt/Makefile.am (current - age = 2).
%define sover 2

Name:           libjwt
Version:        {{ version }}
Release:        {{ release }}
Summary:        JSON Web Token C library

License:        MPL-2.0
URL:            https://github.com/benmcollins/libjwt
{{ sources }}
{{ patches }}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gcc
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(jansson)
BuildRequires:  pkgconfig(openssl)

%description
JSON Web Tokens are an open, industry standard RFC 7519 method for
representing claims securely between two parties. libjwt is a C library
implementing JWT functionality.

%package -n %{name}%{sover}
Summary:        JSON Web Token C library
# Slurm spec file requires libjwt runtime package by its generic name.
Provides:       %{name} = %{version}-%{release}

%description -n %{name}%{sover}
JSON Web Tokens are an open, industry standard RFC 7519 method for
representing claims securely between two parties. libjwt is a C library
implementing JWT functionality.

This package contains the shared library.

%package devel
Summary:        Development files for libjwt
Requires:       %{name}%{sover} = %{version}-%{release}
Requires:       pkgconfig(jansson)
Requires:       pkgconfig(openssl)

%description devel
JSON Web Tokens are an open, industry standard RFC 7519 method for
representing claims securely between two parties. libjwt is a C library
implementing JWT functionality.

This package contains the header and development files.

%prep
{{ prep_sources }}
{{ prep_patches }}

%build
# GitHub tag archive does not provide configure script.
autoreconf -fi
%configure --disable-static --without-examples
%make_build

%install
%make_install
find %{buildroot} -type f -name '*.la' -delete

%post -n %{name}%{sover} -p /sbin/ldconfig
%postun -n %{name}%{sover} -p /sbin/ldconfig

%files -n %{name}%{sover}
%license LICENSE
%{_libdir}/%{name}.so.%{sover}*

%files devel
%doc README.md
%{_includedir}/jwt.h
%{_libdir}/%{name}.so
%{_libdir}/pkgconfig/%{name}.pc

{{ changelog }}
