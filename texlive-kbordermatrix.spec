%global tl_name kbordermatrix
%global tl_revision 79757

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.02
Release:	%{tl_revision}.1
Summary:	LaTeX version of \bordermatrix
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/kbordermatrix
License:	lppl1.3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/kbordermatrix.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/kbordermatrix.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The package defines \kbordermatrix along the lines of Plain TeX's
\bordermatrix.

