%{!?directory:%define directory /usr}

%define buildroot %{_tmppath}/%{name}

Name:          nsf
Summary:       Next Scripting Framework (NSF)
Version:       2.5.0
Release:       1
License:       MIT
Group:         Development/Libraries/Tcl
Source:        %{name}%{version}.tar.gz
Patch0:        makefile.patch
URL:           https://next-scripting.org/xowiki/
BuildRequires: autoconf
BuildRequires: make
BuildRequires: tcl-devel >= 8.5
Requires:      tcl >= 8.5
BuildRoot:     %{buildroot}

%description
The Next Scripting Framework (NSF) was developed based on the
notion of language-oriented programming. The framework allows
a language developer to work with multiple object systems on top of
Tcl in a single workspace.

The Next Scripting Language (NX) is a highly flexible, Tcl based,
object oriented scripting language. It is a descendant of XOTcl,
providing many additional and improved features.

%package devel
Summary:        Development package for NSF
Group:          Development/Libraries/Tcl
Requires:       %{name} = %version

%description devel
This package contains development files for Next Scripting Framework (NSF).

%prep
%setup -q -n %{name}%{version}
%patch 0

%build
./configure \
        --prefix=%{directory} \
        --exec-prefix=%{directory} \
        --libdir=%{directory}/%{_lib} \
%ifarch x86_64
        --enable-64bit=yes \
%endif
        --with-tcl=%{directory}/%{_lib}
make 

%install
make DESTDIR=%{buildroot} pkglibdir=%{tcl_archdir}/%{name}%{version} install

%clean
rm -rf %buildroot

%files
%defattr(-,root,root)
/usr/bin/nxsh
/usr/bin/nxwish
/usr/bin/xotclsh
/usr/bin/xowish
%{tcl_archdir}/%{name}%{version}/lib
%{tcl_archdir}/%{name}%{version}/nx
%{tcl_archdir}/%{name}%{version}/serialize
%{tcl_archdir}/%{name}%{version}/xotcl
%{tcl_archdir}/%{name}%{version}/COPYRIGHT
%{tcl_archdir}/%{name}%{version}/libnsf%{version}.so
%{tcl_archdir}/%{name}%{version}/pkgIndex.tcl 
/usr/share/man/man1/nxsh.1.gz
/usr/share/man/man1/nxwish.1.gz
/usr/share/man/man1/xotclsh.1.gz
/usr/share/man/man1/xowish.1.gz
/usr/share/man/man3/Class.3.gz
/usr/share/man/man3/configure.3.gz
/usr/share/man/man3/current.3.gz
/usr/share/man/man3/next.3.gz
/usr/share/man/man3/Object.3.gz

%files devel
%defattr(-,root,root)
%dir %{tcl_archdir}/%{name}%{version}
%{tcl_archdir}/%{name}%{version}/libnsfstub%{version}.a
/usr/%{_lib}/nsfConfig.sh
/usr/%{_lib}/libnsf%{version}.so
/usr/include/nsf.h
/usr/include/nsfDecls.h
/usr/include/nsfInt.h
/usr/include/nsfIntDecls.h 
