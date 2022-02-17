# Python 3

import socket
import urllib.request as req
import urllib.parse as p
import re

valid_tags = ["tvg-id", "tvg-name", "tvg-logo", "group-title"]

def is_valid_tag(str):
    return any(tag in str for tag in valid_tags)

def get_tag(num):
    return valid_tags[(num - 1)]

def is_valid_regex(str):
    try:
        re.compile(str)
        is_valid = True
    except re.error:
        is_valid = False
    return is_valid

def is_valid_ipv4_address(address):
    try:
        socket.inet_pton(socket.AF_INET, address)
    except AttributeError:  # no inet_pton here, sorry
        try:
            socket.inet_aton(address)
        except socket.error:
            return False
        return address.count('.') == 3
    except socket.error:  # not a valid address
        return False

    return True

def is_url_or_path(url):
    if is_url(url):
        return test_url(url)
    else:
        return open(sys.argv[1])

def is_url(url):
    return p.urlparse(url).scheme in ('http', 'https',)

def test_url(url):
    try:
        print("I'm going to try to load that.")
        request = req.Request(url, headers={'User-Agent': 'curl/7.64.1'})
        response = req.urlopen(request)
        print("Success!")
        return True
    except Exception as ex:
        print(f"Issue while loading: {ex}")
        return False

def get_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # doesn't even have to be reachable
        s.connect(('10.255.255.255', 1))
        IP = s.getsockname()[0]
    except:
        IP = '127.0.0.1'
    finally:
        s.close()
    return IP

def yes_or_no(question):
    answer = input(question + "(y/n): ").lower().strip()
    print("")
    while not(answer == "y" or answer == "yes" or \
    answer == "n" or answer == "no"):
        print("Input yes or no")
        answer = input(question + "(y/n):").lower().strip()
        print("")
    if answer[0] == "y":
        return True
    else:
        return False

def tag_menu():
    return tag_only_menu() + "    5. no tag; filter on entire row \r\n"

def tag_only_menu():
    return "\r\n\
    1. tvg-id \r\n\
    2. tvg-name \r\n\
    3. tvg-logo \r\n\
    4. group-title \r\n"


my_ip = get_ip()
config_file_name="telly.config.toml"
empty_string = ""
ffmpeg_on = "FFMpeg = true"
ffmpeg_off = empty_string

# "http://irislinks.net:83/get.php?username=11111111&password=22222222&type=m3u_plus&output=ts"
# "http://irislinks.net:83/xmltv.php?username=11111111&password=22222222"

disc_vars   = { 'disc-device-auth': "telly123", 'disc-device-id': 12345678, 'disc-device-uuid': "", 'disc-device-firmware-name': "hdhomeruntc_atsc", 'disc-device-firmware-version': "20150826", 'disc-device-friendly-name': "telly", 'disc-device-manufacturer': "silicondust" , 'disc-device-model-number': "hdtc-2us", 'disc-ssdp': "true" }
iptv_vars   = { 'iptv-streams': 1, 'iptv-starting-channel': 10000, 'iptv-xmltv-channels': "true", 'iptv-ffmpeg': ffmpeg_on }
log_vars    = { 'log-level': "info", 'log-requests': "true" }
web_vars    = { 'web-base': my_ip, 'web-listen': "0.0.0.0", 'web-port': 6077 }
source_vars = { 'source-name': "TellyTV", 'source-provider': "Custom", 'source-m3u': "IPTV_M3U", 'source-epg': "IPTV_M3U", 'source-filter': "UNDEFINED_FILTER", 'source-filterkey': "group-title", 'source-filterraw': "false", 'source-sort': "group-title" }

print("We're going to generate a Telly config file. \r\n\r\n\
You will need these bits of information: \r\n\
    1. An M3U URL or file path \r\n\
    2. An EPG URL or file path \r\n\
    3. How many simultaneous streams your IPTV provider allows \r\n\
    4. The IP address where telly is running if it's not this machine \r\n\
    5. A working filter string for telly \r\n\
     \r\n")

if yes_or_no("Do you have those things available? "):
    print("Cool.\n")
else:
    print("I am sorry, but I cannot continue.")
    exit()

if yes_or_no("Are you using file paths? "):
    print("IMPORTANT! \r\n\r\n\
    If you're planning to use a file path for the m3u and/or epg.xml, \r\n\
    those paths will need to be as they are going to appear to telly. \r\n\
    If you're running telly in a docker, this is almost certainly \r\n\
    going to be different from the path where it is located on the \r\n\
    host system.  That's all dependent on your volume mapping in the \r\n\
    telly docker container. \r\n\
    Be sure to keep this in mind. \r\n\
    \r\n")
else:
    print("Cool.\n")

while True:
    m3u_url = input("IPTV Provider M3U URL or path: " )

    if test_url(m3u_url):
        source_vars['source-m3u'] = m3u_url
        break
    else:
        print("Error! Something's not right with that URL. Try again.")

while True:
    epg_url = input("IPTV Provider EPG URL or path: " )

    if test_url(epg_url):
        source_vars['source-epg'] = epg_url
        break
    else:
        print("Error! Something's not right with that URL. Try again.")

