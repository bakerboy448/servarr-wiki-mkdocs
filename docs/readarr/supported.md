---
title: Readarr Supported (Retired)
description: Supported features for the retired Readarr application
---

# Announcement: Retirement of Readarr

We would like to announce that the [Readarr project](https://github.com/Readarr/Readarr) has been retired. This difficult decision was made due to a combination of factors: the project's metadata has become unusable, we no longer have the time to remake or repair it, and the community effort to transition to using Open Library as the source has stalled without much progress.

Third-party metadata mirrors exist, but as we're not involved with them at all, we cannot provide support for them. Use of them is entirely at your own risk. The most popular mirror appears to be [rreading-glasses](https://github.com/blampe/rreading-glasses).

Without anyone to take over Readarr development, we expect it to wither away, so we still encourage you to seek alternatives to Readarr.

## Key Points

- Effective Immediately: The retirement takes effect immediately. Please stay tuned for any possible further communications.
- Support Window: We will provide support during a brief transition period to help with troubleshooting non metadata related issues.
- Alternative Solutions: Users are encouraged to explore and adopt any other possible solutions as alternatives to Readarr.
- Opportunities for Revival: We are open to someone taking over and revitalizing the project. If you are interested, please get in touch.
- Gratitude: We extend our deepest gratitude to all the contributors and community members who supported Readarr over the years.

Thank you for being part of the Readarr journey. For any inquiries or assistance during this transition, please contact our team.

Sincerely,
The Servarr Team

:::caution
This page is a work in progress and requires additional effort.
:::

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
- <span id="rtorrent"></span>rTorrent
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="sabnzbd"></span>SABnzbd
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="torrentblackhole"></span>Torrent Blackhole
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="transmission"></span>Transmission
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="usenetblackhole"></span>Usenet Blackhole
    - [Refer to the Settings Page](settings.md#download-clients)
- <span id="utorrent"></span>uTorrent
    - [Refer to the Settings Page](settings.md#download-clients)
    - Due to uTorrent being adware and formerly spyware, it is not reconmended. Most users use qBittorrent
- <span id="vuze"></span>Vuze
    - [Refer to the Settings Page](settings.md#download-clients)

<div id="indexer"></div>

# Indexers

## Usenet

- <span id="newznab"></span>Newznab
    - [Refer to the Settings Page](settings.md#indexer-settings)
    - Newznab is a standardized API used by many usenet indexing sites. Many presets are available, but all require an API key to be accessible.
    - Indexer Applications like [Prowlarr](../prowlarr.md) and [NZBHydra2](https://github.com/theotherp/nzbhydra2) can provide advanced capabilities such as stat tracking.
- <span id="omgwtfnzbs"></span>omgwtfnzbs
    - A Private usenet indexer
    - [Refer to the Settings Page](settings.md#indexer-settings)

## Torrents

- <span id="filelist"></span>FileList
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="gazelle"></span>Gazelle API
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="iptorrents"></span>IP Torrents
    - Private Tracker
    :::note
    IP Torrents' native implementation does not support Search
    :::
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="nyaa"></span>Nyaa
    - Torrent Tracker for Japanese Media (Anime) exclusively.
    :::note
    Nyaa frowns upon automation and frequently will ban your IP.
    :::
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="torrentrssindexer"></span>Torrent RSS Feed
    - Generic torrent RSS feed parser.
    :::note
    The RSS feed must contain a `pubdate`. The release size is recommended as well.
    :::
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="torrentleech"></span>TorrentLeech
    - Private Indexer
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="torznab"></span>Torznab
    - Torznab is a wordplay on Torrent and Newznab. It uses the same structure and syntax as the Newznab API specification, but exposing torrent-specific attributes and .torrent files. Thus supports a recent RSS feed AND backlog searching capabilities. The specification is not maintained nor supported by the Newznab organization. (The same API  specification is shared with nZEDb)
    - This is primarily only supported by [Prowlarr](../prowlarr.md) and [Jackett](https://github.com/Jackett/Jackett)
    - [Refer to the Settings Page](settings.md#indexer-settings)

<div id="notification"></div>

# Notifications

- <span id="boxcar"></span>Boxcar
- <span id="customscript"></span>Custom Script
    - This allows you to make a custom script for when a particular action happens this script will run. See [Custom Scripts](custom-scripts.md) for more details.
- <span id="discord"></span>Discord
    - By far one of the most common ways to push notifications of actions happening on your Readarr
- <span id="email"></span>Email
    - Simply send yourself or somebody you want to annoy with email. If you're using Gmail, you need to enable less secure apps. If you're using Gmail and have 2-factor authentication enabled you need to use an App Specific password.

:::note
You can use a "pretty address" like `SomePrettyName <email@example.org>`
:::

- <span id="goodreadsbookshelf"></span>GoodReads Bookshelves
- <span id="goodreadsownedbooks"></span>GoodReads Owned Books
- <span id="gotify"></span>Gotify
- <span id="join"></span>Join
- <span id="mailgun"></span>Mailgun
- <span id="notifiarr"></span>Notifiarr
    - See the entry on [Useful Tools - Notifiarr](../useful-tools.md#notifiarr-fka-discord-notifier)
- <span id="prowl"></span>Prowl
- <span id="pushbullet"></span>Pushbullet
- <span id="pushover"></span>Pushover
- <span id="sendgrid"></span>SendGrid
- <span id="slack"></span>Slack
- <span id="subsonic"></span>Subsonic
- <span id="synologyindexer"></span>Synology Indexer
- <span id="telegram"></span>Telegram
- <span id="twitter"></span>Twitter
    - See this [Tips and Tricks entry](../useful-tools.md#twitter-connect)
- <span id="webhook"></span>Webhook

<div id="importlist"></div>

# Lists

- <span id="goodreadsbookshelf"></span>GoodReads Bookshelves
    - (Advanced Option) User Id - Enter a userid here if it is not your userid you're added.
    - Bookshelves - Select which bookshelves to import from GoodReads
    - Authenticate with GoodReads - Click the button to authenticate with GoodReads.

:::note
Multiple GoodReads users may be added as separate lists. In addition to using an authenticated user other users can be added by enabling advanced options and entering the User ID, then clicking Authenticate with GoodReads to fetch the user's shelves.
:::

- <span id="goodreadsownedbooks"></span>GoodReads Owned Books
    - (Advanced Option) User Id - Enter a userid here if it is not your userid you're added.
    - Bookshelves - Select which bookshelves to import from GoodReads
    - Authenticate with GoodReads - Click the button to authenticate with GoodReads.

:::note
Multiple GoodReads users may be added as separate lists. In addition to using an authenticated user other users can be added by enabling advanced options and entering the User ID, then clicking Authenticate with GoodReads to fetch the user's shelves.
:::

- <span id="goodreadslistimportlist"></span>GoodReads Lists
    - List ID - Enter the GoodReads public List ID to add as a list
- <span id="goodreadsseriesimportlist"></span>GoodReads Series
    - Series ID - Enter the GoodReads Series ID to add as a list
- <span id="lazylibrarianimport"></span>LazyLibrarian
    - Url - URL of your LazyLibrarian Instance
    - API Key - API Key of your LazyLibrarian Instance
- <span id="readarrimport"></span>Readarr
    - Full Url - Full URL of the Readarr instance to import from e.g. `http://localhost:8787/readarr`
    - API Key - API Key of the Readarr Instance to import from
    - Profiles - Profiles from the Readarr instance to import from
    - Tags - Tags from the Readarr instance to import from

# Metadata

- <span id="calibre"></span>Calibre
    - [Refer to the Settings page](settings.md#write-metadata-to-book-files)
- Audio Tagging  #audiotagging}
    - [Refer to the Settings page](settings.md#write-metadata-to-book-files)
