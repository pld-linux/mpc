Summary:	Comandline client for mpd
Summary(pl.UTF-8):	Klient wiersza poleceń dla mpd
Name:		mpc
Version:	0.36
Release:	1
License:	GPL v2+
Group:		Applications
Source0:	https://www.musicpd.org/download/mpc/0/%{name}-%{version}.tar.xz
# Source0-md5:	9d7237416ec948fb03792fb9da967a06
URL:		http://www.musicpd.org
BuildRequires:	gcc >= 6:4.6
BuildRequires:	libmpdclient-devel >= 2.20
BuildRequires:	meson >= 0.47
BuildRequires:	ninja
BuildRequires:	pkgconfig
BuildRequires:	rpm-build >= 4.6
BuildRequires:	rpmbuild(macros) >= 2.042
BuildRequires:	sphinx-pdg
BuildRequires:	tar >= 1:1.22
BuildRequires:	xz
Requires:	libmpdclient >= 2.20
Suggests:	bash-completion-%{name}
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Comandline client for mpd daemon.

%description -l pl.UTF-8
Klient dla daemona mpd obsługiwany z wiersza poleceń.

%package -n bash-completion-%{name}
Summary:	bash-completion for mpc
Group:		Applications/Shells
Requires:	bash-completion
BuildArch:	noarch

%description -n bash-completion-%{name}
This package provides bash-completion for mpc.

%prep
%setup -q

%build
%meson \
	-Ddocumentation=enabled
%meson_build

%install
rm -rf $RPM_BUILD_ROOT
%meson_install

install -d $RPM_BUILD_ROOT/etc/bash_completion.d
cp -p contrib/mpc-completion.bash $RPM_BUILD_ROOT/etc/bash_completion.d

rm -r $RPM_BUILD_ROOT%{_docdir}/mpc

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc AUTHORS README.rst NEWS build/doc/html
%doc contrib/mpd-m3u-handler.sh contrib/mpd-pls-handler.sh
%attr(755,root,root) %{_bindir}/mpc
%{_mandir}/man1/mpc.1*

%files -n bash-completion-%{name}
%defattr(644,root,root,755)
/etc/bash_completion.d/*
