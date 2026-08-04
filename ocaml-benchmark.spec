%undefine _debugsource_packages
%define debug_package %{nil}
%global modname benchmark

Name:		ocaml-%{modname}
Version:	1.7
Release:	2
Summary:	Benchmarking module for OCaml
License:	LGPLv3+ with exceptions
Group:		Development/Other
Url:		https://chris00.github.io/ocaml-benchmark/doc/
Source0:	https://github.com/Chris00/ocaml-benchmark/archive/v%{version}/%{name}-%{version}.tar.gz
BuildRequires:	ocaml
BuildRequires:	ocaml-compiler
BuildRequires:	ocaml-dune
BuildSystem:	dune

%description
Benchmark provides functions to measure and compare the run-time of functions.
It is inspired by the Perl module of the same name.

%package devel
Summary:	Development files for %{name}
Requires:	%{name} = %{EVRD}

%description devel
The %{name}-devel package contains libraries and signature files for
developing applications that use %{name}.

%prep
%autosetup -n %{name}-%{version}

%files -f .ofiles
%doc README.md CHANGES.md
%license LICENSE.md

%files devel -f .ofiles-devel
