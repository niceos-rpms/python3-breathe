%global srcname breathe
%global owner   michaeljones

%global _description %{expand:
Breathe is a Sphinx extension for reStructuredText that can read and render the
XML output produced by Doxygen.}

Name:           python3-%{srcname}
Version:        4.35.0
Release:        1%{?dist}
Summary:        Main package for the %{srcname} library for Python 3
Summary(ru):    Основной пакет библиотеки %{srcname} для Python 3

License:        BSD-3-Clause
URL:            https://github.com/%{owner}/%{srcname}
Source0:        %{URL}/archive/v%{version}.tar.gz
# Patch1:       https://github.com/breathe-doc/breathe/pull/956.patch
# Patch2:       https://github.com/breathe-doc/breathe/pull/964.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  doxygen >= 1.8.4
BuildRequires:  git
BuildRequires:  make
BuildRequires:  python3-devel
BuildRequires:  python3-setuptools

%description
Breathe is a Sphinx extension for reStructuredText that allows reading and
rendering Doxygen-generated XML. This makes it possible to integrate API
documentation produced by Doxygen into Sphinx documentation builds.

%description -l ru
Breathe — расширение для Sphinx и reStructuredText, позволяющее читать и отображать
XML-вывод Doxygen. Это даёт возможность встраивать API-документацию, созданную
Doxygen, в документацию, собираемую Sphinx.

%prep
%autosetup -n %{srcname}-%{version} -p1

%build
%py3_build

%install
%py3_install
if [ -d "%{buildroot}%{python3_sitelib}" ]; then
  find "%{buildroot}%{python3_sitelib}" -type f -name '*.pyc' -delete || :
  find "%{buildroot}%{python3_sitelib}" -type d -name '__pycache__' -prune -exec rm -rf {} + || :
fi

%check
%make_build dev-test

%files
%license LICENSE
%doc README.rst
%{_bindir}/breathe-apidoc
%{python3_sitelib}/*

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 4.35.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
