### Master branch

All platforms basically works the same way; primarily the differences will be around how the parameters are specified.

```
./telly -h
usage: telly [<flags>]

Flags:
  -h, --help                    Show context-sensitive help (also try --help-long and --help-man).
      --discovery.device-id=12345678
                                8 digits used to uniquely identify the device. $(TELLY_DISCOVERY_DEVICE_ID)
      --discovery.device-friendly-name="telly"
                                Name exposed via discovery. Useful if you are running two instances of telly and want to differentiate between them
                                $(TELLY_DISCOVERY_DEVICE_FRIENDLY_NAME)
      --discovery.device-manufacturer="Silicondust"
                                Manufacturer exposed via discovery. $(TELLY_DISCOVERY_DEVICE_MANUFACTURER)
      --discovery.device-model-number="HDTC-2US"
                                Model number exposed via discovery. $(TELLY_DISCOVERY_DEVICE_MODEL_NUMBER)
      --discovery.device-firmware-name="hdhomeruntc_atsc"
                                Firmware name exposed via discovery. $(TELLY_DISCOVERY_DEVICE_FIRMWARE_NAME)
      --discovery.device-firmware-version="20150826"
                                Firmware version exposed via discovery. $(TELLY_DISCOVERY_DEVICE_FIRMWARE_VERSION)
      --discovery.ssdp          Turn on SSDP announcement of telly to the local network $(TELLY_DISCOVERY_SSDP)
      --filter.regex-inclusive  Whether the provided regex is inclusive (whitelisting) or exclusive (blacklisting). If true (--filter.regex-inclusive), only channels matching the
                                provided regex pattern will be exposed. If false (--no-filter.regex-inclusive), only channels NOT matching the provided pattern will be exposed.
                                $(TELLY_FILTER_REGEX_MODE)
      --filter.regex=.*         Use regex to filter for channels that you want. A basic example would be .*UK.*. $(TELLY_FILTER_REGEX)
      --web.listen-address=localhost:6077
                                Address to listen on for web interface and telemetry $(TELLY_WEB_LISTEN_ADDRESS)
      --web.base-address=localhost:6077
                                The address to expose via discovery. Useful with reverse proxy $(TELLY_WEB_BASE_ADDRESS)
      --log.level="info"        Only log messages with the given severity or above. Valid levels: [debug, info, warn, error, fatal] $(TELLY_LOG_LEVEL)
      --log.requests            Log HTTP requests $(TELLY_LOG_REQUESTS)
      --iptv.playlist="iptv.m3u"
                                Location of playlist M3U file. Can be on disk or a URL. $(TELLY_IPTV_PLAYLIST)
      --iptv.streams=1          Number of concurrent streams allowed $(TELLY_IPTV_STREAMS)
      --iptv.direct             If true, stream URLs will not be obfuscated to hide them from Plex. $(TELLY_IPTV_DIRECT)
      --iptv.starting-channel=10000
                                The channel number to start exposing from. $(TELLY_IPTV_STARTING_CHANNEL)
      --version                 Show application version.
```


### Dev branch

1. Create a telly.config.toml file and place it in /etc/telly/telly.config.toml or $HOME/.telly/telly.config.toml or the directory that telly is in.

OS X:
```
./telly
INFO[2018-08-24T18:02:45-05:00] telly is preparing to go live (version=1.1.0.1, branch=dev, revision=309792d7b5976a9689d2386c43961ead77cc11ec)
INFO[2018-08-24T18:02:49-05:00] Loading M3U from http://irislinks.net:83/get.php?username=hunter1&password=hunter2&type=m3u_plus&output=ts
INFO[2018-08-24T18:02:50-05:00] Loading XMLTV from http://irislinks.net:83/xmltv.php?username=hunter1&password=hunter2
INFO[2018-08-24T18:03:40-05:00] Requesting guide data for 0 programs from Schedules Direct
INFO[2018-08-24T18:03:40-05:00] Making 0 requests to Schedules Direct for program information, this might take a while
INFO[2018-08-24T18:03:40-05:00] Making 0 requests to Schedules Direct for artwork, this might take a while
INFO[2018-08-24T18:03:44-05:00] Loaded 271 channels into the lineup from Heisenberg
INFO[2018-08-24T18:03:44-05:00] telly is live and on the air!
INFO[2018-08-24T18:03:44-05:00] Broadcasting from http://1.2.3.4:6077/
INFO[2018-08-24T18:03:44-05:00] EPG URL: http://1.2.3.4:6077/epg.xml
```

Linux:
```
./telly
INFO[2018-08-24T18:02:45-05:00] telly is preparing to go live (version=1.1.0.1, branch=dev, revision=309792d7b5976a9689d2386c43961ead77cc11ec)
INFO[2018-08-24T18:02:49-05:00] Loading M3U from http://irislinks.net:83/get.php?username=hunter1&password=hunter2&type=m3u_plus&output=ts
INFO[2018-08-24T18:02:50-05:00] Loading XMLTV from http://irislinks.net:83/xmltv.php?username=hunter1&password=hunter2
INFO[2018-08-24T18:03:40-05:00] Requesting guide data for 0 programs from Schedules Direct
INFO[2018-08-24T18:03:40-05:00] Making 0 requests to Schedules Direct for program information, this might take a while
INFO[2018-08-24T18:03:40-05:00] Making 0 requests to Schedules Direct for artwork, this might take a while
INFO[2018-08-24T18:03:44-05:00] Loaded 271 channels into the lineup from Heisenberg
INFO[2018-08-24T18:03:44-05:00] telly is live and on the air!
INFO[2018-08-24T18:03:44-05:00] Broadcasting from http://1.2.3.4:6077/
INFO[2018-08-24T18:03:44-05:00] EPG URL: http://1.2.3.4:6077/epg.xml
```

Windows:
```
telly
INFO[2018-08-24T18:02:45-05:00] telly is preparing to go live (version=1.1.0.1, branch=dev, revision=309792d7b5976a9689d2386c43961ead77cc11ec)
INFO[2018-08-24T18:02:49-05:00] Loading M3U from http://irislinks.net:83/get.php?username=hunter1&password=hunter2&type=m3u_plus&output=ts
INFO[2018-08-24T18:02:50-05:00] Loading XMLTV from http://irislinks.net:83/xmltv.php?username=hunter1&password=hunter2
INFO[2018-08-24T18:03:40-05:00] Requesting guide data for 0 programs from Schedules Direct
INFO[2018-08-24T18:03:40-05:00] Making 0 requests to Schedules Direct for program information, this might take a while
INFO[2018-08-24T18:03:40-05:00] Making 0 requests to Schedules Direct for artwork, this might take a while
INFO[2018-08-24T18:03:44-05:00] Loaded 271 channels into the lineup from Heisenberg
INFO[2018-08-24T18:03:44-05:00] telly is live and on the air!
INFO[2018-08-24T18:03:44-05:00] Broadcasting from http://1.2.3.4:6077/
INFO[2018-08-24T18:03:44-05:00] EPG URL: http://1.2.3.4:6077/epg.xml
```
