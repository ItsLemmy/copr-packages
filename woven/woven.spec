%global debug_package %{nil}
%global __strip /bin/true
# Bundled Chromium, ANGLE/SwiftShader, Vulkan and optional Qt shim libraries must not satisfy or demand system sonames.
%global __provides_exclude_from ^/usr/lib/woven/.*$
%global __requires_exclude ^lib(Browser|EGL|GLESv2|Qt5|Qt6|qt5_shim|qt6_shim|vk_swiftshader|vulkan).*\\.so
%global upstream_version 0.1.0-nightly.8021
%global nightly 8021
%global SHA256SUM edd8b72fa272f499ac769b0994fd0ad262fb41fab5a4509348337ff1d6f0160e

Name:           woven
Version:        0.1.0~nightly.8021
Release:        1%{?dist}
Summary:        Open-source Chromium browser with a GPUI sidebar, Spaces and MCP agent support
License:        GPL-3.0-or-later AND Apache-2.0 AND BSD-3-Clause AND MIT AND ISC AND MPL-2.0 AND Unicode-3.0 AND Zlib AND OFL-1.1
URL:            https://github.com/tielemans-dev/woven
Source0:        %{url}/releases/download/v%{upstream_version}/woven-linux-x86_64-%{nightly}.flatpak
ExclusiveArch:  x86_64
BuildRequires:  flatpak
BuildRequires:  ostree-libs
BuildRequires:  python3-gobject-base
BuildRequires:  desktop-file-utils
BuildRequires:  findutils
Requires:       gtk3
Requires:       nss
Requires:       nspr
Requires:       alsa-lib
Requires:       cups-libs
Requires:       libsecret
Requires:       xdg-utils
Recommends:     vulkan-loader
Recommends:     hicolor-icon-theme

%description
woven is an open-source, Arc-style web browser built on ungoogled-chromium
with a GPUI interface: a sidebar of Spaces, pinned and today's tabs, split
views, a command bar, built-in uBlock Origin ad blocking, and an MCP server so
AI agents can work in your browser. This package extracts the upstream Linux
x86_64 nightly Flatpak bundle into /usr/lib/woven with its desktop entry, icon
and AppStream metadata, using Chromium's native namespace sandbox; updates
arrive through DNF.

%prep
%setup -q -c -T
echo '%{SHA256SUM}  %{SOURCE0}' | sha256sum -c -
python3 -c '
import gi
gi.require_version("OSTree", "1.0")
from gi.repository import OSTree, Gio
repo = OSTree.Repo.new(Gio.File.new_for_path("repo"))
repo.create(OSTree.RepoMode.ARCHIVE, None)
'
flatpak build-import-bundle --no-update-summary repo %{SOURCE0}
python3 -c '
import os, gi
gi.require_version("OSTree", "1.0")
from gi.repository import OSTree, Gio
repo = OSTree.Repo.new(Gio.File.new_for_path("repo"))
repo.open(None)
_, refs = repo.list_refs(None, None)
rev = next(iter(refs.values()))
# The bundle still keeps the browser under its pre-rename ilo/ directory.
for sub, dst in [("/files/ilo", "woven"), ("/export/share", "share")]:
    opts = OSTree.RepoCheckoutAtOptions()
    opts.mode = OSTree.RepoCheckoutMode.USER
    opts.subpath = sub
    repo.checkout_at(opts, -1, os.path.abspath(dst), rev, None)
'
rm -rf repo woven/extensions

%build

%install
mkdir -p %{buildroot}/usr/lib/woven %{buildroot}%{_bindir} %{buildroot}%{_sysconfdir}/woven
cp -a woven/. %{buildroot}/usr/lib/woven/
ln -s /usr/lib/woven/chrome %{buildroot}%{_bindir}/woven
ln -s /usr/lib/woven/policies %{buildroot}%{_sysconfdir}/woven/policies
desktop-file-install --dir=%{buildroot}%{_datadir}/applications share/applications/app.woven.browser.desktop
install -Dm644 share/icons/hicolor/scalable/apps/app.woven.browser.svg \
    %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/app.woven.browser.svg
install -Dm644 share/metainfo/app.woven.browser.metainfo.xml \
    %{buildroot}%{_datadir}/metainfo/app.woven.browser.metainfo.xml
find %{buildroot}/usr/lib/woven -mindepth 1 \
    -printf '/usr/lib/woven/%%P\n' | while read -r path; do
    if [ -d "%{buildroot}$path" ]; then echo "%%dir $path"; else echo "$path"; fi
done > woven.files

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/app.woven.browser.desktop

%files -f woven.files
%license woven/LICENSE woven/NOTICE woven/THIRD-PARTY.txt
%{_bindir}/woven
%dir %{_sysconfdir}/woven
%{_sysconfdir}/woven/policies
%dir /usr/lib/woven
%{_datadir}/applications/app.woven.browser.desktop
%{_datadir}/icons/hicolor/scalable/apps/app.woven.browser.svg
%{_datadir}/metainfo/app.woven.browser.metainfo.xml

%changelog
%autochangelog
