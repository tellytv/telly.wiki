This is a Python script that will ask for user input and generate a telly config file for version 1.1.

First, download a copy of the script:
```bash
curl -fLO https://github.com/tellytv/telly/wiki/files/scripts/config-gen.py
```
Then run the script and answer the questions:
```
➜ python config-gen.py
We're going to generate a Telly config file.

You will need:
    1. An M3U URL or file path
    2. An EPG URL or file path
    3. How many simultaneous streams your IPTV provider allows
    4. The IP address where telly is running if it's not this machine
    5. A working filter string for telly


Do you have those things available? (y/n): y

Cool.

IPTV Provider M3U URL: https://raw.githubusercontent.com/freearhey/iptv/master/channels/us.m3u
IPTV Provider EPG URL: http://epg.streamstv.me/epg/guide-usa.xml.gz
How many simultaneous connections does your IPTV provider allow? 2
The IP address of this machine is: 192.168.1.203
Is this the IP where Plex is going to find telly? (y/n): y

Cool.

Running telly on the default port [6077]? (y/n): n

Which port do you want to use? 6088
Filter: USA|UK
Use default options for other filter details [most likely yes]? (y/n): y

Cool.

= Config file contents [telly.config.toml in this directory] ===========================
 [Discovery]
  Device-Auth = "telly123"
  Device-ID = 12345678
  Device-UUID = ""
  Device-Firmware-Name = "hdhomeruntc_atsc"
  Device-Firmware-Version = "20150826"
  Device-Friendly-Name = "telly"
  Device-Manufacturer = "silicondust"
  Device-Model-Number = "hdtc-2us"
  SSDP = true

 [IPTV]
  Streams = 2
  Starting-Channel = 10000
  XMLTV-Channels = true
  FFMpeg = true

 [Log]
  Level = "info"
  Requests = true

 [Web]
  Base-Address = "192.168.1.203:6088"
  Listen-Address = "0.0.0.0:6088"

 [[Source]]
  Name = "TellyTV"
  Provider = "Custom"
  M3U = "https://raw.githubusercontent.com/freearhey/iptv/master/channels/us.m3u"
  EPG = "http://epg.streamstv.me/epg/guide-usa.xml.gz"
  Filter = "USA|UK"
  FilterKey = "group-title"
  FilterRaw = false
  Sort = "group-title"

========================================================================================
All done.
```
The config file will be generated in the same directory as the script.

Note: the generated config file will always have FFMPEG enabled.  If you want to disable FFMPEG, open the file with a text editor and **delete** this line:

```
  FFMpeg = true
```

**Don't set it to "false".  DELETE IT.**
