---
title: Radarr Supported
description: Comprehensive list of supported indexers, download clients, and services for Radarr
tags:
  - radarr
  - supported
  - indexers
  - download-clients
  - services
  - compatibility
---

# Table of Contents

!!! warning
    This page is a work in progress and requires additional effort.

This page is the disambiguation page for all `supported` wiki links (i.e. typically "more info" in the UI).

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
- <span id="torrentfreeboxdownload"></span>Freebox Download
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
    - Added in Radarr v6.4.1.10545 (pre-release; stable since v6.4.4.10685). [Refer to the Settings Page](settings.md#download-clients)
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
    - Due to utorrent being adware and formerly spyware, it is not recommended. Most users use Qbittorrent.
- <span id="vuze"></span>Vuze
    - [Refer to the Settings Page](settings.md#download-clients)

<div id="indexer"></div>

# Indexers

## Usenet

- <span id="newznab"></span>Newznab
    - [Refer to the Settings Page](settings.md#indexer-settings)
    - Newznab is a standardized API used by many usenet indexing sites. Many presets are available, but all require an API key to be accessible.
    - Indexer Applications like [Prowlarr](../prowlarr.md) and [NZBHydra2](https://github.com/theotherp/nzbhydra2) can provide advanced capabilities such as stat tracking.

## Torrents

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
    !!! info
        Nyaa frowns upon automation and frequently will ban your IP.
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="passthepopcorn"></span>Pass The Popcorn (PTP)
    - Private Tracker
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="torrentrssindexer"></span>Torrent RSS Feed
    - Generic torrent RSS feed parser.
    !!! info
        The RSS feed must contain a `pubdate`. The release size is recommended as well.
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="torrentpotato"></span>TorrentPotato
    - A legacy Couchpotato pre-Torznab format.
    - [Refer to the Settings Page](settings.md#indexer-settings)
- <span id="torznab"></span>Torznab
    - Torznab is a wordplay on Torrent and Newznab. It uses the same structure and syntax as the Newznab API specification, but exposing torrent-specific attributes and .torrent files. Thus supports a recent RSS feed AND backlog searching capabilities. The specification is not maintained nor supported by the Newznab organization. (The same API  specification is shared with nZEDb)
    - This is primarily only supported by [Prowlarr](../prowlarr.md) and [Jackett](https://github.com/Jackett/Jackett)
    - [Refer to the Settings Page](settings.md#indexer-settings)

!!! warning
    Many torrent trackers thrive on the community and may have rules in place that mandate site visits, karma, votes, comments, etc.
    Please review your tracker rules and etiquette, keep your community alive.
    We're not responsible if your account is banned for disobeying rules or accruing Hit and Runs (HnRs)/low-ratio.

<div id="notification"></div>

# Notifications

- <span id="apprise"></span>Apprise
- <span id="customscript"></span>Custom Script
    - This allows you to make a custom script for when a particular action happens this script will run. See [Custom Scripts](custom-scripts.md) for more details.
- <span id="discord"></span>Discord
    - By far one of the most common ways to push notifications of actions happening on your Radarr
- <span id="email"></span>Email
    - Simply send yourself or somebody you want to annoy with email. If you're using Gmail, turn on 2-Step Verification and use an App Password.

!!! info
    You can use a "pretty address" like `SomePrettyName <email@example.org>`

- <span id="mediabrowser"></span>Emby / Jellyfin
- <span id="gotify"></span>Gotify
- <span id="join"></span>Join
- <span id="xbmc"></span>Kodi
    - Kodi spawned from the love of media. It is an entertainment hub that brings all your digital media together into a beautiful and user friendly package. It is 100% free and open source, very customizable and runs on a wide variety of devices. It is supported by a dedicated team of volunteers and a huge community. By adding Kodi as a connection you can update Kodi's library when a new movie has been added to Radarr.
- <span id="mailgun"></span>Mailgun
- <span id="notifiarr"></span>Notifiarr
    - See the entry on [Useful Tools - Notifiarr](../useful-tools.md#notifiarr-fka-discord-notifier)
- <span id="ntfy"></span>ntfy.sh
- <span id="plexserver"></span>Plex Media Server
    - The server for your self hosted Plex system, Enabling this is much like Kodi will allow you to push an update to your plex server notifying it that a new/upgraded movie is available.
    - This is rarely needed and is only required if Plex is unable to watch the file system for changes.
    - In the handful of situations where Plex is unable to watch the file system using ionotify - such as certain types of remote mounts and a handful of older network mounts - it is suggested to use the app plexautoscan rather than the Plex connection
- A use a tool like [plexautoscan](https://github.com/l3uddz/plex_autoscan) is another option.

- <span id="prowl"></span>Prowl
- <span id="pushbullet"></span>Pushbullet
- <span id="pushcut"></span>Pushcut
- <span id="pushover"></span>Pushover
- <span id="pushsafer"></span>Pushsafer
- <span id="sendgrid"></span>SendGrid
- <span id="signal"></span>Signal
    - Needs a [signal-cli REST API](https://github.com/bbernhard/signal-cli-rest-api) server.
- <span id="simplepush"></span>Simplepush
- <span id="slack"></span>Slack
- <span id="synologyindexer"></span>Synology Indexer
- <span id="telegram"></span>Telegram
- <span id="trakt"></span>Trakt
- <span id="twitter"></span>Twitter
    - See this [Tips and Tricks entry](../useful-tools.md#twitter-connect)
- <span id="webhook"></span>Webhook

<div id="importlist"></div>

# Lists

- <span id="couchpotatoimport"></span>CouchPotato
- <span id="radarrlistimport"></span>Custom Lists
- <span id="imdblistimport"></span>IMDb Lists
    - The List/User ID field accepts `top250` (IMDb Top 250), `popular` (IMDb Most Popular), or an IMDb user ID of the form `ur12345678` (imports that user's public lists).
    - Custom IMDb lists and watchlists (the `ls`-number lists) are no longer supported. IMDb changed how those lists are served, so Radarr can no longer read them.
- <span id="pleximport"></span>Plex Watchlist
    - Requires: v4.1.0.6176+
    - Simply add a Plex watchlist for the authenticated Plex user to Radarr. Note that it's required that your list contain movies on it.
    - To have multiple user's watchlists you'll need to add each user's lists and authenticate with their Plex user.
- <span id="plexrssimport"></span>Plex Watchlist RSS
    - Add a Plex watchlist via an RSS feed URL.
- <span id="radarrimport"></span>Radarr
    - TRaSH has [a guide](https://trash-guides.info/Radarr/Tips/Sync-2-radarr-sonarr/) for syncing two instances
- <span id="rssimport"></span>RSS List
    - This list format inherit from old IMDB RSS feeds. It only needs a title and a year which can be useful for non-enriched data.
        > Year is directly parsed from the title tag value

        Here is a sample data :

        ```XML
        <rss>
          <channel>
              <title>My custom RSS list</title>
              <description></description>
              <link>http://example.com/rss</link>
              <lastBuildDate>Sun, 16 Jun 2024 13:54:33 GMT</lastBuildDate>
              <item>
                  <title><![CDATA[ Tehachapi (2023) ]]></title>
                  <guid isPermaLink="false">Tehachapi (2023)</guid>
              </item>
              <item>
                  <title><![CDATA[ Dissidente (2023) ]]></title>
                  <guid isPermaLink="false">Dissidente (2023)</guid>
              </item>
          </channel>
        </rss>
        ```

- <span id="simkluserimport"></span>Simkl User Watchlist
    - Add movies from your Simkl watchlist.
- <span id="stevenluimport"></span>StevenLu Custom
    - Allows you to create custom movies lists in json format.
        Your feed requires for each movie either a `title` or an `imdb_id`, both can be provided.
        > Note that `imdb_id` is safer than `title` as it does not require a broad search
        Here is a sample valid json :

        ```JSON
        [
            {
              "title": "The Wastetown",
              "poster_url": "https://www.themoviedb.org/t/p/w300_and_h450_bestv2/6J32RMp8uko8CUEM3rYP962hQun.jpg",
              "imdb_id": "tt22889064"
            },
            {
              "title": "Wild Sunflowers",
              "poster_url": "https://www.themoviedb.org/t/p/w300_and_h450_bestv2/tHK4c0UZKrqkmXZ2HJeGNhNetRz.jpg",
              "imdb_id": "tt13774830"
            }
        ]
        ```

    - Additional keys can be added in items (will be ignored)
    - For an empty list just return an empty json array `[]`
- <span id="stevenlu2import"></span>StevenLu List
- <span id="tmdbcollectionimport"></span>TMDb Collection
    - Collection Lists are no longer supported in Radarr v4.2 and have been migrated to collections within Radarr. See the [Collections](library.md#collections) section for more details.
- <span id="tmdbcompanyimport"></span>TMDb Company
- <span id="tmdbkeywordimport"></span>TMDb Keyword
- <span id="tmdblistimport"></span>TMDb List
- <span id="tmdbpersonimport"></span>TMDb Person
    - If the TMDb Person url is `https://www.themoviedb.org/person/500-tom-cruise` then the Person ID is `500`
- <span id="tmdbpopularimport"></span>TMDb Popular
    - Top uses <https://developers.themoviedb.org/3/movies/get-top-rated-movies>
    - Popular uses <https://developers.themoviedb.org/3/movies/get-popular-movies>
    - Theaters  uses <https://developers.themoviedb.org/3/movies/get-now-playing>
    - Upcoming uses <https://developers.themoviedb.org/3/movies/get-upcoming>
- <span id="tmdbuserimport"></span>TMDb User
- <span id="traktlistimport"></span>Trakt List
    - Username - Ensure you enter the actual username of the user and not the user's name
    - List - Ensure you use the list name as presented in the list URL
    - Example: `https://trakt.tv/users/some-user-name/lists/trakt-list-name?sort=rank,asc`
        - Username: `some-user-name`
        - List: `trakt-list-name`
- <span id="traktpopularimport"></span>Trakt Popular List
- <span id="traktsmartlistimport"></span>Trakt Smart List
- <span id="traktuserimport"></span>Trakt User
    - This type should be used when using your own watchlist

# Metadata

- <span id="mediabrowsermetadata"></span>Emby (Legacy)
    - Enable - Enable metadata file creation for this metadata type
    - Movie Metadata - Create a `movie.xml` file with the movie metadata
- <span id="kometametadata"></span>Kometa
    - Removed - Radarr no longer has this metadata consumer
- <span id="xbmcmetadata"></span>Kodi (XBMC) / Emby
    - Enable - Enable metadata file creation for this metadata type
    - Movie Metadata - Create a `<filename>.nfo` with the movie metadata
    - (Advanced Option) Movie Metadata URL - Include TMDb and IMDb movie URLs in the .nfo
    - Metadata Language - Select the language Radarr should use to write the metadata if available in that language
    - Movie Images - Create movie images such as `fanart.jpg` and `poster.jpg`
    - Use movie.nfo - Write the nfo file as `movie.nfo` rather than the default
    - (Advanced Option) Movie Collection Name - Radarr will write the collection name to the .nfo file
- <span id="roksboxmetadata"></span>Roksbox
    - Enable - Enable metadata file creation for this metadata type
    - Movie Metadata - Create xml file for each movie
    - Movie Images - Create `<filename>.jpg` for each movie
- <span id="wdtvmetadata"></span>WDTV
    - Enable - Enable metadata file creation for this metadata type
    - Movie Metadata - Create `<filename>.xml` for each movie
    - Movie Images - Create `folder.jpg`