while True:
    try:
        test4num = int(input("How many simultaneous connections does your IPTV provider allow? " ))

    except ValueError:
        print("Error! This is not a number. Try again.")

    else:
        iptv_vars['iptv-streams'] = test4num
        break

print("The IP address of this machine is: " + my_ip)

if yes_or_no("Is this the IP where Plex is going to find telly? "):
    print("Cool.\n")
else:
    while True:
        telly_ip = input("IP Address of machine where telly is running: " )
        if is_valid_ipv4_address(telly_ip):
            web_vars['web-base'] = telly_ip
            break
        else:
            print("Error! That's not an IP. Try again.")

if yes_or_no("Do you want to turn ffmpeg buffering OFF? "):
    iptv_vars['iptv-ffmpeg'] = ffmpeg_off
else:
    print("Cool.\n")

if yes_or_no("Running telly on the default port [6077]? "):
    print("Cool.\n")
else:
    while True:
        try:
            test4num = int(input("Which port do you want to use? " ))

        except ValueError:
            print("Error! This is not a number. Try again.")
        else:
            web_vars['web-port'] = test4num
            break

while True:
    filter_string = input("Filter: " )

    if is_valid_regex(filter_string):
        source_vars['source-filter'] = filter_string
        break
    else:
        print("Error! That's not a valid regex. Try again.")

if yes_or_no("Use default options for other filter details [most likely yes]? "):
    print("Cool.\n")
else:
    if yes_or_no("Filtering on default tag [group-title]? "):
        print("Cool.\n")
    else:
        while True:
            try:
                print("Tag to filter on? ")
                print(tag_menu())
                filter_tag_num = int(input("=> " ))
                if (filter_tag_num < 1) or (filter_tag_num > 5):
                    raise ValueError
                if (filter_tag_num == 5):
                    source_vars['source-filterkey'] = ""
                    source_vars['source-filterraw'] = "true"
                else:
                    source_vars['source-filterkey'] = get_tag(filter_tag_num)
            except ValueError:
                print("Error! This is not a valid number. Try again.")
            else:
                break

    if yes_or_no("Sorting on default tag [group-title]? "):
        print("Cool.\n")
    else:
        while True:
            try:
                print("\r\nTag to sort on? ")
                print(tag_only_menu())
                filter_tag_num = int(input("=> " ))
                if (filter_tag_num < 1) or (filter_tag_num > 4):
                    raise ValueError
                source_vars['source-sort'] = get_tag(filter_tag_num)
            except ValueError:
                print("Error! This is not a valid number. Try again.")
            else:
                break

def getDiscoveryTemplate():
  return " \
[Discovery] \n\
  Device-Auth = \"{disc-device-auth}\" \n\
  Device-ID = {disc-device-id} \n\
  Device-UUID = \"{disc-device-uuid}\" \n\
  Device-Firmware-Name = \"{disc-device-firmware-name}\" \n\
  Device-Firmware-Version = \"{disc-device-firmware-version}\" \n\
  Device-Friendly-Name = \"{disc-device-friendly-name}\" \n\
  Device-Manufacturer = \"{disc-device-manufacturer}\"  \n\
  Device-Model-Number = \"{disc-device-model-number}\" \n\
  SSDP = {disc-ssdp} \n\
 \n";

def getIPTVTemplate():
  return " \
[IPTV] \n\
  Streams = {iptv-streams} \n\
  Starting-Channel = {iptv-starting-channel} \n\
  XMLTV-Channels = {iptv-xmltv-channels} \n\
  {iptv-ffmpeg} \n\
 \n";

def getLogTemplate():
  return " \
[Log] \n\
  Level = \"{log-level}\" \n\
  Requests = {log-requests} \n\
 \n";

def getWebTemplate():
  return " \
[Web] \n\
  Base-Address = \"{web-base}:{web-port}\" \n\
  Listen-Address = \"{web-listen}:{web-port}\" \n\
 \n";

def getSourceTemplate():
  return " \
[[Source]] \n\
  Name = \"{source-name}\" \n\
  Provider = \"{source-provider}\" \n\
  M3U = \"{source-m3u}\" \n\
  EPG = \"{source-epg}\" \n\
  Filter = \"{source-filter}\" \n\
  FilterKey = \"{source-filterkey}\" \n\
  FilterRaw = {source-filterraw} \n\
  Sort = \"{source-sort}\"\
 \n";

f = open(config_file_name, "w")

disc_out = getDiscoveryTemplate().format(**disc_vars)
f.write(disc_out)

iptv_out = getIPTVTemplate().format(**iptv_vars)
f.write(iptv_out)

log_out = getLogTemplate().format(**log_vars)
f.write(log_out)

web_out = getWebTemplate().format(**web_vars)
f.write(web_out)

source_out = getSourceTemplate().format(**source_vars)
f.write(source_out)

f.close()

print("= Config file contents [telly.config.toml in this directory] ===========================")
f = open(config_file_name, "r")
print(f.read())
print("========================================================================================")

print("All done.")
