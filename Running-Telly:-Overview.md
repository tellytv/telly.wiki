Telly is going to read an M3U file and EPG data and present them such that Plex sees a standard HDHomerun device.

You will need:

### A source for your M3U [channel playlist] file.

Typically this will be an iptv provider like Vaders or Area51 or Iris.  They vary somewhat, but typically you'll get a username/password and a URL from which to download your M3U file.

There are free sources of iptv M3U files, and they should work as well.

### A source for your EPG [electronic program guide] data.

Typically your iptv provider will provide this in the same way as the M3U.

However, the quality of this EPG data is all over the place.  Moreover, Plex expects certain tags to be present in the data so it knows whether to display an entry as a TV show or a movie.

You can use Plex' own EPG data, but this comes with two caveats:
1. All your channels have to be included in a standard TV provider's lineup
1. Therefore, you can only use channels from a single provider in a single geographic location.

Some users get around this by using a third-party supplier of EPG data, like iptv-epg.com.  That site allows you to edit your playlist to include just the channels you want, and gives you replacement links to use when configuring telly for the resulting M3U and EPG.

>Plex requires that a channel have EPG to be usable.  That means that things like "24/7 Bob's Burgers" and VOD channels are not usable with Plex.  This is not a telly limitation.
