%define     _disable_lto    1
%define     debug_package   %{nil}

%define     tslanguage  query
%define     libname %mklibname tree-sitter-query 
%define     devname %mklibname tree-sitter-query 

Name:       tree-sitter-query 
Version:    0.8.0 
Release:    1
SOURCE0:    https://github.com/tree-sitter-grammars/tree-sitter-query/archive/v%{version}.tar.gz
Summary:    Tree-sitter QUERY parser library   
URL:        https://github.com/tree-sitter-grammars/tree-sitter-query
License:    Apache_2.0 
Group:      System/Libraries/C_C++
BuildRequires: make
BuildRequires: tree-sitter_cli >= 0.26.6

Provides:   %{libname} = %{EVRD}

%description
Tree-sitter QUERY parser and query files

# ───────────────────────────────────────────────────────────────────────────── #

%package -n %{libname}
Summary:    Tree-sitter QUERY parser library
Group:      System/Libraries/C_C++
Requires:   %{name} = %{EVRD}

%description -n %{libname}
Tree-sitter QUERY parser library.

# ───────────────────────────────────────────────────────────────────────────── #

%package -n %{libname}-static
Summary:    Tree-sitter QUERY parser static library 

%description -n %{libname}-static
Tree-sitter QUERY parser static library

# ───────────────────────────────────────────────────────────────────────────── #

%package -n %{libname}-devel
Summary:    Development files for %{name}
Requires:   %{libname} = %{EVRD}

%description -n %{libname}-devel
Development files for the Tree-sitter QUERY parser.

# ───────────────────────────────────────────────────────────────────────────── #

%prep
%autosetup -p1
tree-sitter generate src/grammar.json

# ───────────────────────────────────────────────────────────────────────────── #

%build
%make_build \
        CC="%{__cc}" \
        CFLAGS="%{optflags}" \
        LDFLAGS="%{build_ldflags}" \
        PREFIX="%{_prefix}" \
        LIBDIR="%{_libdir}" 


# ───────────────────────────────────────────────────────────────────────────── #

%install
%make_install \
        CC="%{__cc}" \
        CFLAGS="%{optflags}" \
        LDFLAGS="%{build_ldflags}" \
        PREFIX="%{_prefix}" \
        LIBDIR="%{_libdir}" 

install -d %{buildroot}%{_libdir}/tree_sitter


libs=$(ls "%{buildroot}%{_libdir}" | \
    sed "/libtree-sitter-%{tslanguage}[^.]*\.so\.[0-9][0-9]*$/!d")

# Create symlink in tree_sitter directory to be used by Neovim  
for lib in $libs; do
    shortname=$(echo "$lib" | sed "s/libtree-sitter-\(%{tslanguage}[^.]*\).*$/\1/")
    ln -s -r "%{buildroot}%{_libdir}/${lib}" \
        "%{buildroot}%{_libdir}/tree_sitter/${shortname}.so"
done



# ───────────────────────────────────────────────────────────────────────────── #

%files 
%license  LICENSE*
%doc README*
%{_datadir}/tree-sitter/queries/%{tslanguage}/

# ───────────────────────────────────────────────────────────────────────────── #

%files -n %{libname}
%{_libdir}/*.so.*
%{_libdir}/tree_sitter/*.so

# ───────────────────────────────────────────────────────────────────────────── #

%files -n %{libname}-devel
%{_includedir}/tree_sitter/tree-sitter-query.h
%{_libdir}/libtree-sitter-query.so
%{_libdir}/pkgconfig/tree-sitter-query.pc

# ───────────────────────────────────────────────────────────────────────────── #

%files -n %{libname}-static
%{_libdir}/libtree-sitter-query.a
