%global debug_package %{nil}
%global __strip /bin/true
%global SHA256SUM 52f1d046651c7ccb0177a6169d09a3601cbec3a54aab3c4eed9949990042a441

Name:           winc
Version:        0.3.1030
Release:        1%{?dist}
Summary:        Lightweight desktop code editor written in Rust

License:        GPL-3.0-or-later
URL:            https://github.com/DEEIX-AI/Winc
Source0:        %{url}/releases/download/v%{version}/Winc-%{version}-linux-x64.rpm
ExclusiveArch:  x86_64

BuildRequires:  cpio
BuildRequires:  desktop-file-utils
Requires:       fontconfig
Requires:       hicolor-icon-theme
# Loaded at run time, so rpmbuild cannot detect them.
Requires:       libX11.so.6()(64bit)
Requires:       libX11-xcb.so.1()(64bit)
Requires:       libxcb.so.1()(64bit)
Requires:       libXcursor.so.1()(64bit)
Requires:       libXi.so.6()(64bit)
Requires:       libXrandr.so.2()(64bit)
Requires:       libxkbcommon.so.0()(64bit)
Requires:       libxkbcommon-x11.so.0()(64bit)
Requires:       libwayland-client.so.0()(64bit)
Recommends:     dejavu-sans-fonts
# PDF preview
Recommends:     poppler-utils

%description
Winc is a desktop code editor with its own rendering engine, language-server
integration, Git support, a built-in terminal and SSH remote editing. This
package installs upstream's stable Linux binaries; updates are managed by DNF.

%prep
%setup -q -c -T
echo '%{SHA256SUM}  %{SOURCE0}' | sha256sum -c -
rpm2cpio %{SOURCE0} | cpio -idm --quiet

%build

%install
mkdir -p %{buildroot}%{_datadir}
cp -a usr/bin %{buildroot}%{_prefix}/
cp -a usr/share/{applications,icons,kio,mime,nemo} %{buildroot}%{_datadir}/

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/*.desktop
test "$(%{buildroot}%{_bindir}/winc --version)" = "winc %{version}"

%files
%license usr/share/licenses/winc/LICENSE usr/share/licenses/winc/NOTICE
%{_bindir}/winc
%{_bindir}/winc-pty
%{_datadir}/applications/winc.desktop
%{_datadir}/applications/winc-url-handler.desktop
%{_datadir}/icons/hicolor/256x256/apps/winc.png
%{_datadir}/icons/hicolor/scalable/mimetypes/application-x-winc-project.svg
%{_datadir}/kio/
%{_datadir}/mime/packages/winc.xml
%{_datadir}/nemo/

%changelog
%autochangelog
