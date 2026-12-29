---
title: Sonarr Supported
description: Comprehensive list of supported indexers, download clients, and services for Sonarr
tags:
  - sonarr
  - supported
  - indexers
  - download-clients
  - services
  - compatibility
---

!!! warning
    This page is a work in progress and requires additional effort.

This page is the disambiguation page for all "supported" wiki links (i.e. typically `More Info` in the UI).

<div id="downloadclient"></div>

# Download Clients

- <span id="aria2"></span>Aria2
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="deluge"></span>Deluge
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="torrentdownloadstation"></span>Download Station
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="usenetdownloadstation"></span>Download Station
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="flood"></span>Flood
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="hadouken"></span>Hadouken
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="nzbget"></span>NZBGet
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="nzbvortex"></span>NZBVortex
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="pneumatic"></span>Pneumatic
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="qbittorrent"></span>qBittorrent
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="rqbit"></span>RQBit
    - Added in Sonarr v5.0.0.2569 (pre-release). [Refer to the Settings Page](settings.md#download-clients)
- <span id="rtorrent"></span>rTorrent
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="sabnzbd"></span>SABnzbd
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="torrentfreeboxdownload"></span>Freebox Download
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="torrentblackhole"></span>Torrent Blackhole
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="transmission"></span>Transmission
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="usenetblackhole"></span>Usenet Blackhole
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="utorrent"></span>uTorrent
    - [Refer to the Settings Page](settings.md#download-clients)
    - Due to uTorrent being adware and formerly spyware, it is not recommended. Most users use Qbittorrent
- <span id="vuze"></span>Vuze
    - [Refer to the Settings Page](settings.md#download-clients)

<div id="indexer"></div>

# Indexers

## Usenet

- <span id="fanzub"></span>Fanzub
    - Usenet Indexer for Japanese Media (Anime) exclusively.
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="newznab"></span>Newznab
    - [Refer to the Settings Page](settings.md#indexer-settings)
    - Newznab is a standardized API used by many usenet indexing sites. Many presets are available, but all require an API key to be accessible.
    - Indexer Applications like [Prowlarr](../prowlarr.md) and [NZBHydra2](https://github.com/theotherp/nzbhydra2) can provide advanced capabilities such as stat tracking.
- <span id="omgwtfnzbs"></span>omgwtfnzbs
    - The native omgwtfnzbs implementation has been removed from Sonarr. Add it via the generic Newznab indexer instead.

## Torrents

- <span id="broadcasthenet"></span>BroadcasTheNet (BTN)
    - Private Tracker
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="filelist"></span>FileList
    - Private Tracker
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="hdbits"></span>HDBits
    - Private Tracker
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="iptorrents"></span>IP Torrents
    - Private Tracker
    !!! info
        IP Torrents' native implementation does not support Search. Use it via Prowlarr or Jackett as torznab instead
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="nyaa"></span>Nyaa
    - Torrent Tracker for Japanese Media (Anime) exclusively.
    - Nyaa searches by absolute episode number for Anime Series Types. Season and episode number searches need Anime Standard Format Search enabled on the indexer. Daily episode searches are not supported
    !!! warning
        - > Nyaa frowns upon automation and frequently will ban your IP.
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="torrentrssindexer"></span>Torrent RSS Feed
    - Generic torrent RSS feed parser.
    !!! info
        The RSS feed must contain a `pubdate`. The release size is recommended as well.
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="torrentleech"></span>TorrentLeech
    - Private Indexer
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="torznab"></span>Torznab
    - Torznab is a wordplay on Torrent and Newznab. It uses the same structure and syntax as the Newznab API specification, but exposing torrent-specific attributes and .torrent files. Thus supports a recent RSS feed AND backlog searching capabilities. The specification is not maintained nor supported by the Newznab organization. (The same API  specification is shared with nZEDb)
    - This is primarily only supported by [Prowlarr](../prowlarr.md) and [Jackett](https://github.com/Jackett/Jackett)
    - [Refer to the Settings Page](settings.md#indexer-settings)

!!! warning
    Many torrent trackers thrive on the community and may have rules in place that mandate site visits, karma, votes, comments, etc.
    Please review your tracker rules and etiquette, keep your community alive.
    We’re not responsible if your account is banned for disobeying rules or accruing Hit and Runs (HnRs)/low-ratio.

<div id="notification"></div>

# Notifications

- <span id="apprise"></span>Apprise
- <span id="customscript"></span>Custom Script
    - This allows you to make a custom script for when a particular action happens this script will run. See [Custom Scripts](custom-scripts.md) for more details.
- <span id="discord"></span>Discord
    - By far one of the most common ways to push notifications of actions happening on your Sonarr
    - Supported field types for On Grab:
        `Overview, Rating, Genres, Quality, Group, Size, Links, Release, Poster, Fanart, Indexer, CustomFormats, CustomFormatScore`
    - Supported field types for import notifications:
        `Overview, Rating, Genres, Quality, Codecs, Group, Size, Languages, Subtitles, Links, Release, Poster, Fanart, CustomFormats, CustomFormatScore`
    - Supported field types for On Manual Interaction Required:
        `Overview, Rating, Genres, Quality, Group, Size, Links, DownloadTitle, Poster, Fanart`
- <span id="email"></span>Email
    - Simply send yourself or somebody you want to annoy with email. If you're using Gmail, less secure apps are no longer supported. Turn on 2-Step Verification and use an App Password.

!!! info
    You can use a "pretty address" like `SomePrettyName <email@example.org>`

- <span id="mediabrowser"></span>Emby / Jellyfin
- <span id="gotify"></span>Gotify
- <span id="join"></span>Join
- <span id="xbmc"></span>Kodi
    - Kodi spawned from the love of media. It is an entertainment hub that brings all your digital media together into a beautiful and user friendly package. It is 100% free and open source, very customizable and runs on a wide variety of devices. It is supported by a dedicated team of volunteers and a huge community. By adding Kodi as a connection you can update Kodi's library when a new episode has been added to Sonarr.
- <span id="mailgun"></span>Mailgun
- <span id="notifiarr"></span>Notifiarr
- <span id="ntfy"></span>Ntfy.sh

- <span id="plexserver"></span>Plex Media Server
    - The server for your self hosted Plex system, Enabling this is much like Kodi will allow you to push an update to your plex server notifying it that a new/upgraded episode is available.
    - This is rarely needed and is only required if Plex is unable to watch the file system for changes.
    - In the handful of situations where Plex is unable to watch the file system using ionotify - such as certain types of remote mounts and a handful of older network mounts - it is suggested to use the app plexautoscan rather than the Plex connection

!!! warning
    Note that this may trigger a full library scan for the library/root folder the series is in.  It is strongly suggested to use the native Plex functionality that just watches the file system or to use a tool like [plexautoscan](https://github.com/l3uddz/plex_autoscan)

- <span id="prowl"></span>Prowl
- <span id="pushbullet"></span>Pushbullet
- <span id="pushcut"></span>Pushcut
- <span id="pushover"></span>Pushover
- <span id="sendgrid"></span>SendGrid
- <span id="signal"></span>Signal
    - Requires a [signal-cli REST API](https://github.com/bbernhard/signal-cli-rest-api) server, which uses [Signal-CLI](https://github.com/AsamK/signal-cli)
- <span id="simplepush"></span>Simplepush
- <span id="slack"></span>Slack
- <span id="synologyindexer"></span>Synology Indexer
- <span id="telegram"></span>Telegram
- <span id="trakt"></span>Trakt
- <span id="twitter"></span>Twitter
    - See this [Tips and Tricks entry](../useful-tools.md#twitter-connect)
- <span id="webhook"></span>Webhook

## Deprecated Notifications

These are no longer available in Sonarr.

- <span id="boxcar"></span>Boxcar
- <span id="plexhometheater"></span>Plex Home Theater
- <span id="plexclient"></span>Plex Media Center

<div id="importlist"></div>

# Lists

- <span id="anilistimport"></span>AniList
    - [Refer to the Settings Page](settings.md#import-lists)
- <span id="customimport"></span>Custom Lists
    - [Refer to the Settings Page](settings.md#import-lists)
- <span id="imdblistimport"></span>IMDb Lists
    - [Refer to the Settings Page](settings.md#import-lists)
    - The IMDb import list was removed in Sonarr v5.0.0.2569 (pre-release) because IMDb changed how `ls`-number lists are served and the feature became defunct. Sonarr v4 still shows this option, but it will not function.
- <span id="myanimelistimport"></span>MyAnimeList
    - [Refer to the Settings Page](settings.md#import-lists)
- <span id="pleximport"></span>Plex Watchlist
    - Simply add a Plex watchlist for the authenticated Plex user to Sonarr. Note that it's required that your list contain shows on it.
    - To have multiple user's watchlists you'll need to add each user's lists and authenticate with their Plex user.
- <span id="plexrssimport"></span>Plex Watchlist RSS
    - [Refer to the Settings Page](settings.md#import-lists)
- <span id="simkluserimport"></span>Simkl
    - [Refer to the Settings Page](settings.md#import-lists)
- <span id="sonarrimport"></span>Sonarr
    - TRaSH has [a guide](https://trash-guides.info/Sonarr/Tips/Sync-2-radarr-sonarr/) for syncing two instances
- <span id="traktlistimport"></span>Trakt List
    - Username - Ensure you enter the actual username of the user and not the user's name
    - List - Ensure you use the list name as presented in the list URL
    - Example: `https://trakt.tv/users/some-user-name/lists/trakt-list-name?sort=rank,asc`
        - Username: `some-user-name`
        - List: `trakt-list-name`
- <span id="traktpopularimport"></span>Trakt Popular List
- <span id="traktuserimport"></span>Trakt User

!!! info
    Trakt lists should contain shows, not individual episodes. Sonarr will only match and add shows.

# Metadata

- <span id="kometametadata"></span>Kometa
    - Enable - Enable metadata file creation for this metadata type
    !!! warning
        Kometa metadata is deprecated in Sonarr v4 and removed in Sonarr v5.0.0.2569 (pre-release).
- <span id="xbmcmetadata"></span>Kodi (XBMC) / Emby
    - Enable - Enable metadata file creation for this metadata type
    - Series Metadata - Create a `tvshow.nfo` with full series metadata
    - (Advanced Option) Series Metadata URL - Create tvshow.nfo with TheTVDb series URL
    - (Advanced Option) Series Metadata Episode Guide - Include a JSON formatted episode guide element in `tvshow.nfo`. Requires Series Metadata
    - (Advanced Option) Episode Metadata Image Thumbs - Include image thumb tags in `<filename>.nfo`. Requires Episode Metadata
    - Episode Metadata - Create `<filename>.nfo` for each episode
    - Series Images - Create various Series images including posters and banners named as `poster.jpg` and `banner.jpg`
    - Season Images - Create various Season images including posters and banners named as `season##-poster.jpg` and `season##-banner.jpg`
    - Episode Images - Create various Episode images such as thumnbnails named as named as `<filename>-thumb.jpg`
- <span id="plexmetadata"></span>Plex
    - Enable - Enable metadata file creation for this metadata type
    - Series Metadata - Create a `.plexmatch` file in the series root folder
    - Episode Mappings - Include episode mappings for all files in the `.plexmatch` file
- <span id="roksboxmetadata"></span>Roksbox
    - Enable - Enable metadata file creation for this metadata type
    - Episode Metadata - Create `Season##\<filename>.xml` for each episode
    - Series Images - Create `Series Title.jpg`
    - Season Images - Create `Season ##.jpg`
    - Episode Images - Create `Season##\<filename>.jpg`
- <span id="wdtvmetadata"></span>WDTV
    - Enable - Enable metadata file creation for this metadata type
    - Episode Metadata - Create `Season##\<filename>.xml` for each episode
    - Series Images - Create `folder.jpg`
    - Season Images - Create `Season ##\folder.jpg`
    - Episode Images - Create `Season##\<filename>.metathumb`
