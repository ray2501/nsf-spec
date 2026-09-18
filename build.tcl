#!/usr/bin/tclsh

set arch "x86_64"
set base "nsf2.5.0"
set fileurl "https://sourceforge.net/projects/next-scripting/files/2.5.0/nsf2.5.0.tar.gz/download"

set var [list curl -L $fileurl -o $base.tar.gz]
exec >@stdout 2>@stderr {*}$var

if {[file exists build]} {
    file delete -force build
}

file mkdir build/BUILD build/RPMS build/SOURCES build/SPECS build/SRPMS
file copy -force $base.tar.gz build/SOURCES
file copy -force makefile.patch build/SOURCES

set buildit [list rpmbuild --target $arch --define "_topdir [pwd]/build" -bb nsf.spec]
exec >@stdout 2>@stderr {*}$buildit

# Remove our source code
file delete $base.tar.gz
