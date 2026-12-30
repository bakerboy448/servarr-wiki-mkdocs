---
title: Lidarr Installation
description: Instructions and Guides for Installation of Lidarr
tags:
  - lidarr
  - docker
  - installation
  - guide
  - scripts
  - setup
---

# By Platform

[<i class="fab fa-windows"></i> Windows](installation/windows.md)&nbsp;&nbsp;&nbsp;&nbsp;[<i class="fab fa-linux"></i> Linux](installation/linux.md)&nbsp;&nbsp;&nbsp;&nbsp;[<i class="fab fa-apple"></i> macOS](installation/macos.md)&nbsp;&nbsp;&nbsp;&nbsp;[<i class="fab fa-freebsd"></i> FreeBSD](installation/freebsd.md)&nbsp;&nbsp;&nbsp;&nbsp;[<i class="fab fa-docker"></i> Docker](installation/docker.md)

# Recommended Guides

- [Setup Reverse Proxy *Complete guide for reverse proxy setup with Nginx or Apache*](installation/reverse-proxy.md)

# Post-install configuration

Small configuration tweaks that apply regardless of platform. For installation itself, use the platform links above.

<div id="disable-browser-launch"></div>

## Disable browser-on-startup

By default Lidarr opens a browser window to its UI when it starts. Three ways to turn that off (pick whichever fits your setup):

- **Settings UI:** on Windows, when Lidarr doesn't run as a service, Settings → General has an **Open browser on start** checkbox. Uncheck it and save. The checkbox isn't present on other installs, so use one of the options below there.
- **Command-line flag:** add `-nobrowser` (Linux/macOS) or `/nobrowser` (Windows) to the Lidarr invocation. For systemd services, add the flag to the `ExecStart=` line in the unit file; for Windows services, edit the service command via `sc config` or directly in the registry. Docker containers never open a browser, so this flag is irrelevant there.
- **Config file:** stop Lidarr, open `config.xml` in the [AppData directory](appdata-directory.md), and set `<LaunchBrowser>False</LaunchBrowser>`. Start Lidarr.

Pick one. They don't stack.
