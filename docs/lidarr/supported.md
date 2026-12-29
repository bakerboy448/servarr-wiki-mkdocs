---
title: Lidarr Supported
description: List of supported music indexers, trackers, and download clients compatible with Lidarr
tags:
  - lidarr
  - indexers
  - music
  - supported
  - download-clients
  - compatibility
  - trackers
---

This page is the disambiguation target for all **More Info** links in the Lidarr UI. Each entry corresponds to a specific integration type.

:::note
Lidarr includes these integrations natively. Add more download clients and indexers (including slskd, Deezer, Tidal, and others) via [plugins](plugins.md).
:::

<div id="downloadclient"></div>

## Download Clients

- <span id="aria2"></span>Aria2
    - Open-source, multi-protocol download utility supporting HTTP/HTTPS, FTP, SFTP, BitTorrent and Metalink.
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="deluge"></span>Deluge
    - Open-source, cross-platform BitTorrent client with a web UI and remote daemon.
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="torrentdownloadstation"></span>Download Station
    - Synology NAS built-in download manager. Handles torrent downloads natively without a separate client.
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="usenetdownloadstation"></span>Download Station
    - Synology NAS built-in download manager. Handles Usenet downloads natively without a separate client.
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="flood"></span>Flood
    - Modern web UI for rTorrent (and other torrent backends) with a clean interface and real-time updates.
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="torrentfreeboxdownload"></span>Freebox Download
    - Download client built into Free's Freebox home router/gateway.
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="hadouken"></span>Hadouken
    - Open-source BitTorrent client with a web UI.
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="nzbget"></span>NZBGet
    - Efficient, low-resource Usenet downloader. A common alternative to SABnzbd.
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="nzbvortex"></span>NZBVortex
    - Mac-native Usenet client.
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="pneumatic"></span>Pneumatic
    - NZB client that drops files into a watch folder. Primarily used with Kodi.
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="qbittorrent"></span>qBittorrent
    - Popular open-source BitTorrent client with a web UI. Widely recommended as the default choice.
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="rtorrent"></span>rTorrent
    - Terminal-based BitTorrent client, often paired with the ruTorrent web UI.
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="sabnzbd"></span>SABnzbd
    - Open-source Usenet client. One of the most widely used Usenet downloaders.
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="torrentblackhole"></span>Torrent Blackhole
    - Watches a folder for `.torrent` files. Use this if your torrent client doesn't have a direct API integration.
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="transmission"></span>Transmission
    - Lightweight, cross-platform BitTorrent client with a web UI. Popular on Linux and NAS devices.
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="usenetblackhole"></span>Usenet Blackhole
    - Watches a folder for `.nzb` files. Use this if your Usenet client doesn't have a direct API integration.
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="utorrent"></span>uTorrent
    - Long-standing BitTorrent client. Past versions bundled adware in the installer, which led many users toward alternatives such as qBittorrent.
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="vuze"></span>Vuze
    - Java-based BitTorrent client with an advanced feature set including swarm merging and built-in search.
    - [Refer to the Settings Page](settings.md#download-clients)

<div id="indexer"></div>

## Indexers

### Usenet

- <span id="newznab"></span>Newznab
    - Standardised API used by most Usenet indexing sites. Many presets are available, but all require an API key. Indexer aggregators like [Prowlarr](../prowlarr.md) and [NZBHydra2](https://github.com/theotherp/nzbhydra2) can manage more than one Newznab indexer from a single interface.
    - [Refer to the Settings Page](settings.md#indexer-settings)

### Torrents

- <span id="filelist"></span>FileList
    - Private torrent tracker with a broad content library.
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="gazelle"></span>Gazelle API
    - Generic indexer for Gazelle-based private trackers. If your tracker has its own dedicated entry on this page, for example Redacted, use that entry instead; use Gazelle API only for Gazelle-based trackers without a specific Lidarr indexer type.
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="headphones"></span>Headphones VIP
    - Legacy music indexer aggregator from the Headphones era.
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="iptorrents"></span>IP Torrents
    - Private tracker.
    :::note
    IP Torrents' native implementation doesn't support Search.
    :::
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="nyaa"></span>Nyaa
    - Public Japanese torrent indexer. Covers anime, manga, and music.
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="redacted"></span>Redacted
    - Premier private music tracker. Requires an account with the Redacted community.
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="torrentrssindexer"></span>Torrent RSS Feed
    - Generic torrent RSS feed parser.
    :::note
    The RSS feed must contain a `pubdate`. The release size is recommended as well.
    :::
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="torrentleech"></span>TorrentLeech
    - Private tracker.
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="torznab"></span>Torznab
    - Standardised API for torrent indexers, based on the Newznab specification with torrent-specific extensions. Supports RSS feeds and backlog searching. Primarily provided by [Prowlarr](../prowlarr.md) and [Jackett](https://github.com/Jackett/Jackett).
    - [Refer to the Settings Page](settings.md#indexer-settings)

<div id="notification"></div>

## Notifications

- <span id="apprise"></span>Apprise
    - Allows notifications to be sent to many popular notification services via a single interface.
- <span id="customscript"></span>Custom Script
    - Runs a user-supplied script when a specified event occurs. See [Custom Scripts](custom-scripts.md) for the full list of available environment variables and example scripts.
- <span id="discord"></span>Discord
    - Sends notifications to a Discord channel via webhook. One of the most commonly used notification integrations.
- <span id="email"></span>Email
    - Sends notification emails. If you use Gmail, enable App Passwords under your Google account security settings rather than using your main password.
    :::note
    You can use a display name with the address: `Your Name <email@example.com>`
    :::
- <span id="mediabrowser"></span>Emby / Jellyfin
    - Notifies an Emby or Jellyfin server to refresh its music library after a track is imported or upgraded.
- <span id="gotify"></span>Gotify
    - Self-hosted push notification server.
- <span id="join"></span>Join
    - Push notification service for Android devices.
- <span id="xbmc"></span>Kodi
    - Notifies a Kodi instance to refresh its music library after a track is imported or upgraded. Kodi is a free, open-source media centre application.
- <span id="mailgun"></span>Mailgun
    - Transactional email API service for sending notification emails.
- <span id="notifiarr"></span>Notifiarr
    - See [Useful Tools — Notifiarr](../useful-tools.md#notifiarr-fka-discord-notifier)
- <span id="ntfy"></span>ntfy.sh
    - Self-hostable push notification service with a simple HTTP API.
- <span id="plexserver"></span>Plex Media Server
    - Notifies a Plex Media Server to refresh its music library after a track is imported or upgraded.
- <span id="prowl"></span>Prowl
    - iOS push notification service.
- <span id="pushbullet"></span>Pushbullet
    - Cross-platform notification and file sharing service.
- <span id="pushcut"></span>Pushcut
    - iOS app for automation and notifications.
- <span id="pushover"></span>Pushover
    - Simple push notification service for mobile devices.
- <span id="sendgrid"></span>SendGrid
    - Transactional email API service for sending notification emails.
- <span id="signal"></span>Signal
    - Sends notifications via the Signal messaging app. Requires a running [Signal-CLI](https://github.com/AsamK/signal-cli) instance.
- <span id="simplepush"></span>Simplepush
    - Simple push notification service requiring no account.
- <span id="slack"></span>Slack
    - Sends notifications to a Slack channel via webhook.
- <span id="subsonic"></span>Subsonic
    - Notifies a Subsonic-compatible server to update its music library.
- <span id="synologyindexer"></span>Synology Indexer
    - Triggers a Synology NAS media indexer scan after a track is imported or upgraded.
- <span id="telegram"></span>Telegram
    - Sends notifications to a Telegram chat or channel via a bot.
- <span id="twitter"></span>Twitter
    - Posts notifications to a Twitter account.
- <span id="webhook"></span>Webhook
    - Sends an HTTP POST request to a configured URL when events occur.

<div id="importlist"></div>

## Lists

- <span id="customimport"></span>Custom List
    - Import artists from a manually maintained list.
- <span id="headphonesimport"></span>Headphones
    - Import artists from a [Headphones](https://github.com/rembo10/headphones) instance.
- <span id="lastfmtag"></span>Last.fm Tag
    - Import artists via a Last.fm genre or style tag.
- <span id="lastfmuser"></span>Last.fm User
    - Import artists from a Last.fm user's listening history or loved tracks.
- <span id="lidarrimport"></span>Lidarr
    - Sync monitored artists from another Lidarr instance.
- <span id="lidarrlists"></span>Lidarr Lists
    - Import artists from curated Lidarr community lists.
- <span id="musicbrainzseries"></span>MusicBrainz Series
    - Import artists belonging to a [MusicBrainz Series](https://musicbrainz.org/doc/Series).
- <span id="spotifyfollowedartists"></span>Spotify Followed Artists
    - Import artists you follow on Spotify.
- <span id="spotifyplaylist"></span>Spotify Playlists
    - Import artists from your Spotify playlists.
- <span id="spotifysavedalbums"></span>Spotify Saved Albums
    - Import artists from your Spotify saved albums.

## Metadata

Each consumer below is configured separately under **Settings → Metadata**. Enabling a consumer expands its own settings block with **Artist Metadata**, **Album Metadata**, **Artist Images**, and **Album Images** toggles, distinct from the **Write Metadata to Audio Files** panel used for tagging audio files themselves.

- <span id="xbmcmetadata"></span>Kodi (XBMC) / Emby
    - Writes `artist.nfo` and `album.nfo` sidecar files. Also writes images: for artists, the poster as `folder.jpg` alongside banner, fanart, and logo/clearlogo files; for albums, the cover as `folder.jpg` and disc art as `discart.jpg`. Compatible with Kodi and Emby/Jellyfin.
    - [Refer to the Settings Page](settings.md#metadata)
- <span id="roksboxmetadata"></span>Roksbox
    - Writes `.xml` track metadata files. For artist images, writes a single image, the poster if one exists, otherwise the first available image, named after the artist folder itself. Doesn't write album images.
    - [Refer to the Settings Page](settings.md#metadata)
- <span id="wdtvmetadata"></span>WDTV
    - Writes `.xml` track metadata files only. The Artist Images and Album Images toggles appear in its settings but don't do anything; this consumer never writes image files.
    - [Refer to the Settings Page](settings.md#metadata)
