%define	major		0
%define	libname		%mklibname %{name} %{major}
%define	libname_devel	%mklibname %{name} -d

Summary:	User space Interface to Kernel ALSA Compressed Audio APIs
Name:		tinycompress
Version:	1.2.16
Release:	3
License:	BSD-1-Clause and LGPL-2.1-or-later
Group:		Sound/Utilities
Url:	https://github.com/alsa-project/tinycompress
Source0:	https://github.com/alsa-project/tinycompress/archive/refs/tags/%{name}-%{version}.tar.bz2
Patch0:	tinycompress-1.2.16-fix-OOB-read.patch
Patch1:	tinycompress-1.2.16-guard-against-NULL-compress.patch
BuildRequires:	autoconf
BuildRequires:	automake
BuildRequires:	kernel-headers
BuildRequires:	libtool-base
BuildRequires:	make
BuildRequires:	slibtool
BuildRequires:	pkgconfig(alsa)
BuildRequires:	pkgconfig(libavcodec)
BuildRequires:	pkgconfig(libavformat)
BuildRequires:	pkgconfig(libavutil)

%description
User space library for anyone who wants to use the ALSA compressed APIs
introduced in Linux 3.3. This library provides the APIs to open an ALSA
compressed device and read/write compressed data like MP3 etc to it.
This also includes a utility command line player (cplay) which demonstrates
the usage of this API. Currently this contains support for playing the mp3
format.

%files
%{_bindir}/cplay
%{_bindir}/crecord
%{_bindir}/sofprobeclient

#-----------------------------------------------------------------------------

%package -n %{libname}
Summary:	User space Interface to Kernel ALSA Compressed Audio APIs
Group:		System/Libraries

%description -n %{libname}
User space library for anyone who wants to use the ALSA compressed APIs
introduced in Linux 3.3. This library provides the APIs to open an ALSA
compressed device and read/write compressed data like MP3 etc to it.
This package contains the actual library.

%files -n %{libname}
%license COPYING
%doc README
%{_libdir}/lib%{name}.so.%{major}{,.*}

#-----------------------------------------------------------------------------

%package -n %{libname_devel}
Summary:	Headers and libraries for %{name} development
Group:		Development/C
Provides:	%{name}-devel = %{version}-%{release}
Requires:	%{libname} = %{version}-%{release}

%description -n %{libname_devel}
This package contains the development files for %{name}.

%files -n %{libname_devel}
%{_includedir}/%{name}*
%{_libdir}/lib%{name}.so
%{_libdir}/pkgconfig/%{name}.pc

#-----------------------------------------------------------------------------

%prep
%autosetup -p1


%build
%configure --disable-static
%make_build


%install
%make_install

#Remove libtool archives.
find %{buildroot} -name '*.la' -delete


%check
make check
