Name:           lzop
Version:        1.04
Release:        1%{?dist}
Summary:        Real-time file compressor
Summary(ru):    Утилита сжатия файлов в реальном времени
License:        GPL-2.0-or-later
URL:            https://www.lzop.org/
Source0:        %{url}/download/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  lzo-devel
BuildRequires:  make

%description
lzop is a compression utility designed to be a companion to gzip. It is based
on the LZO data compression library; its main advantage over gzip is much
higher compression and decompression speed at the cost of some compression
ratio. The lzop utility was designed with the goals of reliability, speed,
portability, and reasonable drop-in compatibility with gzip.

%description -l ru
lzop — утилита сжатия, предназначенная как дополнение к gzip. Она основана на
библиотеке сжатия LZO; главное преимущество по сравнению с gzip — существенно
более высокая скорость сжатия и распаковки ценой некоторого ухудшения степени
сжатия. lzop разработан с упором на надёжность, скорость, переносимость и
разумную совместимость с gzip.

%prep
%setup -q

%build
%configure
%make_build

%install
%make_install

# RU: upstream может ставить docs в устаревший %{_docdir}/%{name}; оставляем только %doc.
# EN: upstream may install docs into legacy %{_docdir}/%{name}; keep only %doc.
rm -rf %{buildroot}%{_docdir}/%{name} 2>/dev/null || :

%check
# RU: upstream не предоставляет отдельного набора тестов.
# EN: upstream does not provide a dedicated test suite.

%files
%license COPYING
%doc AUTHORS NEWS README THANKS
%{_bindir}/%{name}
%{_mandir}/man?/%{name}.*

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 1.04-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
