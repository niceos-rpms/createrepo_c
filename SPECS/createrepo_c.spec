Name:           createrepo_c
Version:        1.2.3
Release:        1%{?dist}
Summary:        Create repositories for the yum package manager
Summary(ru):    Создание репозиториев для менеджера пакетов yum
License:        GPL-2.0-or-later
URL:            https://github.com/rpm-software-management/createrepo_c

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Source0:        createrepo_c-1.2.1-niceos.tar.gz

BuildRequires:  bzip2-devel
BuildRequires:  cmake
BuildRequires:  curl-devel
BuildRequires:  drpm-devel
BuildRequires:  file-devel
BuildRequires:  glib-devel
BuildRequires:  libffi-devel
BuildRequires:  libxml2-devel
BuildRequires:  python3-devel
BuildRequires:  rpm-devel
BuildRequires:  sqlite-devel
BuildRequires:  xz-devel
BuildRequires:  zchunk-devel
BuildRequires:  zlib-devel

Provides:       createrepo
Provides:       /bin/mergerepo
Provides:       /bin/modifyrepo

%description
createrepo_c is a set of utilities for creating and managing RPM repositories in YUM format. It
generates repository metadata efficiently and is implemented in C for improved performance compared
to the original createrepo.

%description -l ru
createrepo_c — набор утилит для создания и управления RPM-репозиториями в формате YUM. Он обеспечивает
быстрое и эффективное формирование метаданных репозитория и реализован на C для повышения
производительности по сравнению с оригинальным createrepo.

%package        devel
Summary:        Development files for createrepo_c
Summary(ru):    Файлы для разработки для createrepo_c
Requires:       %{name} = %{version}-%{release}
Provides:       createrepo-devel

%description    devel
The devel subpackage contains header files and development symlinks required to build applications
against createrepo_c.

%description -l ru devel
Подпакет devel содержит заголовочные файлы и ссылки для разработки, необходимые для сборки приложений,
использующих createrepo_c.

%prep
%autosetup -p1

%build
%{cmake} \
    -DWITH_ZCHUNK=ON \
    -DENABLE_DRPM=ON \
    -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
    -DWITH_LIBMODULEMD=ON \
    -DCMAKE_INSTALL_LIBDIR=%{_libdir} \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo
%{cmake_build}

%install
%{cmake_install}

pushd %{buildroot}%{_bindir}
for b in createrepo mergerepo modifyrepo; do
  test -e ${b}_c && ln -srv ${b}_c ${b} || exit 1
done
popd

%ldconfig_scriptlets

%files
%defattr(-,root,root,-)
%{_bindir}/*
%{_libdir}/*.so.*
%{_mandir}/*
%{_datadir}/bash-completion/completions/
%exclude %{_libdir}/python*

%files devel
%defattr(-,root,root,-)
%{_includedir}/*
%{_libdir}/*.so
%{_libdir}/pkgconfig/%{name}.pc

%changelog
* Tue Apr 28 2026 NiceOS Team <support@niceos.ru> - 1.2.3-1
- EN: Update to upstream version 1.2.3
- RU: Обновление до версии 1.2.3


* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 1.2.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
