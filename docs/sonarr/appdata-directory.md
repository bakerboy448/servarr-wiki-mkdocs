---
title: Sonarr Appdata Directory
description: Guide to Sonarr application data directory structure, configuration files, and data management
tags:
  - sonarr
  - appdata
  - configuration
  - directory
  - files
  - data
  - structure
---

:::note
Below are the default paths for the application data directory
:::

:::caution
All instances of `$USER` are placeholders for the user the application is running under.
:::

# Windows

`C:\ProgramData\Sonarr`

# Linux

Unless otherwise specified Sonarr will store it's application data in the home folder of the user Sonarr is running under `/home/$USER/.config/Sonarr` or `~/.config/Sonarr`

:::note
For installs made with the Debian / Ubuntu install script, it defaults to `/var/lib/sonarr`
:::

<div id="os-x"></div>

# MacOS (OSX)

`/Users/$USER/.config/Sonarr` or `~/.config/Sonarr`

# Synology

If you are using the SynoCommunity package for Sonarr, this is where you should expect to find your appdata. If you are using Docker on your Synology NAS, look below in the Docker section.

## DSM 7 and above

`/volume1/@appdata/sonarr/.config/Sonarr`

## DSM 6 and below

`/volume1/@appstore/sonarr/var/.config/Sonarr`

:::note
The older SynoCommunity "Sonarr v3" package is named `nzbdrone`. If you still run it, use `nzbdrone` in place of `sonarr` in these paths
:::

# QNAP

`/share/MD0_DATA/homes/admin/.config/Sonarr`

`/share/CACHEDEV1_DATA/Sonarr_CONFIG`

# Docker

`/config`

- This will vary based on where the user maps `/config` to on their host system

# Arguments

The `-data=` argument forces the location of the AppData folder, so your startup command may be forcing a specific location. This is required when trying to run multiple instances. On Windows this would be `/data=`

The `-nobrowser` argument refrains from launching/opening the browser on startup. On Windows this would be `/nobrowser`
