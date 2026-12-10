# COPR Packages

RPM specs for [lemmy/favorites](https://copr.fedorainfracloud.org/coprs/lemmy/favorites/).

```sh
sudo dnf copr enable lemmy/favorites
sudo dnf install <package>
```

## Stable release updates

GitHub Actions workflows for `cava`, `dotter`, `gitcomet`, `lazygit`,
`limine-snapper-sync`, `omp-gui`, `protonplus`, `rhun`, and `tuios` check for stable upstream releases every
6 hours and can also be run manually. They update each package's spec, reset
the RPM release to `1`, commit the change, and trigger a build in
`lemmy/favorites` when its latest successful version differs from upstream.

limine-snapper-sync releases are fetched from GitLab; the others use GitHub.
ProtonPlus and omp-gui updates also refresh the source SHA256 checked by their specs.

These workflows use the existing `COPR_CONFIG` repository secret. Each COPR
package must build from this repository's default branch using its spec.
GitHub Actions must be allowed to push to that branch.

## Ardia

```sh
sudo dnf install ardia
```

Repackages [Ardia's](https://github.com/ardia-browser/ardia) upstream Linux
x86_64 browser, including nightly prereleases, with its desktop entry, icon,
password reauthentication policy, upstream documentation and Chromium sandbox helper. Launch with
`ardia`. The package does not change the default browser or disable the sandbox.

The workflow checks every 6 hours at 00:53, 06:53, 12:53 and 18:53 UTC and supports manual runs. It selects
the newest published versioned release with a Linux `.deb`, verifies its
GitHub SHA256 digest, updates the pinned spec and triggers `ardia` in
`lemmy/favorites` using `COPR_CONFIG`. RPM versions use `~` for prereleases.
Configure that COPR package to build from `ardia/ardia.spec` on this
repository's default branch. Checks build only when the newest release
differs from the latest successful COPR build.

## Compass

```sh
sudo dnf install compass
```

Repackages [Compass's](https://github.com/Compass-Browser/Compass) upstream
Linux x86_64 tarball, including prereleases, into `/usr/lib/compass` with a
desktop entry, icons and the setuid Chromium sandbox helper. Launch with `compass`.

The workflow checks daily at 05:33 UTC and
supports manual runs. It selects the newest published release with a Linux
`.tar.xz` (most upstream builds have none), verifies its GitHub SHA256 digest,
updates the spec and triggers `compass` in `lemmy/favorites`. Configure that
COPR package to build from `compass/compass.spec` on the default branch.

## Acira Browser

```sh
sudo dnf install acira-browser
```

Repackages [Acira's](https://acirabrowser.com) upstream Linux x86_64 AppImage
(beta channel; Insiders builds are skipped) into `/usr/lib/acira-browser` with its
desktop entry, icon, password reauthentication polkit policy and the setuid
Chromium sandbox helper. Launch with `acira-browser`. Acira's self-updater only
works inside the AppImage, so it stays inactive; updates arrive through DNF.

The workflow checks every 6 hours at minute 13 and supports manual runs. It
selects the newest `v<version>-linux-<commit>` release with an AppImage and setup
files, verifies their GitHub SHA256 digests, updates the spec and triggers
`acira-browser` in `lemmy/favorites`. RPM versions use `~` for the beta suffix.
Configure that COPR package to build from `acira-browser/acira-browser.spec` on
the default branch.

## ilo

```sh
sudo dnf install ilo
```

Repackages [ilo's](https://github.com/MartinPTielemans/ilo) upstream Linux
x86_64 Flatpak bundle into `/usr/lib/ilo` with its desktop entry, icon,
AppStream metadata and enterprise policy path (`/etc/ilo/policies`), using
Chromium's native namespace sandbox. Launch with `ilo`. Updates arrive through
DNF.

The workflow checks every 6 hours at minute 33 and supports manual runs. It
selects the newest stable release with `ilo-linux-x86_64.flatpak`, verifies its
GitHub SHA256 digest, updates the spec and triggers `ilo` in `lemmy/favorites`.
Configure that COPR package to build from `ilo/ilo.spec` on the default branch.

## woven

```sh
sudo dnf install woven
```

Repackages [woven's](https://github.com/tielemans-dev/woven) (ilo's successor)
upstream Linux x86_64 nightly Flatpak bundle into `/usr/lib/woven` with its
desktop entry, icon, AppStream metadata and enterprise policy path
(`/etc/woven/policies`), using Chromium's native namespace sandbox. Nothing is
compiled. Launch with `woven`. Updates arrive through DNF.

The workflow checks every 6 hours at minute 13 and supports manual runs. It
selects the newest `vX.Y.Z-nightly.N` release with `woven-linux-x86_64-N.flatpak`,
verifies its GitHub SHA256 digest, updates the spec and triggers `woven` in
`lemmy/favorites`. RPM versions use `~` for the nightly suffix. Configure that
COPR package to build from `woven/woven.spec` on the default branch.

## Protokol

```sh
sudo dnf install protokol
```

Repackages Hexler's proprietary freeware for x86_64 and aarch64 with upstream
icons and an application-menu entry. Launch with `protokol`. Redistribution
was approved by Hexler support on the condition that updates are automated.

The workflow checks [Hexler's releases](https://hexler.net/protokol/releases)
daily at 05:23 UTC and can also be run manually. It selects the newest Linux
release available for both architectures, verifies upstream SHA256 checksums,
updates the spec and pinned checksums, and triggers the `protokol` package in
`lemmy/favorites` using `COPR_CONFIG`. The RPM version includes Hexler's build
number to detect build-only updates. Configure that COPR package to build from
`protokol/protokol.spec` on this repository's default branch.

The source RPM includes both architecture payloads; binary builds select and
verify the matching one, regardless of the source builder's architecture.

## KodeLife

```sh
sudo dnf install kodelife
```

Repackages [Hexler's KodeLife](https://hexler.net/kodelife), a proprietary
real-time GPU shader editor, for x86_64 and aarch64. Launch with `kodelife`
or the application-menu entry. Includes upstream application and project icons,
the `.klproj` MIME type, and file-opening support. The package does not include
a license key or change the application's licensing.
See the [upstream EULA](https://hexler.net/kodelife/eula).

The GitHub Actions workflow checks Hexler's releases daily at 05:43 UTC and
supports manual runs. Like Protokol, it waits for both Linux architectures,
verifies upstream SHA256 checksums, updates the spec and pinned checksums,
and triggers the `kodelife` package in `lemmy/favorites` using `COPR_CONFIG`.
The RPM version includes the upstream build number. Both payloads are included
in the source RPM to support source builders of either architecture.
The COPR package uses `kodelife/kodelife.spec` on this repository's default branch.

## Umbriel

```sh
sudo dnf install umbriel-git xdg-desktop-portal-umbriel-git
```

Log out and back in to use an updated compositor. Upgrades no longer restart
Umbriel, but upgrading from an older build can still end the session: run that
upgrade from a TTY after logging out.

Umbriel packages are built for Fedora 44 and newer only; Fedora 43 lacks
`wlroots-0.20` and `libdisplay-info >= 0.3.0`.

The snapshot spec declares Umbriel's direct Meson dependencies explicitly,
including `libeis-1.0 >= 1.3`, `libdisplay-info >= 0.3.0`, `libsystemd >= 243`,
and the XCB libraries, rather than relying on transitive wlroots dependencies.

## Noctalia Greeter

```sh
sudo dnf install noctalia-greeter-git
```

Set the session wrapper in `/etc/greetd/config.toml`:

```toml
[default_session]
command = "/usr/bin/noctalia-greeter-session"
user = "greetd"
```

The package creates `/var/lib/noctalia-greeter` for the `greetd` user.

Built for Fedora 44 and newer only; Fedora 43 lacks `wlroots-0.20`.

## Luciole

```sh
sudo dnf install luciole-git
```

Nightly snapshot of [Luciole](https://github.com/noctalia-dev/luciole), the
Noctalia Wayland file manager. Ships its FileManager1 D-Bus service and
FileChooser portal backend; neither is selected by default (see upstream
`PACKAGING.md`). Built for Fedora 44 and newer only, like the other Noctalia
packages.

## Building Fluxer Canary

`fluxer-canary/generate-srpm.sh <resultdir>` generates the spec from the latest
canary release.

## rhun

```sh
sudo dnf install rhun
```

Repackages the stable upstream Linux x86_64 release of
[rhun](https://github.com/vshvedov/rhun), a code editor written in assembly
(static binary, desktop entry, `rhun://` link handler, icons). The workflow
checks for a new tagged release daily at 05:17 UTC and can also be run
manually; it bumps `rhun/rhun.spec` and triggers the `rhun` COPR package.

## Lapce

```sh
sudo dnf install lapce
```

Repackages [Lapce's](https://github.com/lapce/lapce) stable Linux x86_64
tarball with the upstream desktop entry, icon, and AppStream metadata.
Lapce's self-updater is disabled in this binary; updates arrive through DNF.

The workflow checks stable releases daily at 05:27 UTC and supports manual
runs. It verifies new tarballs against GitHub's SHA-256 digest, updates the
pinned spec, and triggers the `lapce` COPR build if that version has not built
successfully. Configure the COPR package to build `lapce/lapce.spec` from
this repository's default branch using the existing `COPR_CONFIG` secret.

## TUIOS

```sh
sudo dnf install tuios
```

Builds the stable upstream release from source with the default pure-Go terminal
backend. Requires a true-color terminal; run `tuios` to start a session.

## omp GUI

```sh
sudo dnf install omp-gui
```

Repackages the stable upstream Linux x86_64 release, including Electron and the
bundled omp agent; no separate omp, Bun, or Node installation is required.
Launch `omp-gui` or use the application-menu entry, with the upstream icon and
`omp://` link handling. The package does not replace the `omp` CLI.
Rosé Pine is included in upstream releases starting with 0.9.30; the package
ships the upstream themes without modifying the application bundle.

The update workflow checks every 6 hours and can also be run manually. It waits
until the release's Linux `.deb` asset is available, refreshes its SHA256 and
the spec version, and triggers the `omp-gui` COPR package build. Installed
packages receive new builds through normal DNF updates.
